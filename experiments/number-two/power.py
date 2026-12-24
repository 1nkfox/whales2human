"""Could test 2a of T-1852 still have found a direction once the numbers are renamed?
Asked by @DenisSergeevitch in his review of the plan. Rule: last note of plan.md.   python3 -I power.py D [published | renamed]

The author's own check (diagnostic D4 of T-1852) runs unchanged: into made-up sequences with the real days, lengths and kinds
of coda it plants a cycle of the three commonest kinds, followed at a step in the share q of the cases, and counts how often
his test finds a direction (p < .025).
"""
import pathlib, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent))
import rerun as r  # noqa: E402

D = pathlib.Path(sys.argv[1]).resolve()
GRID = (.10, .15, .20, .25, .30)


def sequences(how, seed=0):
    """The sequences by number that test 2a reads, already without repeats and with 8 steps' worth of codas or more."""
    import coda_order_reversibility as author
    with tempfile.TemporaryDirectory() as t:
        tables = [(f, [dict(x) for x in rows]) for f, rows in T]
        r.write(pathlib.Path(t) / "d", D, tables, how, seed, "tag")
        path = pathlib.Path(t) / "d" / r.S19
        author_rows = author.load_s19a(path)[0]
    out = {}
    for kind in ("COUNT", "RHYTHM_DET"):
        c = [(x["day"], author.collapse_sequence(x[kind], "no_repeat"), x["seq_id"][1]) for x in author_rows]
        out[kind] = [x for x in c if len(x[1]) >= author.MIN_COLLAPSED]
    return out


T = r.conversations(D)
for how in sys.argv[2:] or ("published", "renamed"):
    from coda_order_reversibility_diagnostics import empirical_power_curve
    for kind, seqs in sequences({"published": "published", "renamed": "talk"}[how]).items():
        steps = sum(len(s) - 1 for _, s, _ in seqs)
        hers = sum(len(s) - 1 for _, s, w in seqs if w == "1")
        print(f"{how}, {kind}: {len(seqs)} sequences on {len({d for d, _, _ in seqs})} dates, {steps} steps, {hers} of them the wearers'")
        for trials, seed in ((100, 20261223), (400, 1)):
            p = empirical_power_curve([(d, s) for d, s, _ in seqs], GRID if trials == 400 else (.05, .10, .15, .20, .25, .30), trials, 1000, seed)
            print(f"   {trials} made-up tables, seed {seed}: " + ", ".join(f"{q:.0%} {v:.0%}" if trials == 100 else f"{q:.0%} {v:.1%}" for q, v in p.items()), flush=True)
