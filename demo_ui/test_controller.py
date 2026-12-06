"""Unit checks for the local console boundary."""
import json
import os

from fastapi.testclient import TestClient
from demo_ui import controller

client = TestClient(controller.app, base_url="http://127.0.0.1:8088")

def test_unknown_commands_and_paths():
    assert client.get("/api/verify/unknown").status_code == 404
    assert client.post("/api/scenario/unknown").status_code == 404
    assert client.get("/api/documents/%2E%2E%2Fgateway").status_code == 404
    assert client.get("/evidence/capture.pcapng").status_code == 404

def test_guards():
    assert client.post("/api/reset", headers={"Origin": "null"}).status_code == 403
    assert client.post("/api/reset", content="x").status_code == 413
    assert client.get("/api/state", headers={"Host": "other.invalid"}).status_code == 403

def test_backend_evidence():
    request_id = "demo-test"
    assert controller.backend_reached(request_id, json.dumps({"request_id": request_id}), "") is True
    outcome = {"event": "final_outcome", "request_id": request_id, "upstream_result": "not_forwarded"}
    assert controller.backend_reached(request_id, "", json.dumps(outcome)) is False
    assert controller.backend_reached(request_id, "", "") is None

def test_no_secret_in_state_or_evidence():
    reports = [client.get(path) for path in ("/api/state", "/api/evidence", "/api/scenarios")]
    assert all(report.is_success for report in reports)
    secret = os.environ.get("SENTINELGATE_JWT_SECRET")
    assert not secret or all(secret not in response.text for response in reports)

def test_integrity_rejects_outside_evidence(tmp_path):
    manifest = tmp_path / "manifest.csv"
    manifest.write_text("file,sha256\n../outside,invalid\n")
    assert controller.check_manifest(manifest, tmp_path)[0]["status"] == "invalid path"

def test_recording_only_serializes_masked_values(monkeypatch, tmp_path):
    path = tmp_path / "test-recording.json"
    monkeypatch.setattr(controller, "SESSION_PATH", path)
    monkeypatch.setattr(controller, "SESSION", {"timestamp": "test", "scenarios": {}})
    controller.record("valid", {"credential": "[masked]", "request_id": "example"})
    assert json.loads(path.read_text())["scenarios"]["valid"][0]["credential"] == "[masked]"

