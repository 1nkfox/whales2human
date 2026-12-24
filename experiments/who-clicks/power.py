"""power.py: what could questions 4 and 5 find? Made-up seasons on the 38 test nights, share of runs with p <= .05"""
import numpy as np

rng = np.random.default_rng(1)
NIGHTS = np.r_[np.arange(25), np.arange(38, 51)]                         # 21 November to 15 December, 29 December to 10 January


def stay(days, present, runs=200, males=12, draws=300):
    """Males come at random, stay for days on average and are heard on this share of nights. A visit's voice is off by .015 ms"""
    found = 0
    for _ in range(runs):
        if days:
            come = rng.uniform(-5 * days, 51, rng.poisson(males / days * (51 + 5 * days)))
            leave, voice = come + rng.exponential(days, len(come)), rng.normal(7.1, .42, len(come))
            here = [np.flatnonzero((come <= n) & (n <= leave) & (rng.random(len(come)) < present)) for n in NIGHTS]
            V, at = np.concatenate([voice[k] for k in here]), np.repeat(np.arange(len(NIGHTS)), [len(k) for k in here])
        else:
            at = np.repeat(np.arange(len(NIGHTS)), rng.poisson(males * present, len(NIGHTS)))
            V = rng.normal(7.1, .42, len(at))
        D = abs(np.subtract.outer(*[V + rng.normal(0, .015, len(V))] * 2))
        up = np.triu(np.ones_like(D, bool), 1)
        like, wide = up & (D < .03), up & (D >= .1) & (D < .25)

        def score(names):
            L = abs(np.subtract.outer(names[at], names[at]))
            return np.subtract(*[like[m].sum() / max(wide[m].sum(), 1) for m in ((L >= 1) & (L <= 7), L >= 14)])
        null = [score(rng.permutation(NIGHTS)) for _ in range(draws)]
        found += (1 + np.sum(np.array(null) >= score(NIGHTS))) / (1 + draws) <= .05
    return found / runs


def leave(usual, share, nights=19, runs=4000):
    """Pairs come in nights as in development, about 80 in all. Half of the nights carry the whole habit"""
    size = rng.choice([1, 2, 3, 11, 6, 2], (runs, nights))
    p = usual + np.where(rng.random((runs, nights)) < .5, 0, 2 * (share - usual))
    got, null = (rng.binomial(size, q).sum(1) / size.sum(1) for q in (p, usual))
    return np.mean(got > np.quantile(null, .975))


for days, present in ((0, .45), (5, .45), (12, .45), (12, .2)):
    print(f"4. {f'stay of {days} days' if days else 'strangers every night'}, heard on {present:.0%} of nights: found in {stay(days, present):.0%}")
for usual in (.05, .08):
    print(f"5. usual share {usual:.0%}:", ", ".join(f"a true {s:.0%} found in {leave(usual, s):.0%}" for s in (usual, .10, .15, .20, .25)))
