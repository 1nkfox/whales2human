"""The check of a yes: did the coda really come before the turn? See "Check of a yes" in plan.md. Needs numpy.

  python3 -I check_yes.py --look films.csv moves.csv codas.csv [blind.csv] --answers answers.csv

Run it where the films are, after next_approach.py has said yes on the same files. It draws 30 of the compared approaches
and names film and place, one after the other. A viewer who has not seen the log turns the sound off, finds the second
in which the change of course begins, and types it. Every answer is saved at once, so the work can be interrupted. To
change an answer, delete its line in answers.csv and start again. Only after the last answer are the codas laid beside
them. If moves.csv has a column "whales", such as who approaches whom, the viewer sees it. It must hold names only.

answers.csv names films and stays with the holder. answers-result.csv is the file to send. It has one row per approach:
the kind of coda it counted with, how many seconds late it was noted, how many seconds the first fresh coda came before
the turn, and how many approaches this log compares. It holds no film names, dates or times.

If several logs said yes together, the 30 are shared out among them. Their results then decide together:

  python3 -I check_yes.py --share counts.csv ...                        how many approaches to look at in each log
  python3 -I check_yes.py --look ... --answers answers.csv --number N   where the films are
  python3 -I check_yes.py --share counts.csv ... --results answers-result.csv ...

  python3 -I check_yes.py --self-test
"""

import argparse
import contextlib
import csv
import io
import pathlib
import re
import sys
import tempfile
from typing import NamedTuple
from unittest import mock

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from next_approach import (
    REST,
    WIN,
    both,
    count,
    earlier,
    judge,
    read_counts,
    read_log,
    rows,
    write_counts,
    write_example,
)

SEED = 20261223  # fixed, so that nobody can draw again until a yes passes
LOOKED_AT, ALLOWED = 30, 3  # of 30 approaches, at most 3 may be doubtful
MARGIN = 1  # a coda in the second before the turn does not count as before it, as viewers tend to see a turn late
BEFORE, AFTER, SPREAD = 12, 3, 10  # the stretch shown runs from 12-22 s before the noted start to 3-13 s after it
ANSWERS = ("place", "film", "from_s", "to_s", "began")
RESULT = ("coda", "noted_late_s", "coda_first_s", "compared")
TASK = """Turn the sound off, and do not open the log. In each stretch a whale changes course and closes in on another one.
Find the second in which it begins to turn, frame by frame if you can. Type the time in the film, such as 95 or 1:35.
If it began before the stretch, go back and type that time. If this happens more than once in the stretch, only the
first time counts. Type ? if you cannot see that one begin, for example because the whale is already on its way when it
comes into view. Ctrl-C stops. Your answers are saved."""


class Place(NamedTuple):
    film: str
    look_from: int
    look_to: int
    last: int  # last second of the film
    whales: str
    noted: int  # the noted start, never shown to the viewer
    coda: int | None  # the first fresh coda, or None if the approach counted with an older one


def compared(length, moving, approach, coda, blind):
    """Every approach in the main count: film, noted start, end of the move before it, and its first fresh coda."""
    under_way, start = earlier(moving, approach)
    found = []
    for (f, noted), (_, placed) in zip(np.argwhere(approach), np.argwhere(start), strict=True):
        if not 2 * WIN <= placed < length[f] or under_way[f, placed - REST : placed].any():
            continue
        fresh = np.flatnonzero(coda[f, placed - WIN : placed]) + placed - WIN
        older = coda[f, placed - 2 * WIN : placed - WIN].any()
        if (fresh.size > 0) != older and not blind[f, placed - 2 * WIN : placed + 1].any():
            before = np.flatnonzero(moving[f, :noted])
            free = before[-1] + 1 if before.size else 0
            found.append((f, noted, free, fresh[0] if fresh.size else None))
    table = count(length, under_way, start, coda, blind).sum((0, 1))
    if [table[1], table[3]] != [sum(x[3] is not None for x in found), sum(x[3] is None for x in found)]:
        raise SystemExit("These are not the approaches that next_approach.py compares. Please report this.")
    return found


def drawn(paths, log):
    """All compared approaches in random order. Where the noted start lies in the stretch shown is random too."""
    length, _, moving, approach, _, coda, blind = log
    names = sorted(r["film"] for r in rows(paths[0], "film"))
    whales = {}
    for r in rows(paths[1], "film", "kind", "start_s"):
        if r["kind"] == "approach" and r.get("whales"):
            whales.setdefault((r["film"], int(float(r["start_s"]))), []).append(r["whales"])
    found = compared(length, moving, approach, coda, blind)
    rng = np.random.default_rng(SEED)
    order, shift = rng.permutation(len(found)), rng.integers(0, SPREAD + 1, len(found))
    places = []
    for i, k in zip(order, shift, strict=True):
        f, noted, free, first = found[i]
        look_from, look_to = max(noted - BEFORE - k, free), min(noted + AFTER + SPREAD - k, length[f] - 1)
        who = " / ".join(whales.get((names[f], noted), []))
        places.append(Place(names[f], look_from, look_to, length[f] - 1, who, noted, first))
    return places


def clock(second):
    hours, minutes, seconds = second // 3600, second // 60 % 60, second % 60
    return f"{hours}:{minutes:02d}:{seconds:02d}" if hours else f"{minutes}:{seconds:02d}"


def reply(text, last):
    """The second a viewer typed, or None if no beginning can be seen."""
    if text.strip() == "?":
        return None
    if not re.fullmatch(r"\d+(:[0-5]\d){0,2}", text.strip()):
        raise ValueError("Type the time in the film, such as 95 or 1:35. Type ? if you cannot see it begin.")
    second = 0
    for part in text.split(":"):
        second = 60 * second + int(part)
    if second > last:
        raise ValueError(f"The film ends at {clock(last)}.")
    return second


def saved(path, places):
    """The answers in the file, by place."""
    began = {}
    for r in rows(path, *ANSWERS):
        try:
            i, second = int(r["place"]), None if r["began"] == "?" else int(r["began"])
        except (TypeError, ValueError):
            raise SystemExit(f"{path}: this row cannot be read: {r}") from None
        if not 1 <= i <= len(places) or [r["film"], r["from_s"], r["to_s"]] != [str(x) for x in places[i - 1][:3]]:
            raise SystemExit(f"{path} does not fit this log. Name another file.")
        if i in began:
            raise SystemExit(f"{path} has two answers for place {i}. Delete one of the two lines.")
        began[i] = second
    return began


def ask(places, number, path):
    """Asks for each place that has no answer yet, and saves each answer at once."""
    path = pathlib.Path(path)
    kept = path.read_text(encoding="utf-8-sig") if path.exists() else ""
    began = saved(path, places) if kept else {}
    todo = [i for i in range(1, number + 1) if i not in began]
    if todo:
        print(TASK)
    with open(path, "a", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        if not kept:
            out.writerow(ANSWERS)
        elif not kept.endswith("\n"):
            f.write("\n")
        for done, i in enumerate(todo, number - len(todo)):
            place, before = places[i - 1], None
            stretch = f"look from {clock(place.look_from)} to {clock(place.look_to)}"
            print(f"\n{i} of {number}: film {place.film}, {stretch}" + (f", {place.whales}" if place.whales else ""))
            while True:
                try:
                    second = reply(input("It begins to turn at: "), place.last)
                except ValueError as wrong:
                    print(wrong)
                    continue
                except (EOFError, KeyboardInterrupt):
                    raise SystemExit(f"\nStopped with {done} of {number} answers. Start again to go on.") from None
                if second is None or second == before or place.look_from <= second <= place.look_to:
                    break
                print("That is outside the stretch. Type it again if you mean it.")
                before = second
            out.writerow((i, *place[:3], "?" if second is None else second))
            f.flush()
    began = saved(path, places)
    return [began[i] for i in range(1, number + 1)]


def beside(place, began):
    """Kind of coda, seconds noted late, and seconds from the first fresh coda to the turn. Empty where not known."""
    kind = "older" if place.coda is None else "fresh"
    return kind, "" if began is None else place.noted - began, "" if None in (began, place.coda) else began - place.coda


def doubtful(row):
    """Counted with a fresh coda, but none came 2 s or more before the turn, or no turn could be seen to begin."""
    return row[0] == "fresh" and (row[2] == "" or row[2] <= MARGIN)


def report(table):
    def listed(values):
        return " ".join(str(x) for x in sorted(x for x in values if x != "")) or "-"

    print("Seconds, where minus means noted early, or a coda after the turn:")
    fresh, older = ([r for r in table if r[0] == kind] for kind in ("fresh", "older"))
    for name, part in (("a fresh", fresh), ("an older", older)):
        unseen = sum(r[1] == "" for r in part)
        print(f"{len(part)} after {name} coda, {unseen} not seen to begin. Noted late by: {listed(r[1] for r in part)}")
    print(f"The first fresh coda came before the turn by: {listed(r[2] for r in fresh)}")


def decide(table):
    bad = sum(map(doubtful, table))
    verdict = "The yes stands." if bad <= ALLOWED else "The yes becomes: cannot tell."
    print(f"doubtful: {bad} of {LOOKED_AT}, at most {ALLOWED} are allowed. {verdict}")


def look(paths, answers, number):
    log = read_log(paths)
    length, day, moving, approach, _, coda, blind = log
    if number is None:
        # The same draws of days as in next_approach.py, so that this is the answer it printed.
        say = judge(day, *both(length, moving, approach, coda, blind), np.random.default_rng(20261222), 2000)[0]
        if say != "yes":
            raise SystemExit(f"The rule says {say} on this log. Only a yes needs this check.")
    places = drawn(paths, log)
    asked = LOOKED_AT if number is None else number
    if not 1 <= asked <= min(LOOKED_AT, len(places)):
        raise SystemExit(f"{asked} approaches cannot be drawn. This log has {len(places)} compared ones.")
    began = ask(places, asked, answers)
    table = [beside(p, b) for p, b in zip(places[:asked], began, strict=True)]
    result = pathlib.Path(answers).with_name(pathlib.Path(answers).stem + "-result.csv")
    with open(result, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([RESULT, *((*r, len(places)) for r in table)])
    print(f"\nWrote {result}, without film names, dates or times.")
    report(table)
    if number is None:
        decide(table)
    else:
        print("This is one part. The verdict needs the results of all logs, see --share.")


def share(counts, results):
    """How many of the 30 to look at in each log or, with their results, the verdict on the yes they gave together."""
    if judge(*read_counts(counts), np.random.default_rng(20261222), 2000)[0] != "yes":
        raise SystemExit("Put together, these logs do not say yes. Only a yes needs this check.")
    starts = [int(read_counts([p])[1][:, :, [1, 3]].sum()) for p in counts]
    parts = np.random.default_rng(SEED).multivariate_hypergeometric(starts, LOOKED_AT).tolist()
    if not results:
        for path, number in zip(counts, parts, strict=True):
            print(f"{path}: {number or 'nothing to look at'}")
        return
    asked = [x for x in zip(counts, parts, starts, strict=True) if x[1]]
    if len(set(results)) != len(asked):
        raise SystemExit(
            f"--results needs {len(asked)} different files: " + ", ".join(f"{n} from {p}" for p, n, _ in asked)
        )
    table = []
    for path, (log, number, compares) in zip(results, asked, strict=True):
        part = [(r["coda"], *(int(r[c]) if r[c] else "" for c in RESULT[1:])) for r in rows(path, *RESULT)]
        if len(part) != number or any(r[3] != compares for r in part):
            raise SystemExit(f"{path} is not the result of {number} approaches from the log of {log}")
        if any(r[0] not in ("fresh", "older") or (r[2] == "") != (r[0] == "older" or r[1] == "") for r in part):
            raise SystemExit(f"{path} has a row that check_yes.py cannot have written")
        table += part
    report(table)
    decide(table)


def refused(run, *words):
    try:
        run()
    except SystemExit as stopped:
        assert all(w in str(stopped) for w in words), stopped
    else:
        raise AssertionError(f"not refused: {words}")


def self_test():
    # Approaches that begin at 100 s and are noted at 104 s. The codas: 1 s before that, 2 s before it, an older one, both
    # kinds, and one where the sound was unclear.
    approach, moving, coda, blind = (np.zeros((5, 200), bool) for _ in range(4))
    approach[:, 104] = moving[:, 104:110] = moving[:, 60:70] = blind[4, 81] = True
    for film, heard in enumerate(([99], [98, 100], [85], [85, 98], [98])):
        coda[film, heard] = True
    found = compared(np.full(5, 200), moving, approach, coda, blind)
    assert found == [(0, 104, 70, 99), (1, 104, 70, 98), (2, 104, 70, None)]
    places = [Place("f", 80, 110, 199, "", noted, first) for _, noted, _, first in found]
    assert [beside(p, 100) for p in places] == [("fresh", 4, 1), ("fresh", 4, 2), ("older", 4, "")]
    assert [doubtful(beside(p, 100)) for p in places] == [True, False, False]
    assert [doubtful(beside(p, None)) for p in places] == [True, True, False]
    assert [reply(x, 3700) for x in ("95", " 1:35 ", "1:01:35", "61:35", "?")] == [95, 95, 3695, 3695, None]
    assert [clock(x) for x in (5, 95, 3695)] == ["0:05", "1:35", "1:01:35"]
    for wrong in ("", "x", "-5", "95.4", "1.35", "1:5", "1:60", "200", "3:20"):
        with contextlib.suppress(ValueError):
            raise AssertionError(f"{wrong!r} was taken as {reply(wrong, 199)}")

    # The whole way, on a made-up log whose approaches are noted 0 to 4 s late. The viewer knows only what is printed.
    rng = np.random.default_rng(3)
    with tempfile.TemporaryDirectory() as folder:
        write_example(folder)
        paths = [f"{folder}/{n}.csv" for n in ("films", "moves", "codas")]
        begun, heard = {}, {}
        ends = {r["film"]: int(r["length_s"]) - 1 for r in rows(paths[0], "film", "length_s")}
        moves = rows(paths[1], "film", "kind", "start_s", "stop_s")
        for r in moves:
            start, stop = int(r["start_s"]), int(r["stop_s"])
            if r["kind"] == "approach":
                begun.setdefault(r["film"], []).append((start, stop))
                r |= {"start_s": min(start + int(rng.integers(0, 5)), stop - 1), "whales": f"A and B of {r['film']}"}
        for r in rows(paths[2], "film", "start_s"):
            heard.setdefault(r["film"], []).append(int(r["start_s"]))
        with open(paths[1], "w", newline="", encoding="utf-8") as f:
            out = csv.DictWriter(f, ["film", "kind", "start_s", "stop_s", "whales"])
            out.writeheader()
            out.writerows(moves)
        pathlib.Path(f"{folder}/none.csv").write_text("film,start_s\n", encoding="utf-8")  # no codas, so no yes

        def run(name, off=0, stop_after=None, number=None):
            """A viewer who mistypes now and then, and takes the first approach that is under way in the stretch."""
            screen, typed = io.StringIO(), []

            def type_in(_):
                film, *t = re.findall(r"film (\S+), look from (\d+):(\d+) to (\d+):(\d+)", screen.getvalue())[-1]
                first, last = 60 * int(t[0]) + int(t[1]), 60 * int(t[2]) + int(t[3])
                if len(typed) == stop_after:
                    raise KeyboardInterrupt
                turn = next(start for start, stop in begun[film] if start <= last and stop > first)
                typed.append("9:99" if len(typed) % 7 == 3 else clock(min(max(turn + off, 0), ends[film])))
                return typed[-1]

            with contextlib.redirect_stdout(screen), mock.patch("builtins.input", type_in):
                look(paths, f"{folder}/{name}.csv", number)
            return screen.getvalue()

        # What the 30 are, found again from the files alone: a fresh coda is 1 to 10 s older than the noted start less 3 s.
        places = drawn(paths, read_log(paths))[:LOOKED_AT]
        true = [max(start for start, _ in begun[p.film] if start <= p.noted) for p in places]
        fresh = [[c for c in heard[p.film] if 4 <= p.noted - c <= 13] for p in places]
        assert [min(c, default=None) for c in fresh] == [p.coda for p in places]
        bad = sum(bool(c) and min(c) > t - 2 for c, t in zip(fresh, true, strict=True))
        exact = pathlib.Path(f"{folder}/exact.csv")
        refused(lambda: run("exact", stop_after=12), "10 of 30 answers")
        kept = exact.read_text(encoding="utf-8")
        text = run("exact")
        assert (
            exact.read_text(encoding="utf-8").startswith(kept) and "\n10 of 30:" not in text and "\n11 of 30:" in text
        )
        assert [int(r["began"]) for r in rows(exact, *ANSWERS)] == true
        assert f"doubtful: {bad} of 30" in text and "The yes stands." in text and "A and B of f" in text
        with open(exact, "a", encoding="utf-8") as f:
            f.write(kept.splitlines()[1] + "\n")
        refused(lambda: run("exact"), "two answers for place 1")
        for name, off, verdict in (("early", -9, "becomes: cannot tell"), ("late", 14, "The yes stands.")):
            text = run(name, off)
            assert verdict in text and "Type it again if you mean it" in text
        none = [paths[0], paths[1], f"{folder}/none.csv"]
        refused(lambda: look(none, f"{folder}/none-answers.csv", None), "Only a yes")

        # The same log three times shares the 30. Each part looks at the first ones of the same draw.
        counts, results = ([f"{folder}/{k}{end}.csv" for k in range(3)] for end in ("", "-part-result"))
        for path, log in ((f"{folder}/none-counts.csv", read_log(none)), *((c, read_log(paths)) for c in counts)):
            write_counts(path, log[1], *both(log[0], *log[2:4], *log[5:]))
        refused(lambda: share([f"{folder}/none-counts.csv"], []), "do not say yes")
        with contextlib.redirect_stdout(io.StringIO()) as screen:
            share(counts, [])
            parts = [int(n) for n in re.findall(r": (\d+)$", screen.getvalue(), re.MULTILINE)]
            texts = [run(f"{k}-part", number=number) for k, number in enumerate(parts)]
            share(counts, results)
        bad = sum(bool(c) and min(c) > t - 2 for n in parts for c, t in zip(fresh[:n], true[:n], strict=True))
        assert sum(parts) == LOOKED_AT and f"doubtful: {bad} of 30" in screen.getvalue()
        assert all("doubtful" not in x and "--share" in x for x in texts)
        refused(lambda: share(counts, [results[0], results[0], results[2]]), "3 different files")
        refused(lambda: share(counts[:2], results[:2]), "is not the result of")
        whole = pathlib.Path(results[0]).read_text(encoding="utf-8")
        for old, new in (("fresh,", "Fresh,"), (f",{len(drawn(paths, log))}", ",7")):
            pathlib.Path(results[0]).write_text(whole.replace(old, new, 1), encoding="utf-8")
            refused(lambda: share(counts, results), results[0])
    print("self-test passed: planted cases, a viewer at the prompt with a break and wrong keys, three logs together")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--look", nargs="+", metavar="CSV")
    what.add_argument("--share", nargs="+", metavar="CSV")
    what.add_argument("--self-test", action="store_true")
    ap.add_argument("--answers", metavar="CSV", help="with --look: where the answers are saved")
    ap.add_argument("--number", type=int, help="with --look: only if several logs said yes together, see --share")
    ap.add_argument("--results", nargs="+", metavar="CSV", help="with --share: in the order of the logs")
    a = ap.parse_args()
    if a.self_test:
        self_test()
    elif a.share:
        share(a.share, a.results)
    elif len(a.look) not in (3, 4) or not a.answers:
        ap.error("--look needs films.csv, moves.csv, codas.csv, blind.csv if there is one, and --answers")
    else:
        look(a.look, a.answers, a.number)


if __name__ == "__main__":
    main()
