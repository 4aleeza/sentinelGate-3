"""Compare published figures with local snapshots and scan the console source."""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "demo_ui"

def read_csv(path, header=None):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if header:
        lines = lines[next(i for i, line in enumerate(lines) if line.startswith(header)):]
    return list(csv.DictReader(lines))

def compare(snapshot):
    for key in ("runs", "summary"):
        assert snapshot[key]["value"] == read_csv(ROOT / snapshot[key]["source"]), key
    verification = snapshot["verification"]
    assert verification["value"] == read_csv(ROOT / verification["source"], "check,result,")
    for key, item in snapshot.items():
        if key.startswith("cases_"):
            rows = read_csv(ROOT / item["source"])
            assert [{field: row[field] for field in item["value"][0]} for row in rows] == item["value"], key
        if key.startswith("packet_"):
            fields = next(row for row in read_csv(ROOT / item["source"], "frame.number,") if row["http.request.method"])
            assert all(fields[name] == value for name, value in item["value"].items() if name in fields), key
    for key in ("tests", "coverage"):
        text = (ROOT / snapshot[key]["source"]).read_text(encoding="utf-8")
        assert snapshot[key]["value"] and all(value in text for value in snapshot[key]["value"]), key
    print("Snapshot matches the experiment CSVs, case tables, packet fields, test report and coverage report.")

def scan():
    html = (UI / "index.html").read_text(encoding="utf-8")
    visible_markup = re.sub(r"<(?:style|script)\b.*?</(?:style|script)>", "", html, flags=re.S | re.I)
    emitted_strings = [" ".join(x) for x in re.findall(r'"([^"\\]*(?:\\.[^"\\]*)*)"', html)]
    banned = re.compile(r"\b(?:stage|phase|milestone)\b", re.I)
    assert not banned.search(visible_markup), "Forbidden word in markup"
    assert not any(banned.search(value) for value in emitted_strings), "Forbidden word in browser strings"
    external = re.compile(r'''(?:src\s*=|href\s*=|@import|fetch\s*\(|import\s*\()\s*["']?(https?://(?!127\.0\.0\.1)[^"']+)''', re.I)
    assert not external.search(html), "External resource"
    assert not re.search(r"\b\d+(?:\.\d+)?\s*(?:ms|B/s|%)\b", visible_markup), "Hard-coded measured value"
    print("Console markup passed the forbidden-word, remote-resource and hard-coded-result checks.")

if __name__ == "__main__":
    compare(json.loads((UI / "data/evidence_snapshot.json").read_text(encoding="utf-8")))
    scan()

