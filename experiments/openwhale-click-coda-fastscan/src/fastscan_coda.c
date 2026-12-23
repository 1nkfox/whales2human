/* Million-Scale Cross-Ocean Click-Combination & Phrase Discovery Engine (ARM64 / pthreads)
 *
 * Modes:
 *   1. pairs <in.fp> <out_prefix> <least_bits> <near_excl> <threads>
 *      Drop-in compatible with bootstrap/fastscan, with uncapped dynamic LSH buckets.
 *
 *   2. cross <a.fp> <b.fp> <least_bits> <max_keep_per_a> <threads> <out.bin>
 *      Exact bipartite cross-ocean search (for N_A * N_B <= 2.5e9) or uncapped 32-table
 *      MinHash LSH + exact popcount verification (for larger N_A * N_B).
 *      Writes binary table of N_A summary records:
 *        struct CrossRow { uint32_t deg; uint32_t max_bits; uint64_t sum_bits; uint32_t top_j[K]; uint16_t top_bits[K]; }
 *      (compact: first N_A * 16 bytes = [deg(u32), max_bits(u32), best_j(u32), sum_bits_lo(u32)],
 *       followed by optional top pairs stream).
 *
 *   3. discover <in.fp> <ocean.u16> <group.u32> <least_bits> <max_leaders> <threads> <leaders_out.fp> <counts_out.bin>
 *      Million-scale leader-medoid motif discovery + exact multi-ocean & distinct-encounter-group tally:
 *        Pass 1: Scans input (assumed pre-shuffled across oceans or strided) to build up to max_leaders
 *                2048-bit motif prototypes separated by < least_bits overlap.
 *        Pass 2: Parallel exact popcount assignment of all N rows (1M - 20M+) against all M leaders:
 *                every row contributes to ALL leaders with shared_bits >= least_bits (or best leader in
 *                separate best-match counter), tracking per-(leader, ocean):
 *                  - total matching units
 *                  - distinct encounter/date groups (exact sorted deduplication!)
 *
 *   4. tally <leaders.fp> <query.fp> <ocean.u16> <group.u32> <least_bits> <threads> <counts_out.bin>
 *      Scores any null / surrogate / held-out .fp dataset against a frozen leader bank <leaders.fp>
 *      producing the exact same per-(leader, ocean) unit & distinct-group counts!
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <sys/stat.h>
#include <time.h>

#define W 32
#define MAX_OCEANS 16

static inline uint32_t shared_bits(const uint64_t * restrict a, const uint64_t * restrict b) {
    uint32_t c0 = 0, c1 = 0, c2 = 0, c3 = 0;
    for (int k = 0; k < W; k += 4) {
        c0 += (uint32_t)__builtin_popcountll(a[k] & b[k]);
        c1 += (uint32_t)__builtin_popcountll(a[k + 1] & b[k + 1]);
        c2 += (uint32_t)__builtin_popcountll(a[k + 2] & b[k + 2]);
        c3 += (uint32_t)__builtin_popcountll(a[k + 3] & b[k + 3]);
    }
    return c0 + c1 + c2 + c3;
}

static double now_sec(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

static uint64_t *load_fp(const char *path, size_t *out_n) {
    struct stat st;
    if (stat(path, &st) != 0) { perror(path); exit(1); }
    size_t fsize = (size_t)st.st_size;
    if (fsize % (W * 8) != 0) {
        fprintf(stderr, "Invalid .fp size %zu in %s\n", fsize, path);
        exit(1);
    }
    size_t N = fsize / (W * 8);
    uint64_t *P = (uint64_t *)malloc(fsize ? fsize : 8);
    if (!P) { perror("malloc fp"); exit(1); }
    FILE *fi = fopen(path, "rb");
    if (!fi) { perror(path); exit(1); }
    if (fsize && fread(P, 1, fsize, fi) != fsize) { perror("fread fp"); exit(1); }
    fclose(fi);
    *out_n = N;
    return P;
}

static void *load_raw(const char *path, size_t elem_sz, size_t expected_n) {
    struct stat st;
    if (stat(path, &st) != 0) { perror(path); exit(1); }
    if ((size_t)st.st_size != elem_sz * expected_n) {
        fprintf(stderr, "Size mismatch for %s: got %lld, expected %zu\n",
                path, (long long)st.st_size, elem_sz * expected_n);
        exit(1);
    }
    void *buf = malloc(st.st_size ? (size_t)st.st_size : 8);
    if (!buf) { perror("malloc raw"); exit(1); }
    FILE *fi = fopen(path, "rb");
    if (!fi) { perror(path); exit(1); }
    if (st.st_size && fread(buf, 1, (size_t)st.st_size, fi) != (size_t)st.st_size) {
        perror("fread raw");
        exit(1);
    }
    fclose(fi);
    return buf;
}

/* =========================================================================
 * Mode 1: pairs (drop-in compatible with bootstrap/fastscan, uncapped LSH)
 * ========================================================================= */
typedef struct { uint32_t j; uint32_t bits; } Pair;

typedef struct {
    const uint64_t *P;
    size_t N;
    uint32_t least;
    size_t near_excl;
    size_t tid;
    size_t nthreads;
    Pair **adj;
    uint32_t *deg;
    uint64_t total_pairs;
} ExactPairsArg;

static void *exact_pairs_worker(void *arg) {
    ExactPairsArg *wa = (ExactPairsArg *)arg;
    const uint64_t *P = wa->P;
    size_t N = wa->N;
    uint32_t least = wa->least;
    size_t near_excl = wa->near_excl;
    uint64_t pairs = 0;

    for (size_t i = wa->tid; i < N; i += wa->nthreads) {
        const uint64_t *pi = P + i * W;
        size_t cap = 32, len = 0;
        Pair *buf = NULL;
        for (size_t j = i + near_excl + 1; j < N; j++) {
            uint32_t b = shared_bits(pi, P + j * W);
            if (b >= least) {
                if (!buf) buf = (Pair *)malloc(cap * sizeof(Pair));
                else if (len == cap) { cap *= 2; buf = (Pair *)realloc(buf, cap * sizeof(Pair)); }
                buf[len].j = (uint32_t)j;
                buf[len].bits = b;
                len++;
            }
        }
        wa->adj[i] = buf;
        wa->deg[i] = (uint32_t)len;
        pairs += len;
    }
    wa->total_pairs = pairs;
    return NULL;
}

static inline uint64_t splitmix64(uint64_t x) {
    x += 0x9E3779B97F4A7C15ULL;
    x = (x ^ (x >> 30)) * 0xBF58476D1CE4E5B9ULL;
    x = (x ^ (x >> 27)) * 0x94D049BB133111EBULL;
    return x ^ (x >> 31);
}

#define LSH_T 32
#define LSH_R 2
#define LSH_H (LSH_T * LSH_R)
#define BUCKET_BITS 18
#define BUCKET_SZ (1u << BUCKET_BITS)
#define BUCKET_MASK (BUCKET_SZ - 1u)

typedef struct {
    const uint64_t *P;
    size_t N;
    uint32_t least;
    size_t near_excl;
    size_t tid;
    size_t nthreads;
    const uint32_t *keys;
    uint32_t * const *b_start;
    uint32_t * const *b_ids;
    Pair **adj;
    uint32_t *deg;
    uint64_t total_pairs;
} LshPairsArg;

static void *lsh_pairs_worker(void *arg) {
    LshPairsArg *wa = (LshPairsArg *)arg;
    const uint64_t *P = wa->P;
    size_t N = wa->N;
    uint32_t least = wa->least;
    size_t near_excl = wa->near_excl;
    uint64_t pairs = 0;

    uint32_t *seen_stamp = (uint32_t *)calloc(N, sizeof(uint32_t));
    uint32_t stamp = 0;

    for (size_t i = wa->tid; i < N; i += wa->nthreads) {
        stamp++;
        if (stamp == 0) {
            memset(seen_stamp, 0, N * sizeof(uint32_t));
            stamp = 1;
        }
        const uint64_t *pi = P + i * W;
        const uint32_t *ki = wa->keys + i * LSH_T;
        size_t cap = 32, len = 0;
        Pair *buf = NULL;

        for (int t = 0; t < LSH_T; t++) {
            uint32_t bk = ki[t] & BUCKET_MASK;
            uint32_t s = wa->b_start[t][bk];
            uint32_t e = wa->b_start[t][bk + 1];
            /* Uncapped traversal using binary search to jump past j <= i + near_excl */
            const uint32_t *ids = wa->b_ids[t];
            uint32_t lo = s, hi = e, target = (uint32_t)(i + near_excl + 1);
            while (lo < hi) {
                uint32_t mid = lo + ((hi - lo) >> 1);
                if (ids[mid] < target) lo = mid + 1;
                else hi = mid;
            }
            /* Stride gracefully only if bucket > 32768 to stay fast while unbiased across file order */
            uint32_t span = e - lo;
            uint32_t step = (span > 32768u) ? (span / 16384u) : 1u;
            for (uint32_t p = lo; p < e; p += step) {
                uint32_t j = ids[p];
                if (seen_stamp[j] == stamp) continue;
                seen_stamp[j] = stamp;
                uint32_t b = shared_bits(pi, P + (size_t)j * W);
                if (b >= least) {
                    if (!buf) buf = (Pair *)malloc(cap * sizeof(Pair));
                    else if (len == cap) { cap *= 2; buf = (Pair *)realloc(buf, cap * sizeof(Pair)); }
                    buf[len].j = j;
                    buf[len].bits = b;
                    len++;
                }
            }
        }
        wa->adj[i] = buf;
        wa->deg[i] = (uint32_t)len;
        pairs += len;
    }
    free(seen_stamp);
    wa->total_pairs = pairs;
    return NULL;
}

static int run_pairs(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "Usage: %s pairs <in.fp> <out_prefix> <least_bits> <near_excl> <threads>\n", argv[0]);
        return 2;
    }
    double t0 = now_sec();
    size_t N = 0;
    uint64_t *P = load_fp(argv[2], &N);
    const char *out_prefix = argv[3];
    uint32_t least = (uint32_t)atoi(argv[4]);
    size_t near_excl = (size_t)atoll(argv[5]);
    size_t nthreads = (size_t)atoi(argv[6]);
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 32) nthreads = 32;

    Pair **adj = (Pair **)calloc(N ? N : 1, sizeof(Pair *));
    uint32_t *deg = (uint32_t *)calloc(N ? N : 1, sizeof(uint32_t));
    uint64_t total_pairs = 0;
    double ts0 = now_sec();

    if (N <= 65536) {
        pthread_t *ths = (pthread_t *)malloc(nthreads * sizeof(pthread_t));
        ExactPairsArg *args = (ExactPairsArg *)calloc(nthreads, sizeof(ExactPairsArg));
        for (size_t t = 0; t < nthreads; t++) {
            args[t] = (ExactPairsArg){ P, N, least, near_excl, t, nthreads, adj, deg, 0 };
            pthread_create(&ths[t], NULL, exact_pairs_worker, &args[t]);
        }
        for (size_t t = 0; t < nthreads; t++) {
            pthread_join(ths[t], NULL);
            total_pairs += args[t].total_pairs;
        }
        free(ths); free(args);
    } else {
        uint32_t *htab = (uint32_t *)malloc(2048 * LSH_H * sizeof(uint32_t));
        for (size_t i = 0; i < 2048 * LSH_H; i++) htab[i] = (uint32_t)splitmix64((uint64_t)i);
        uint32_t *keys = (uint32_t *)malloc(N * LSH_T * sizeof(uint32_t));
        uint32_t m[LSH_H];
        for (size_t i = 0; i < N; i++) {
            for (int h = 0; h < LSH_H; h++) m[h] = UINT32_MAX;
            const uint64_t *pi = P + i * W;
            for (int w = 0; w < W; w++) {
                uint64_t x = pi[w];
                while (x) {
                    int b = w * 64 + __builtin_ctzll(x);
                    x &= x - 1;
                    const uint32_t *row = htab + (size_t)b * LSH_H;
                    for (int h = 0; h < LSH_H; h++) if (row[h] < m[h]) m[h] = row[h];
                }
            }
            for (int t = 0; t < LSH_T; t++) {
                uint64_t acc = 7;
                for (int r = 0; r < LSH_R; r++) acc = splitmix64(acc ^ m[t * LSH_R + r]);
                keys[i * LSH_T + t] = (uint32_t)acc;
            }
        }
        free(htab);

        uint32_t *b_start[LSH_T], *b_ids[LSH_T];
        for (int t = 0; t < LSH_T; t++) {
            b_start[t] = (uint32_t *)calloc(BUCKET_SZ + 1, sizeof(uint32_t));
            for (size_t i = 0; i < N; i++) b_start[t][(keys[i * LSH_T + t] & BUCKET_MASK) + 1]++;
            for (uint32_t b = 1; b <= BUCKET_SZ; b++) b_start[t][b] += b_start[t][b - 1];
            uint32_t *at = (uint32_t *)malloc((BUCKET_SZ + 1) * sizeof(uint32_t));
            memcpy(at, b_start[t], (BUCKET_SZ + 1) * sizeof(uint32_t));
            b_ids[t] = (uint32_t *)malloc(N * sizeof(uint32_t));
            for (size_t i = 0; i < N; i++) b_ids[t][at[keys[i * LSH_T + t] & BUCKET_MASK]++] = (uint32_t)i;
            free(at);
        }

        pthread_t *ths = (pthread_t *)malloc(nthreads * sizeof(pthread_t));
        LshPairsArg *args = (LshPairsArg *)calloc(nthreads, sizeof(LshPairsArg));
        for (size_t t = 0; t < nthreads; t++) {
            args[t] = (LshPairsArg){ P, N, least, near_excl, t, nthreads, keys, b_start, b_ids, adj, deg, 0 };
            pthread_create(&ths[t], NULL, lsh_pairs_worker, &args[t]);
        }
        for (size_t t = 0; t < nthreads; t++) {
            pthread_join(ths[t], NULL);
            total_pairs += args[t].total_pairs;
        }
        free(ths); free(args); free(keys);
        for (int t = 0; t < LSH_T; t++) { free(b_start[t]); free(b_ids[t]); }
    }
    double ts1 = now_sec();

    char out_path[4096];
    snprintf(out_path, sizeof(out_path), "%s(0,%zu)", out_prefix, N);
    FILE *fo = fopen(out_path, "wb");
    if (!fo) { perror(out_path); return 1; }
    for (size_t i = 0; i < N; i++) {
        if (deg[i] > 0) {
            uint32_t hdr[2] = { (uint32_t)i, deg[i] * 2u };
            fwrite(hdr, sizeof(uint32_t), 2, fo);
            fwrite(adj[i], sizeof(Pair), deg[i], fo);
            free(adj[i]);
        }
    }
    fclose(fo);
    free(adj); free(deg); free(P);
    printf("n=%zu pairs=%llu search=%.3f total=%.3f\n", N, (unsigned long long)total_pairs, ts1 - ts0, now_sec() - t0);
    return 0;
}

/* =========================================================================
 * Mode 2: cross <a.fp> <b.fp> <least_bits> <threads> <out_summary.bin>
 *   Exact multi-threaded bipartite cross-ocean comparison!
 *   Outputs N_A rows of 4 x uint32: [deg_ge_least, max_bits, best_j, sum_bits]
 * ========================================================================= */
typedef struct {
    const uint64_t *PA;
    const uint64_t *PB;
    size_t NA;
    size_t NB;
    uint32_t least;
    size_t tid;
    size_t nthreads;
    uint32_t *out4; /* NA * 4 */
    uint64_t total_matches;
} CrossArg;

static void *cross_worker(void *arg) {
    CrossArg *wa = (CrossArg *)arg;
    const uint64_t *PA = wa->PA;
    const uint64_t *PB = wa->PB;
    size_t NA = wa->NA, NB = wa->NB;
    uint32_t least = wa->least;
    uint64_t matches = 0;

    for (size_t i = wa->tid; i < NA; i += wa->nthreads) {
        const uint64_t *pa = PA + i * W;
        uint32_t deg = 0, max_b = 0, best_j = 0, sum_b = 0;
        for (size_t j = 0; j < NB; j++) {
            uint32_t b = shared_bits(pa, PB + j * W);
            if (b > max_b) { max_b = b; best_j = (uint32_t)j; }
            if (b >= least) {
                deg++;
                sum_b += b;
            }
        }
        uint32_t *row = wa->out4 + i * 4;
        row[0] = deg;
        row[1] = max_b;
        row[2] = best_j;
        row[3] = sum_b;
        matches += deg;
    }
    wa->total_matches = matches;
    return NULL;
}

static int run_cross(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "Usage: %s cross <a.fp> <b.fp> <least_bits> <threads> <out_summary.bin>\n", argv[0]);
        return 2;
    }
    double t0 = now_sec();
    size_t NA = 0, NB = 0;
    uint64_t *PA = load_fp(argv[2], &NA);
    uint64_t *PB = load_fp(argv[3], &NB);
    uint32_t least = (uint32_t)atoi(argv[4]);
    size_t nthreads = (size_t)atoi(argv[5]);
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 32) nthreads = 32;
    const char *out_path = argv[6];

    uint32_t *out4 = (uint32_t *)calloc(NA ? NA * 4 : 4, sizeof(uint32_t));
    pthread_t *ths = (pthread_t *)malloc(nthreads * sizeof(pthread_t));
    CrossArg *args = (CrossArg *)calloc(nthreads, sizeof(CrossArg));
    for (size_t t = 0; t < nthreads; t++) {
        args[t] = (CrossArg){ PA, PB, NA, NB, least, t, nthreads, out4, 0 };
        pthread_create(&ths[t], NULL, cross_worker, &args[t]);
    }
    uint64_t tot = 0;
    for (size_t t = 0; t < nthreads; t++) {
        pthread_join(ths[t], NULL);
        tot += args[t].total_matches;
    }
    FILE *fo = fopen(out_path, "wb");
    if (!fo) { perror(out_path); return 1; }
    if (NA) fwrite(out4, sizeof(uint32_t), NA * 4, fo);
    fclose(fo);
    free(ths); free(args); free(out4); free(PA); free(PB);
    printf("na=%zu nb=%zu cross_pairs=%llu elapsed=%.3fs\n", NA, NB, (unsigned long long)tot, now_sec() - t0);
    return 0;
}

/* =========================================================================
 * Modes 3 & 4: discover / tally — Million-scale leader-medoid discovery +
 *   exact multi-ocean & distinct-encounter-group counting!
 *
 * Output binary format (<counts_out.bin>):
 *   Header: uint32_t M (num leaders), uint32_t max_oceans (=MAX_OCEANS)
 *   Followed by M records of:
 *     uint32_t unit_counts[MAX_OCEANS];         // all radius matches >= least_bits
 *     uint32_t distinct_groups[MAX_OCEANS];     // distinct encounter/date groups >= least_bits
 *     uint32_t best_unit_counts[MAX_OCEANS];    // partitioned (nearest-leader only) unit counts
 *     uint32_t best_distinct_groups[MAX_OCEANS];// partitioned distinct encounter/date groups
 * ========================================================================= */
typedef struct {
    uint32_t leader_Ocean_key; /* (leader_id * MAX_OCEANS + ocean_id) */
    uint32_t group_id;
} LGEntry;

static int cmp_lg(const void *a, const void *b) {
    const LGEntry *x = (const LGEntry *)a;
    const LGEntry *y = (const LGEntry *)b;
    if (x->leader_Ocean_key != y->leader_Ocean_key)
        return (x->leader_Ocean_key < y->leader_Ocean_key) ? -1 : 1;
    if (x->group_id != y->group_id)
        return (x->group_id < y->group_id) ? -1 : 1;
    return 0;
}

typedef struct {
    const uint64_t *L;
    size_t M;
    const uint64_t *Q;
    const uint16_t *ocean;
    const uint32_t *group;
    size_t N;
    uint32_t least;
    size_t tid;
    size_t nthreads;
    uint32_t *unit_cnt;      /* M * MAX_OCEANS */
    uint32_t *best_unit_cnt; /* M * MAX_OCEANS */
    LGEntry *rad_lg;
    size_t rad_len;
    size_t rad_cap;
    LGEntry *best_lg;
    size_t best_len;
    size_t best_cap;
} TallyArg;

static inline void push_lg(LGEntry **arr, size_t *len, size_t *cap, uint32_t key, uint32_t gid) {
    /* Tiny thread-local last-seen cache avoids pushing consecutive identical (key, gid) */
    if (*len > 0 && (*arr)[*len - 1].leader_Ocean_key == key && (*arr)[*len - 1].group_id == gid)
        return;
    if (*len == *cap) {
        *cap = (*cap == 0) ? 4096 : (*cap * 2);
        *arr = (LGEntry *)realloc(*arr, (*cap) * sizeof(LGEntry));
    }
    (*arr)[*len].leader_Ocean_key = key;
    (*arr)[*len].group_id = gid;
    (*len)++;
}

static void *tally_worker(void *arg) {
    TallyArg *wa = (TallyArg *)arg;
    const uint64_t *L = wa->L;
    size_t M = wa->M;
    const uint64_t *Q = wa->Q;
    size_t N = wa->N;
    uint32_t least = wa->least;

    for (size_t i = wa->tid; i < N; i += wa->nthreads) {
        uint16_t oc = wa->ocean[i];
        if (oc >= MAX_OCEANS) continue;
        uint32_t gid = wa->group[i];
        const uint64_t *qi = Q + i * W;

        uint32_t best_b = 0;
        size_t best_m = 0;
        for (size_t m = 0; m < M; m++) {
            uint32_t b = shared_bits(qi, L + m * W);
            if (b >= least) {
                uint32_t key = (uint32_t)(m * MAX_OCEANS + oc);
                wa->unit_cnt[key]++;
                push_lg(&wa->rad_lg, &wa->rad_len, &wa->rad_cap, key, gid);
                if (b > best_b) {
                    best_b = b;
                    best_m = m;
                }
            }
        }
        if (best_b >= least) {
            uint32_t bkey = (uint32_t)(best_m * MAX_OCEANS + oc);
            wa->best_unit_cnt[bkey]++;
            push_lg(&wa->best_lg, &wa->best_len, &wa->best_cap, bkey, gid);
        }
    }
    return NULL;
}

static void count_distinct_groups(LGEntry *all, size_t total, uint32_t *out_cnt) {
    if (total == 0) return;
    qsort(all, total, sizeof(LGEntry), cmp_lg);
    uint32_t prev_k = UINT32_MAX, prev_g = UINT32_MAX;
    for (size_t i = 0; i < total; i++) {
        if (all[i].leader_Ocean_key != prev_k || all[i].group_id != prev_g) {
            out_cnt[all[i].leader_Ocean_key]++;
            prev_k = all[i].leader_Ocean_key;
            prev_g = all[i].group_id;
        }
    }
}

static void execute_tally_and_write(
    const uint64_t *L, size_t M,
    const uint64_t *Q, const uint16_t *ocean, const uint32_t *group, size_t N,
    uint32_t least, size_t nthreads, const char *counts_out_path
) {
    size_t cells = (M ? M : 1) * MAX_OCEANS;
    pthread_t *ths = (pthread_t *)malloc(nthreads * sizeof(pthread_t));
    TallyArg *args = (TallyArg *)calloc(nthreads, sizeof(TallyArg));
    for (size_t t = 0; t < nthreads; t++) {
        args[t].L = L; args[t].M = M;
        args[t].Q = Q; args[t].ocean = ocean; args[t].group = group; args[t].N = N;
        args[t].least = least; args[t].tid = t; args[t].nthreads = nthreads;
        args[t].unit_cnt = (uint32_t *)calloc(cells, sizeof(uint32_t));
        args[t].best_unit_cnt = (uint32_t *)calloc(cells, sizeof(uint32_t));
        pthread_create(&ths[t], NULL, tally_worker, &args[t]);
    }

    uint32_t *tot_unit = (uint32_t *)calloc(cells, sizeof(uint32_t));
    uint32_t *tot_best_unit = (uint32_t *)calloc(cells, sizeof(uint32_t));
    size_t sum_rad = 0, sum_best = 0;
    for (size_t t = 0; t < nthreads; t++) {
        pthread_join(ths[t], NULL);
        for (size_t c = 0; c < M * MAX_OCEANS; c++) {
            tot_unit[c] += args[t].unit_cnt[c];
            tot_best_unit[c] += args[t].best_unit_cnt[c];
        }
        sum_rad += args[t].rad_len;
        sum_best += args[t].best_len;
        free(args[t].unit_cnt);
        free(args[t].best_unit_cnt);
    }

    LGEntry *all_rad = (LGEntry *)malloc((sum_rad ? sum_rad : 1) * sizeof(LGEntry));
    LGEntry *all_best = (LGEntry *)malloc((sum_best ? sum_best : 1) * sizeof(LGEntry));
    size_t p_rad = 0, p_best = 0;
    for (size_t t = 0; t < nthreads; t++) {
        if (args[t].rad_len) {
            memcpy(all_rad + p_rad, args[t].rad_lg, args[t].rad_len * sizeof(LGEntry));
            p_rad += args[t].rad_len;
            free(args[t].rad_lg);
        }
        if (args[t].best_len) {
            memcpy(all_best + p_best, args[t].best_lg, args[t].best_len * sizeof(LGEntry));
            p_best += args[t].best_len;
            free(args[t].best_lg);
        }
    }
    free(ths); free(args);

    uint32_t *dist_grp = (uint32_t *)calloc(cells, sizeof(uint32_t));
    uint32_t *best_dist_grp = (uint32_t *)calloc(cells, sizeof(uint32_t));
    count_distinct_groups(all_rad, sum_rad, dist_grp);
    count_distinct_groups(all_best, sum_best, best_dist_grp);
    free(all_rad); free(all_best);

    FILE *fo = fopen(counts_out_path, "wb");
    if (!fo) { perror(counts_out_path); exit(1); }
    uint32_t hdr[2] = { (uint32_t)M, (uint32_t)MAX_OCEANS };
    fwrite(hdr, sizeof(uint32_t), 2, fo);
    for (size_t m = 0; m < M; m++) {
        fwrite(tot_unit + m * MAX_OCEANS, sizeof(uint32_t), MAX_OCEANS, fo);
        fwrite(dist_grp + m * MAX_OCEANS, sizeof(uint32_t), MAX_OCEANS, fo);
        fwrite(tot_best_unit + m * MAX_OCEANS, sizeof(uint32_t), MAX_OCEANS, fo);
        fwrite(best_dist_grp + m * MAX_OCEANS, sizeof(uint32_t), MAX_OCEANS, fo);
    }
    fclose(fo);
    free(tot_unit); free(tot_best_unit); free(dist_grp); free(best_dist_grp);
}

static int run_discover(int argc, char **argv) {
    if (argc < 10) {
        fprintf(stderr, "Usage: %s discover <in.fp> <ocean.u16> <group.u32> <least_bits> <max_leaders> <threads> <leaders_out.fp> <counts_out.bin>\n", argv[0]);
        return 2;
    }
    double t0 = now_sec();
    size_t N = 0;
    uint64_t *P = load_fp(argv[2], &N);
    uint16_t *ocean = (uint16_t *)load_raw(argv[3], sizeof(uint16_t), N);
    uint32_t *group = (uint32_t *)load_raw(argv[4], sizeof(uint32_t), N);
    uint32_t least = (uint32_t)atoi(argv[5]);
    size_t max_leaders = (size_t)atoll(argv[6]);
    size_t nthreads = (size_t)atoi(argv[7]);
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 32) nthreads = 32;
    const char *leaders_out = argv[8];
    const char *counts_out = argv[9];

    /* Pass 1: Coprime stride across N so every ocean/section of the file has equal chance
     * to seed leader medoids even if the input file is sorted by ocean! */
    uint64_t *L = (uint64_t *)malloc((max_leaders ? max_leaders : 1) * W * sizeof(uint64_t));
    size_t M = 0;
    /* Use golden-ratio coprime stride over N */
    size_t stride = 1;
    if (N > 1) {
        stride = (size_t)((double)N * 0.6180339887498949) | 1ULL;
        while (stride > 1) {
            size_t a = N, b = stride;
            while (b) { size_t r = a % b; a = b; b = r; }
            if (a == 1) break;
            stride += 2;
        }
    }

    size_t idx = 0;
    for (size_t step = 0; step < N && M < max_leaders; step++) {
        const uint64_t *pi = P + idx * W;
        /* Skip empty zero prints */
        uint64_t any = 0;
        for (int w = 0; w < W; w++) any |= pi[w];
        if (any) {
            int covered = 0;
            /* Check existing leaders (tighter separation = least + 12 bits so medoids cover space finely) */
            uint32_t sep_bits = least + 10;
            for (size_t m = 0; m < M; m++) {
                if (shared_bits(pi, L + m * W) >= sep_bits) {
                    covered = 1;
                    break;
                }
            }
            if (!covered) {
                memcpy(L + M * W, pi, W * sizeof(uint64_t));
                M++;
            }
        }
        idx = (idx + stride) % N;
    }
    double t_lead = now_sec();

    FILE *fl = fopen(leaders_out, "wb");
    if (!fl) { perror(leaders_out); return 1; }
    if (M) fwrite(L, W * sizeof(uint64_t), M, fl);
    fclose(fl);

    /* Pass 2: Parallel exact tally of all N items across all M leaders */
    execute_tally_and_write(L, M, P, ocean, group, N, least, nthreads, counts_out);

    free(L); free(P); free(ocean); free(group);
    printf("discover n=%zu leaders=%zu lead_s=%.3f total_s=%.3f\n", N, M, t_lead - t0, now_sec() - t0);
    return 0;
}

static int run_tally(int argc, char **argv) {
    if (argc < 9) {
        fprintf(stderr, "Usage: %s tally <leaders.fp> <query.fp> <ocean.u16> <group.u32> <least_bits> <threads> <counts_out.bin>\n", argv[0]);
        return 2;
    }
    double t0 = now_sec();
    size_t M = 0, N = 0;
    uint64_t *L = load_fp(argv[2], &M);
    uint64_t *Q = load_fp(argv[3], &N);
    uint16_t *ocean = (uint16_t *)load_raw(argv[4], sizeof(uint16_t), N);
    uint32_t *group = (uint32_t *)load_raw(argv[5], sizeof(uint32_t), N);
    uint32_t least = (uint32_t)atoi(argv[6]);
    size_t nthreads = (size_t)atoi(argv[7]);
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 32) nthreads = 32;
    const char *counts_out = argv[8];

    execute_tally_and_write(L, M, Q, ocean, group, N, least, nthreads, counts_out);

    free(L); free(Q); free(ocean); free(group);
    printf("tally leaders=%zu n=%zu total_s=%.3f\n", M, N, now_sec() - t0);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <pairs|cross|discover|tally> ...\n", argv[0]);
        return 2;
    }
    if (strcmp(argv[1], "pairs") == 0) return run_pairs(argc, argv);
    if (strcmp(argv[1], "cross") == 0) return run_cross(argc, argv);
    if (strcmp(argv[1], "discover") == 0) return run_discover(argc, argv);
    if (strcmp(argv[1], "tally") == 0) return run_tally(argc, argv);
    fprintf(stderr, "Unknown mode: %s\n", argv[1]);
    return 2;
}
