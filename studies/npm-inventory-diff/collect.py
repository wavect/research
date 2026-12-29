"""Fetch the two pinned public lockfiles and write the input CSV to stdout.

Run with Python 3.10+ and redirect stdout to a new file to compare with input.csv.
No npm installation or package downloads are needed.
"""
from collections import Counter
import csv
import json
import sys
from urllib.request import urlopen


def extract(lock):
    counts = Counter()
    for path, meta in lock["packages"].items():
        if "node_modules/" not in path or meta.get("link"):
            continue
        name = meta.get("name", path.rsplit("node_modules/", 1)[-1])
        counts[name, meta["version"]] += 1
    return counts


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["release", "package", "version", "occurrences"])
    for tag, commit in [
        ("v11.0.0", "a481f5728046929817e2282cd9e12ee66ce41307"),
        ("v11.1.0", "cab74ff7c25149d172cf5d612eb0a651eda531e3"),
    ]:
        url = f"https://raw.githubusercontent.com/npm/cli/{commit}/package-lock.json"
        with urlopen(url, timeout=30) as response:
            counts = extract(json.load(response))
        for (name, version), occurrences in sorted(counts.items()):
            writer.writerow([tag, name, version, occurrences])


if __name__ == "__main__":
    main()
