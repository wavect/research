"""Reproduce the published Wavect notebooks and verify the evidence files.

Run with Python 3.10+ in a trusted checkout. This executes the code cells.
Temporary directories keep outputs separate but are not a security sandbox.
"""

import argparse
import contextlib
import csv
import io
import json
import os
from itertools import permutations, product
from pathlib import Path
from tempfile import TemporaryDirectory

STUDIES = Path(__file__).resolve().parent / "studies"


def require(condition, label):
    if not condition:
        raise ValueError(label)


def execute(folder, report):
    notebook = folder / (folder.name + ".ipynb")
    doc = json.loads(notebook.read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    origin = Path.cwd()
    with TemporaryDirectory() as work:
        os.chdir(work)
        try:
            for i, cell in enumerate(doc["cells"]):
                if cell["cell_type"] != "code":
                    continue
                label = f"{notebook.name}, cell {i + 1}"
                source = "".join(cell["source"])
                with contextlib.redirect_stdout(io.StringIO()) as captured:
                    exec(compile(source, label, "exec"), namespace)
                expected = "".join("".join(o["text"]) for o in cell["outputs"])
                require(captured.getvalue() == expected, f"Printed output differs in {label}")
            if report is None:
                namespace["_csv_output"] = Path("results.csv").read_text(encoding="utf-8")
            else:
                result = json.loads(Path(report).read_text(encoding="utf-8"))
                expected = json.loads((folder / report).read_text(encoding="utf-8"))
                require(result == expected, f"Generated report differs from {report}")
        finally:
            os.chdir(origin)
    return namespace


def as_csv(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def retention(env):
    rows = env["rows"]
    require(len(rows) == 4383, "Missing schedules")
    for row in rows:
        sweep = row["sweep"]
        eligible = max(row["received"], row["anchor"] + 184 * env["DAY"])
        require(sweep.weekday() == 0 and 0 <= (sweep - eligible).days < 7,
                "Sweep is not the first eligible Monday")
    require(min(r["gap_days"] for r in rows) == -29, "Worst case differs")
    require(sum(r["gap_days"] < 0 for r in rows) == 1195, "Early sweep count differs")
    require(sum(r["beyond_review_days"] > 0 for r in rows) == 626, "Late count differs")
    return {"schedules.csv": as_csv(rows)}


def revocation(env):
    for period, width in product(range(1, 41), repeat=2):
        missed = [start for start in range(period)
                  if not any(t % period == 0 for t in range(start, start + width))]
        require(env["blind_phases"](period, width) == missed, "Polling alignment differs")
    for states in product("XD?", repeat=7):
        sample = env["trace"]("p", "X" + "".join(states))
        decision = env["one"](sample)["decision"]
        if "X" in states[2:]:
            expected = "VIOLATION"
        elif "?" in states:
            expected = "INCOMPLETE"
        elif "X" in states:
            expected = "EARLY EXPOSURE"
        else:
            expected = "NO HIT SAMPLED"
        require(decision == expected, f"Unexpected decision for {states}")
    return {"observations.csv": as_csv(env["fixture"])}


def reconciliation(env):
    source = env["before"]
    rows = []
    for values in permutations(source):
        row = {f"invoice_{i:03d}": value for i, value in enumerate(values, 1)}
        row["customer_totals"] = int(sum(values[:3]) == 100 and sum(values[3:]) == 110)
        row["aging_totals"] = int([sum(values[i::3]) for i in range(3)] == [30, 70, 110])
        row["invoice_match"] = int(values == source)
        rows.append(row)
    checks = (len(rows), sum(r["customer_totals"] for r in rows),
              sum(r["customer_totals"] * r["aging_totals"] for r in rows),
              sum(r["invoice_match"] for r in rows))
    require(checks == (720, 108, 3, 1), "Assignment counts differ")
    require(len(env["result"]["exceptions"]) == 5, "Wrong number of changed items")
    return {"assignments.csv": as_csv(rows), "before.csv": env["source_csv"],
            "after.csv": env["target_csv"]}


LEGACY = {
    "ai-log-retention": ("retention-review.json", retention),
    "rag-revocation": ("revocation-review.json", revocation),
    "erp-open-items": ("open-items-review.json", reconciliation),
}


def verify_table(folder, env):
    table = env["_csv_output"]
    require(table == as_csv(env["rows"]), "Result table does not match the computed rows")
    if (folder / "input.csv").exists() or "DATA" in env:
        source = (folder / "input.csv").read_text(encoding="utf-8")
        require(env.get("DATA") == source, f"Input differs in {folder.name}")
    return {"results.csv": table}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("studies", nargs="*", help="Study folder names. Default is all.")
    parser.add_argument("--write-csv", action="store_true",
                        help="replace study CSV outputs after execution")
    args = parser.parse_args()
    require(__debug__, "Run without -O so the notebook assertions are active")
    available = {p.parent.name for p in STUDIES.glob("*/*.ipynb")}
    catalog = json.loads((STUDIES.parent / "catalog.json").read_text(encoding="utf-8"))
    require(len(available) == len(catalog) and available == {r["study"] for r in catalog},
            "Catalog and notebooks disagree")
    missing = set(args.studies) - available
    if missing:
        parser.error(f"Unknown studies: {sorted(missing)}")
    for slug in args.studies or sorted(available):
        folder = STUDIES / slug
        report, check = LEGACY.get(slug, (None, None))
        env = execute(folder, report)
        files = check(env) if check else verify_table(folder, env)
        for name, text in files.items():
            file = folder / name
            if args.write_csv:
                file.write_text(text, encoding="utf-8", newline="\n")
            require(file.read_text(encoding="utf-8") == text, f"CSV differs from {file}")
        print(f"PASS {slug} | printed output, evidence and consistency checks")


if __name__ == "__main__":
    main()
