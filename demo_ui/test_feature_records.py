import json
from demo_ui.feature_records import records_by_id, correlate, bucket_prediction
from demo_ui.controller import app
from fastapi.testclient import TestClient

def test_correlate_no_backend():
    request = {"request_id":"test-0001","request_headers":{"authorization":"[masked]"}}
    gateway = records_by_id('{"request_id":"other-id","decision":"allow"}\n'
                            'unstructured\n{"request_id":"test-0001","decision":"reject"}\n'
                            '{"request_id":"test-0001","event":"final_outcome","status":401}')
    backend = records_by_id('{"request_id":"other-id","status":200}')
    exchange = correlate(request,gateway,backend)
    assert exchange["backend"] is None and exchange["backend_reached"] is False
    assert exchange["decision"]["decision"] == "reject"
    assert exchange["final_outcome"]["status"] == 401
    assert exchange["client"]["request_headers"]["authorization"] == "[masked]"

def test_correlate_backend():
    lines = records_by_id('{"request_id":"test-1234","status":200,"peer":"10.10.4.1"}')
    result = correlate({"request_id":"test-1234"},{},lines)
    assert result["backend_reached"] and result["backend"]["peer"]=="10.10.4.1"
    assert result["decision"] is None

def test_bucket_can_match_or_differ():
    rows = [{"started_monotonic":i*.01,"status":status} for i,status in enumerate((200,200,429))]
    assert bucket_prediction(rows,2,1)=={"predicted":3,"observed":3,"matches":True}
    assert bucket_prediction(rows,3,1)["matches"] is False

def test_feature_allowlist():
    browser = TestClient(app,base_url="http://127.0.0.1:8088")
    assert browser.post("/api/features/unknown").status_code==404
    assert browser.post("/api/features/f1",content="x").status_code==413
    catalog=browser.get("/api/features").json()
    assert set(catalog)=={*(f"f{i}" for i in range(1,9)),"mixed"}
    assert "authorization" not in json.dumps(catalog).lower().replace("authentication and authorization","")
