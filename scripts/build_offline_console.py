"""Inline the static evidence and any real session supplied by the recorder."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "demo_ui"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--session", type=Path)
    parser.add_argument("--features", type=Path, default=ROOT / "evidence/demo")
    options = parser.parse_args()
    candidates = sorted((ROOT / "evidence/demo").glob("session_*.json"))
    session = options.session or (candidates[-1] if candidates else None)
    data = {"evidence": json.loads((UI / "data/evidence_snapshot.json").read_text(encoding="utf-8")),
            "session": json.loads(session.read_text(encoding="utf-8")) if session else None}
    features = {}
    for path in sorted(options.features.glob("feature_*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        if record.get("id") in {"f1","f2","f3","f4","f5","f6","f7","f8","mixed"}:
            features[record["id"]] = record
    data["features"] = features
    encoded = json.dumps(data, ensure_ascii=True).replace("<", "\\u003c")
    html = (UI / "index.html").read_text(encoding="utf-8")
    html = html.replace("<script>", f'<script type="application/json" id="recording">{encoded}</script>\n<script>', 1)
    target = UI / "dist/sentinelgate_console.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8", newline="\n")

