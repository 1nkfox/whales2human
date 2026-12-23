"""The check of a yes: did the coda really come before the turn? See "Check of a yes" in plan.md. Needs numpy.

  python3 -I check_yes.py --look films.csv moves.csv codas.csv [blind.csv] --answers answers.csv [--result result.csv]

Run it where the films are, after next_approach.py has said yes on the same files. It draws 30 of the compared approaches
and names film and place, one after the other. A viewer who has not seen the log turns the sound off, finds the second
in which the change of course begins, and types it. Every answer is saved at once, so the work can be interrupted. To
change an answer, delete its line in answers.csv and start again. Only after the last answer are the codas laid beside
them. If moves.csv has a column "whales", such as who approaches whom, the viewer sees it.

If several logs were put together, the 30 are shared out among them:

  python3 -I check_yes.py --share counts.csv ...      how many approaches to look at in each log
  python3 -I check_yes.py --look ... --number N --result result.csv
  python3 -I check_yes.py --together result.csv ...   the verdict

answers.csv names films and stays with the holder. result.csv has one row per approach: the kind of coda it counted
with, how many seconds late it was noted, and how many seconds the first fresh coda came before the turn. It holds no
film names, dates or times.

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

SEED = 20261223
LOOKED_AT, ALLOWED = 30, 3  # of 30 approaches, at most 3 may be doubtful
MARGIN = 1  # a coda in the second before the turn does not count as before it, as viewers tend to see a turn late
BEFORE, AFTER, SPREAD = 12, 3, 10  # the stretch shown runs from 12-22 s before the noted start to 3-13 s after it
ANSWERS = ("place", "film", "from_s", "to_s", "began_s")
RESULT = ("coda", "noted_late_s", "coda_first_s")


class Place(NamedTuple):
    film: str
    look_from: int
    look_to: int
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
        places.append(Place(names[f], look_from, look_to, " / ".join(whales.get((names[f], noted), [])), noted, first))
    return places


def clock(second):
    return f"{second // 60}:{second % 60:02d}"


def reply(text, place):
    """The second a viewer typed, or None if no beginning could be seen."""
    if text.strip() == "?":
        return None
    typed = re.fullmatch(r"(?:(?:(\d+):)?(\d+):)?(\d+)", text.strip())
    if not typed:
        raise ValueError("Type the time in the film, such as 95 or 1:35. Type ? if you cannot see it begin.")
    hours, minutes, seconds = (int(x or 0) for x in typed.groups())
    second = 3600 * hours + 60 * minutes + seconds
    if second > place.look_to:
        raise ValueError(f"That is after {clock(place.look_to)}. Type ? if no approach begins in this stretch.")
    return second


def ask(places, number, path):
    """Asks for each place that has no answer yet, and saves each answer at once."""
    path, began = pathlib.Path(path), {}
    saved = path.read_text(encoding="utf-8-sig") if path.exists() else ""
    for r in rows(path, *ANSWERS) if saved else []:
        i = int(r["place"])
        if not 1 <= i <= len(places) or [r["film"], r["from_s"], r["to_s"]] != [str(x) for x in places[i - 1][:3]]:
            raise SystemExit(f"{path} holds answers for another log. Name another file.")
        try:
            began[i] = reply(r["began_s"], places[i - 1])
        except ValueError as wrong:
            raise SystemExit(f"{path}, place {i}: {wrong}") from None
    todo = [i for i in range(1, number + 1) if i not in began]
    if todo:
        print(
            "Turn the sound off, and do not open the log. In each stretch a whale changes course towards another one."
        )
        print("Find the second in which this change begins, frame by frame if you can. If it has begun before the")
        print("stretch, go back. If there are several, take the first. Type the time in the film, such as 95 or 1:35.")
        print("Type ? if you cannot see it begin. Ctrl-C stops. Your answers are saved.")
    with open(path, "a", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        if not saved:
            out.writerow(ANSWERS)
        elif not saved.endswith("\n"):
            f.write("\n")
        for done, i in enumerate(todo, number - len(todo)):
            place, last = places[i - 1], None
            stretch = f"look from {clock(place.look_from)} to {clock(place.look_to)}"
            print(f"\n{i} of {number}: film {place.film}, {stretch}" + (f", {place.whales}" if place.whales else ""))
            while i not in began:
                try:
                    text = input("The change of course begins at: ")
                    second = reply(text, place)
                except ValueError as wrong:
                    print(wrong)
                except (EOFError, KeyboardInterrupt):
                    raise SystemExit(f"\nStopped with {done} of {number} answers. Start again to go on.") from None
                else:
                    if second is not None and second < place.look_from and text != last:
                        print(f"That is {place.look_from - second} s before the stretch. Type it again if you mean it.")
                        last = text
                        continue
                    began[i] = second
                    out.writerow((i, *place[:3], "?" if second is None else second))
                    f.flush()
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

    fresh, older = ([r for r in table if r[0] == kind] for kind in ("fresh", "older"))
    for name, part in (("a fresh", fresh), ("an older", older)):
        unseen = sum(r[1] == "" for r in part)
        print(
            f"{len(part)} after {name} coda. Noted late by (s): {listed(r[1] for r in part)}. Not seen to begin: {unseen}"
        )
    print(f"The first fresh coda came before the turn by (s): {listed(r[2] for r in fresh)}")
    if len(table) < LOOKED_AT:
        print(f"These are {len(table)} of {LOOKED_AT}. The verdict needs the results of all logs.")
        return
    bad = sum(map(doubtful, table))
    verdict = "The yes stands." if bad <= ALLOWED else "The yes becomes: cannot tell."
    print(f"doubtful: {bad} of {LOOKED_AT}, at most {ALLOWED} are allowed. {verdict}")


def look(paths, answers, number, result):
    log = read_log(paths)
    length, day, moving, approach, _, coda, blind = log
    if number is None:
        # The same draws of days as in next_approach.py, so that this is the answer it printed.
        say = judge(day, *both(length, moving, approach, coda, blind), np.random.default_rng(20261222), 2000)[0]
        if say != "yes":
            raise SystemExit(f"The rule says {say} on this log. Only a yes needs this check.")
    places = drawn(paths, log)
    number = LOOKED_AT if number is None else number
    if not 1 <= number <= min(LOOKED_AT, len(places)):
        raise SystemExit(f"{number} approaches cannot be drawn. This log has {len(places)} compared ones.")
    table = [beside(p, b) for p, b in zip(places[:number], ask(places, number, answers), strict=True)]
    if result:
        with open(result, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([RESULT, *table])
    print()
    report(table)


def share(paths):
    if judge(*read_counts(paths), np.random.default_rng(20261222), 2000)[0] != "yes":
        raise SystemExit("Put together, these logs do not say yes. Only a yes needs this check.")
    starts = [read_counts([p])[1][:, :, [1, 3]].sum() for p in paths]
    parts = np.random.default_rng(SEED).multivariate_hypergeometric(starts, LOOKED_AT).tolist()
    for path, number in zip(paths, parts, strict=True):
        print(f"{path}: {number}")
    return parts


def together(paths):
    table = []
    for path in paths:
        table += [(r["coda"], *(int(r[c]) if r[c] else "" for c in RESULT[1:])) for r in rows(path, *RESULT)]
    if len(table) != LOOKED_AT:
        raise SystemExit(f"These results hold {len(table)} approaches, not {LOOKED_AT}. See --share.")
    report(table)


def self_test():
    # Approaches that begin at 100 s and are noted at 104 s. The codas: 1 s before that, 2 s before it, an older one, both
    # kinds, and one where the sound was unclear.
    approach, moving, coda, blind = (np.zeros((5, 200), bool) for _ in range(4))
    approach[:, 104] = moving[:, 104:110] = moving[:, 60:70] = blind[4, 81] = True
    for film, heard in enumerate(([99], [98, 100], [85], [85, 98], [98])):
        coda[film, heard] = True
    found = compared(np.full(5, 200), moving, approach, coda, blind)
    assert found == [(0, 104, 70, 99), (1, 104, 70, 98), (2, 104, 70, None)]
    places = [Place("f", 80, 110, "", noted, first) for _, noted, _, first in found]
    assert [beside(p, 100) for p in places] == [("fresh", 4, 1), ("fresh", 4, 2), ("older", 4, "")]
    assert [doubtful(beside(p, 100)) for p in places] == [True, False, False]
    assert [doubtful(beside(p, None)) for p in places] == [True, True, False]
    assert [reply(x, places[0]) for x in ("95", " 1:35 ", "0:01:35", "?")] == [95, 95, 95, None]
    for wrong in ("", "x", "-5", "95.4", "1.35", "111", "1:51"):
        with contextlib.suppress(ValueError):
            raise AssertionError(f"{wrong!r} was taken as {reply(wrong, places[0])}")

    # The whole way, on a made-up log whose approaches are noted 0 to 4 s late. The viewer knows only what is printed.
    rng = np.random.default_rng(3)
    with tempfile.TemporaryDirectory() as folder:
        write_example(folder)
        paths = [f"{folder}/{n}.csv" for n in ("films", "moves", "codas")]
        begun, heard = {}, {}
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

        def run(name, off=lambda: 0, stop_after=None, number=None):
            """A viewer who mistypes now and then, and takes the first approach that is under way in the stretch."""
            screen, typed = io.StringIO(), []

            def type_in(_):
                film, *t = re.findall(r"film (\S+), look from (\d+):(\d+) to (\d+):(\d+)", screen.getvalue())[-1]
                first, last = 60 * int(t[0]) + int(t[1]), 60 * int(t[2]) + int(t[3])
                if len(typed) == stop_after:
                    raise KeyboardInterrupt
                turn = next(start for start, stop in begun[film] if start <= last and stop > first)
                typed.append(clock(last + 1) if len(typed) % 7 == 3 else clock(max(turn + off(), 0)))
                return typed[-1]

            with contextlib.redirect_stdout(screen), mock.patch("builtins.input", type_in):
                look(paths, f"{folder}/{name}.csv", number, f"{folder}/{name}-result.csv")
            return screen.getvalue()

        # What the 30 are, found again from the files alone: a fresh coda is 1 to 10 s older than the noted start less 3 s.
        places = drawn(paths, read_log(paths))[:LOOKED_AT]
        true = [max(start for start, _ in begun[p.film] if start <= p.noted) for p in places]
        fresh = [[c for c in heard[p.film] if 4 <= p.noted - c <= 13] for p in places]
        assert [min(c, default=None) for c in fresh] == [p.coda for p in places]
        bad = sum(bool(c) and min(c) > t - 2 for c, t in zip(fresh, true, strict=True))
        try:
            run("exact", stop_after=12)
            raise AssertionError("Ctrl-C did not stop the program")
        except SystemExit as stopped:
            assert "10 of 30 answers" in str(stopped)
        kept = pathlib.Path(f"{folder}/exact.csv").read_text(encoding="utf-8")
        text = run("exact")
        answers = pathlib.Path(f"{folder}/exact.csv").read_text(encoding="utf-8")
        assert answers.startswith(kept) and "\n10 of 30:" not in text and "\n11 of 30:" in text
        assert [int(r["began_s"]) for r in rows(f"{folder}/exact.csv", *ANSWERS)] == true
        assert f"doubtful: {bad} of 30" in text and "The yes stands." in text and "A and B of f" in text
        text = run("early", lambda: -9)
        assert "becomes: cannot tell" in text and "Type it again if you mean it" in text
        try:
            look([paths[0], paths[1], paths[0].replace("films", "none")], f"{folder}/none-answers.csv", None, None)
            raise AssertionError("A log that does not say yes was checked")
        except SystemExit as refused:
            assert "Only a yes" in str(refused)

        # The same log three times shares the 30. Each part looks at the first ones of the same draw.
        log = read_log(paths)
        for k in range(3):
            write_counts(f"{folder}/{k}.csv", log[1], *both(log[0], *log[2:4], *log[5:]))
        with contextlib.redirect_stdout(io.StringIO()) as screen:
            parts = share([f"{folder}/{k}.csv" for k in range(3)])
            for k, number in enumerate(parts):
                run(f"part{k}", number=number)
            together([f"{folder}/part{k}-result.csv" for k in range(3)])
        bad = sum(bool(c) and min(c) > t - 2 for n in parts for c, t in zip(fresh[:n], true[:n], strict=True))
        assert sum(parts) == LOOKED_AT and f"doubtful: {bad} of 30" in screen.getvalue()
    print("self-test passed: planted cases, a viewer at the prompt with a break and wrong keys, three logs together")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--look", nargs="+", metavar="CSV")
    ap.add_argument("--answers", metavar="CSV")
    ap.add_argument("--number", type=int, help="only if several logs were put together, see --share")
    ap.add_argument("--result", metavar="CSV")
    ap.add_argument("--share", nargs="+", metavar="CSV")
    ap.add_argument("--together", nargs="+", metavar="CSV")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
    if a.look:
        if len(a.look) not in (3, 4) or not a.answers:
            ap.error("--look needs films.csv, moves.csv, codas.csv, blind.csv if there is one, and --answers")
        if a.number is not None and not a.result:
            ap.error("--number needs --result")
        look(a.look, a.answers, a.number, a.result)
    if a.share:
        share(a.share)
    if a.together:
        together(a.together)


if __name__ == "__main__":
    main()
