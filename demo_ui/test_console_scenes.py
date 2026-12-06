"""Validate the scene contract and compare replay frames to their source exports."""
import csv
import json
import re
from decimal import Decimal
from pathlib import Path

import pytest

UI = Path(__file__).resolve().parent
ROOT = UI.parent
SNAPSHOT = json.loads((UI / "data/evidence_snapshot.json").read_text(encoding="utf-8"))
SCENES = SNAPSHOT["scenes"]["value"]
REPLAY = "Replay of recorded capture"
TONES = {"info", "allowed", "limited", "rejected", "dropped"}

def frame_matches(frames, match):
    if match == "unreachable":
        return any("3" in row.get("icmpType", "").split(",") for row in frames)
    if match in {"syn", "synAck", "ack"}:
        flags = [row.get("flags", "") for row in frames]
        if match == "syn":
            return any("S" in flag and "A" not in flag for flag in flags)
        if match == "synAck":
            return any("S" in flag and "A" in flag for flag in flags)
        return any("A" in flag and not set("SFP").intersection(flag) for flag in flags)
    return any(row.get(match) for row in frames)

@pytest.mark.parametrize("name,scene", SCENES.items())
def test_scene_schema_and_bound_values(name, scene):
    assert scene["badge"] in {REPLAY, "Illustration"}
    assert scene["title"]
    assert 1 <= len(scene["steps"])
    assert sum(step["duration"] for step in scene["steps"]) <= 25_000
    assert all(set(link) <= set(scene["nodes"]) for link in scene["links"])
    assert all(SNAPSHOT[key]["value"] is not None for key in scene["sources"])
    for step in scene["steps"]:
        assert step["node"] in scene["nodes"]
        assert step["tone"] in TONES
        assert step["duration"] > 0
        assert not re.search(r"\b(?:[0-9]{2,}|10\.)\b", step["caption"])
        if "frame" in step:
            binding = step["frame"]
            assert binding["key"] in scene["sources"]
            assert frame_matches(SNAPSHOT[binding["key"]]["value"], binding["match"])
        if "bind" in step:
            source, *keys = step["bind"]
            value = SNAPSHOT[source]["value"]
            for key in keys:
                assert key in value
                value = value[key]
            assert value is not None

def actual_rows(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i,line in enumerate(lines) if line.startswith("frame.number,"))
    return list(csv.DictReader(lines[start:]))

@pytest.mark.parametrize("key", [key for key in SNAPSHOT if key.startswith("frames_")])
def test_capture_fields(key):
    item = SNAPSHOT[key]
    rows = actual_rows(ROOT / item["source"])
    actual = item["value"]
    assert len(actual) == len(rows)
    fields = {"frame": "frame.number", "ttl": "ip.ttl", "sourcePort": "tcp.srcport",
              "destinationPort": "tcp.dstport", "source": "ip.src", "destination":"ip.dst"}
    for frame, raw in zip(actual, rows):
        assert all(frame.get(field) == (raw[column] or None) for field, column in fields.items())
        header = re.search(r"X-Request-ID:\s*([A-Za-z0-9.-]+)", raw.get("http.request.line") or "", re.I)
        assert frame.get("requestId") == (header.group(1) if header else None)
        assert Decimal(frame["relativeMs"]) == (Decimal(raw["frame.time_epoch"]) - Decimal(rows[0]["frame.time_epoch"])) * 1000

def test_browser_source_has_no_external_resources_or_internal_labels():
    html = (UI / "index.html").read_text(encoding="utf-8")
    assert not re.search(r"\b(?:stage|phase|milestone)\b", html, re.I)
    assert not re.search(r"(?:src\s*=|href\s*=|@import|fetch\s*\()\s*['\"]?https?://(?!127\.0\.0\.1)", html, re.I)

def test_rejection_and_direct_capture_endpoints():
    assert all(SNAPSHOT[f"frames_{case}_4"]["value"] == [] for case in ("03","04","05","09"))
    assert all(SNAPSHOT[f"frames_09_{point}"]["value"] == [] for point in (2,3,4))
    assert any("3" in frame.get("icmpType","").split(",") for frame in SNAPSHOT["frames_09_1"]["value"])
