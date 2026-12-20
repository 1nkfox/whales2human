# Coda translator — exploratory audio → six-language readout

> **Research in progress / исследование продолжается.** This is an exploratory tool and synthesis, **not** a new
> recipient-behaviour discovery and not a proven translation of whale language. The four launch findings are unchanged.

**Model, trainer code, utilities, weights and data notes live in a separate public repository:**
https://github.com/neurogen-dev/whale-coda-translator

## What the tool does

One sperm-whale coda WAV is mapped to a structured acoustic interpretation and a short text readout in:

**Русский · English · Português · Español · العربية · 中文**

The readout reports a coda-type guess (19 frequent types) with confidence/top-3, estimated depth/state,
vowel-like quality (a/i/mixed), movement direction, behavioural register, social-context heuristic and a
six-language sentence with an explicit uncertainty disclaimer.

## Architecture

- **Coda type**: log-mel 64×124 → small CNN encoder (64-d) → logistic linear probe (released `audio_cnn_final.pt` + `cnn_probe.joblib`).
- **Depth, vowel, direction**: frozen **AST** AudioSet embeddings (768-d; `MIT/ast-finetuned-audioset-10-10-0.4593`) →
  Ridge/logistic probes (`ast_aux_probes.joblib`), fitted on 94 ATWOOD clips with S06 depth.
- **Fallback**: duration rule from Codex (<0.5 s descent; >1.4 s ascent) when AST direction confidence <0.6.
- **Register/social**: heuristic mapping of predicted coda type from our behavioural analysis.

The AST base model is downloaded by `transformers` and is not redistributed; original whale data are not bundled.

## Evidence and limitations

| Item | Result | Status |
|---|---|---|
| CNN type classifier trained from scratch (19 classes, 1,360 clips) | StratifiedKFold acc **0.651**, balanced acc **0.235**; GroupKFold by unit acc 0.430, balanced 0.101 | Honest CV (encoder retrained per fold); weak on imbalanced classes |
| Released type head (CNN encoder + logistic probe) | probe CV acc **0.679**, balanced **0.594** | **Optimistic**: encoder trained on all clips |
| AST depth probe | log10-depth CV R² **0.884** | 94 ATWOOD clips, one session — same-session only |
| AST shallow/deep; vowel; direction probes | acc **0.989**; **0.914**; 3-class acc **0.989** | Same-session CV, one individual; not cross-session evidence |
| First-interval rule (Codex) | **951/1300 = 73.2%** held-out vs 54.7% majority; lead check 75.5% on 934 rows | Descriptive; not a command/word |
| Codex AST audit (2026-12-21) | length only 95/108; zeros with old file length **85/108**; full file 107/108 random vs 99/108 time-block | High AST scores are inflated by duration/silence/background/session |

**Important latest update by Codex (2026-12-21).** Codex independently retrained/audited the signal models and
found that a classifier using only file length or silence with the old length already reaches 85–95/108 correct;
therefore the AST auxiliary probe metrics above (depth R² .884; acc .989) are **within-session and inflated**,
not proof of decoding. Codex also advanced the acoustic models:

- **Click detector v3** adds phase-coherence features (0.5–2, 2–4, 4–8 kHz): recall 435/599 unchanged, accepted >0.5
  rises 325/382 → **379/436** (86.9%), weighted MSE 0.1825 → 0.1487. **v4** adds noise/contrast features and
  noise-augmented training: originals **441/599**, mixtures **387/599**; accepted 389/449 and 338/398. Default v3;
  v4 via `wav --robust`.
- **Two-regime first pause**: <60 ms + 8–10 clicks → 38/39 descent (median 73.5 m); <60 ms + ≥12 clicks → all 44
  at surface (0.1–5.91 m, median 3.63 m). Extended rule: **998/1300 = 76.8%** vs 955/1300.
- **Echo-based depth without pressure**: 75/104 within 5 m (86/104 incl. head position), 92/104 within 10 m,
  median absolute error **1.98 m**; automatic abstention retains 91/196, 86/91 within 10 m.
- **S05 correction**: the earlier S05 role-transfer gain was an artifact of a trivial next-number rule
  (3782/3794); `SegmentWhale` cannot identify individuals.
- Echoes are strong and source-specific (own codas 49/50 positive after direct click, 29/29 additional);
  48 kHz towed files have an unresolved alignment issue; a 32.5 Hz periodic array artifact appears in 250/255
  very fast windows. These are context/path effects, not demonstrated intentional coding.

## Wider decoded layers (exploratory synthesis)

- **Resonance ↔ depth/state**: `f1pk ≈ 3829 + 1108·ln(P_atm)` (R²=.604); Spearman(f1pk, depth)=+.808 (n=904);
  a vs i median depth 71.7 vs 6.95 m; raw-audio peak–depth correlation +.597 on 94 ATWOOD clips.
- **Duration ↔ movement direction**: Spearman(duration, speed)=−.653; duration-only AUC 0.892–0.961.
- **Clan/unit dialect**: rhythm → clan acc .773 (balanced .708), MI=2.016 bits (rq3); ETP acc .864.
- **A–B–A motif**: P(a=c | a≠b,b≠c)=.520 vs Markov-1 surrogate .293 (Assayag per whale);
  ETP .301 vs .121; survives depth control. Inserted B usually longer (70% vs 46%, p=.0009).
- **Listener-response semantics**: after partner fast coda focal acceleration +0.105 m/s (p=.002);
  type-specific addressivity beyond depth/duration/tag p=9e−8; consecutive response latencies anti-correlate
  (Spearman −.301, ABAB −.384; S01 replication −.311/−.384).
- **Not decoded**: lexicon/grammar ≥2, proof of command use, sex differences (coda datasets are all female),
  significant age effects (small n), amplitude/binaural semantics (mostly rig).

## Reproducing

```bash
git clone https://github.com/neurogen-dev/whale-coda-translator
cd whale-coda-translator
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python whale_translator.py /path/to/clip.wav --lang ru,en
python whale_translator.py /path/to/clip.wav --json
```

Training/retraining scripts and exact commands are in the model repository (`build_mel_dataset.py`,
`train_cnn_type.py`, `train_ast_probes.py`, `evaluate_cv.py`). Example output: `examples.json`.
Raw audio and primary annotation tables are not redistributed here; sources are credited in the [source ledger](../../SOURCES.md)
and in the model repository's `docs/SOURCES.md`.

## Claim limit

The model outputs probabilistic acoustic interpretations; it does not translate a lexicon, prove intent or replace
an independent listener experiment. Its value is as a reproducible, inspectable baseline for searching new
acoustics and as a collection point for the decoded layers. **Research continues.**
