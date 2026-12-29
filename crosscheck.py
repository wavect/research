"""Independent checks for Wavect Research 1.2.0 using only the CSV files.

Run python3 crosscheck.py alongside verify.py. No notebook code is executed.
"""
from collections import defaultdict
import csv
from datetime import datetime
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent / "studies"


def read(study, file="input"):
    with (ROOT / study / (file + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def polling():
    # Test every schedule directly in milliseconds, without interval marking.
    def stamp(s):
        return round(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp() * 1000)
    data = read("status-polling")
    for row in read("status-polling", "results"):
        selected = [r for r in data if r["state"] == "resolved"
                    and row["page"] in ("both", r["page"])
                    and (row["scope"] == "all" or r["impact"] != "none")]
        assert all(r["first_open_update"] or r["updates"] == "1" for r in selected)
        windows = [(stamp(r["first_open_update"]), stamp(r["resolution_update"]))
                   for r in selected if r["first_open_update"]]
        period = int(row["seconds"]) * 1000
        counts = [sum((phase - a) % period < b - a for a, b in windows)
                  for phase in range(0, period, 1000)]
        assert int(row["closed"]) == len(selected)
        assert int(row["resolution_only"]) == len(selected) - len(windows)
        assert (min(counts), max(counts), counts[0]) == tuple(
            int(row[k]) for k in ("min_seen", "max_seen", "phase_zero_seen"))
        assert round(sum(counts) / len(counts), 4) == float(row["average_seen"])
        assert median(counts) == float(row["median_seen"])
        assert int(row["guaranteed"]) == sum(
            all((phase-a) % period < b-a for phase in range(0, period, 1000))
            for a, b in windows)


def amounts():
    # Check formatting by reconstructing the exact string from integer cents.
    groups = defaultdict(dict)
    for r in read("ocr-amounts"):
        key = tuple(r[k] for k in ("panel", "font", "pt", "locale", "line"))
        digits = "".join(c for c in r["observed"] if c in "0123456789")
        number = int(digits) if digits else None
        strict = None
        if number is not None:
            canonical = f"{number // 100:,}.{number % 100:02d}"
            if r["locale"] == "DE":
                canonical = canonical.translate(str.maketrans(".,", ",."))
            if canonical == r["observed"]:
                strict = number
        assert r["mode"] not in groups[key]
        groups[key][r["mode"]] = dict(strict=strict, digits=number,
            confidence=float(r["confidence"]), gold=int(r["cents"]))
    assert len(groups) == 640
    assert all(len(g) == 7 and len({v["gold"] for v in g.values()}) == 1
               for g in groups.values())
    for r in read("ocr-amounts", "results"):
        panels = {"initial": "AB", "followup": "CDEF"}.get(r["panel"], r["panel"])
        eligible = [g for k, g in groups.items() if k[0] in panels and r["locale"] in ("both", k[3])]
        errors = []
        for g in eligible:
            selected = [g[m] for m in r["mode"].split("+")]
            v = selected[0][r["parser"]]
            if v is not None and all(x[r["parser"]] == v and
                    x["confidence"] >= int(r["threshold"]) for x in selected):
                errors.append(abs(v - selected[0]["gold"]))
        assert [len(eligible), len(errors), len(eligible)-len(errors),
                sum(e > 0 for e in errors), sum(errors)] == [
            int(r[k]) for k in ("n", "accepted", "review", "wrong", "absolute_error_cents")]


def retrieval():
    # Score the actual candidate IDs for the top three and the split budget.
    data = read("ai-act-retrieval")
    prompts = read("ai-act-retrieval", "questions")
    assert len(prompts) == len({p["article"] for p in prompts}) == 30
    for r in data:
        source = next(p for p in prompts if p["article"] == r["article"])
        assert source[r["lang"] + "_" + r["style"]] == r["question"]
    for row in read("ai-act-retrieval", "results"):
        if row["k"] != "3" and row["method"] != "union3+3":
            continue
        methods = ["words", "grams"] if row["method"] == "union3+3" else [row["method"]]
        seen = {"formal": set(), "plain": set()}
        for r in data:
            if row["language"] in ("both", r["lang"]) and r["method"] in methods:
                if r["article"] in r["top_five"].split()[:3]:
                    seen[r["style"]].add((r["lang"], r["article"]))
        f, p = seen["formal"], seen["plain"]
        assert [len(f), len(p), len(f-p), len(p-f), len(p & f)] == [
            int(row[k]) for k in ("formal_hits", "plain_hits", "formal_only", "plain_only", "both_hit")]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for test in (polling, amounts, retrieval):
        test()
        print("PASS", test.__name__)
