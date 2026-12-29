"""Reconstruct the wheel panel from current PyPI metadata.

Requires the packaging library. Run with Python 3.10+ and redirect stdout to a
new file. The result can change after file removals or changes in yank status.
The sibling input.csv holds the original extracted tags for offline analysis.
"""
import csv
import json
import sys
from urllib.request import urlopen

from packaging.version import Version

PACKAGES = (
    "numpy scipy pandas scikit-learn pyarrow matplotlib pillow lxml orjson "
    "pydantic-core grpcio greenlet"
).split()


def extract(releases, cutoff):
    def eligible(item):
        return not item["yanked"] and item["upload_time_iso_8601"][:10] <= cutoff

    stable = [v for v in releases if not Version(v).is_prerelease
              and not Version(v).is_devrelease and any(map(eligible, releases[v]))]
    version = max(stable, key=Version)
    tags = sorted(item["filename"][:-4].rsplit("-", 3)[-3:]
                  for item in releases[version]
                  if eligible(item) and item["filename"].endswith(".whl"))
    for interpreter, abi, platforms in tags:
        if interpreter in ("cp312", "cp313", "cp314") and abi == interpreter:
            yield version, interpreter, platforms


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["cutoff", "package", "version", "tag", "platforms"])
    for name in PACKAGES:
        with urlopen(f"https://pypi.org/pypi/{name}/json", timeout=30) as response:
            releases = json.load(response)["releases"]
        for day in ("2025-06-30", "2026-03-31"):
            for record in extract(releases, day):
                writer.writerow([day, name, *record])


if __name__ == "__main__":
    main()
