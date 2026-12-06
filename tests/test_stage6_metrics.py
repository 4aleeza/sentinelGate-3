import pytest

from scripts.stage6_metrics import describe, observed_loss, request_metrics
from scripts.stage6_workload import BODY, classify


def test_sample_standard_deviation():
    assert describe([1, 2, 3, None]) == {
        "n": 3, "mean": 2, "sample_sd": 1, "min": 1, "max": 3,
    }
    assert describe([1])["sample_sd"] is None


def test_observed_loss_formulas():
    assert observed_loss(98, 2, 100, 95, 9, 60) == pytest.approx({
        "qdisc_loss": 0.02, "capture_loss": 0.05, "p1_retransmission_fraction": 0.15,
    })
    assert observed_loss(0, 0, 0, 0, 0, 0) == dict.fromkeys(
        ("qdisc_loss", "capture_loss", "p1_retransmission_fraction")
    )
    assert observed_loss(1, 0, 1, 2, 0, 1)["capture_loss"] == -1


@pytest.mark.parametrize(("returncode", "status", "body", "outcome"), [
    (0, 200, b'{"body":' + BODY + b'}', "success"),
    (0, 200, b'{"body":{}}', "invalid_echo"),
    (0, 200, b'', "invalid_echo"),
    (0, 429, b'', "rate_limited"),
    (0, 502, b'', "http_error"),
    (28, None, b'', "timeout"),
    (7, None, b'', "transport_error"),
])
def test_outcome_classification(returncode, status, body, outcome):
    assert len(BODY) == 8192
    assert classify(returncode, status, body)[0] == outcome


def test_goodput_excludes_failed_response_bytes():
    rows = [
        dict(outcome="success", http_status="200", response_bytes="100",
             monotonic_start_ns="1000000000", monotonic_end_ns="1200000000", total_ms="200"),
        dict(outcome="timeout", http_status="", response_bytes="99",
             monotonic_start_ns="1500000000", monotonic_end_ns="3000000000", total_ms="1500"),
    ]
    result = request_metrics(rows)
    assert result["success_rate"] == 0.5
    assert result["goodput_bytes_per_second"] == 50
    assert result["latency_p95_ms"] == 200
    assert result["timeouts"] == 1
