"""Write a new public timestamp panel to stdout, or use two saved API responses.
Example: python collect.py github.json cloudflare.json > input-new.csv
Remote feeds roll forward. Use the archived input.csv for the published panel.
"""
import csv
import json
from pathlib import Path
import sys
from urllib.request import urlopen, Request

PAGES = {"github": "www.githubstatus.com", "cloudflare": "www.cloudflarestatus.com"}


def extract(page, data):
    for record in data["incidents"]:
        updates = sorted(record["incident_updates"], key=lambda u: u["created_at"])
        opened = [u for u in updates if u["status"] in ("investigating", "identified", "monitoring")]
        closed = [u for u in updates if u["status"] == "resolved"]
        if len(closed) > 1 or (closed and opened and opened[-1]["created_at"] > closed[0]["created_at"]):
            raise ValueError("Reopened incident needs separate windows")
        yield (page, record["id"], record["status"], record["impact"],
               record["started_at"], record["created_at"], record["resolved_at"],
               opened[0]["created_at"] if opened else "",
               closed[0]["created_at"] if closed else "", len(updates))


if __name__ == "__main__":
    if len(sys.argv) not in (1, 3):
        raise SystemExit("Pass no arguments or two local JSON paths")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("page id state impact started created resolved first_open_update resolution_update updates".split())
    for i, (page, host) in enumerate(PAGES.items()):
        if len(sys.argv) == 3:
            data = json.loads(Path(sys.argv[i+1]).read_text(encoding="utf-8"))
        else:
            url = f"https://{host}/api/v2/incidents.json"
            request = Request(url, headers={"User-Agent": "WavectResearch/1.0 (+https://github.com/wavect/research)"})
            with urlopen(request, timeout=30) as response:
                data = json.load(response)
        writer.writerows(extract(page, data))
