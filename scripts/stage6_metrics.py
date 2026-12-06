"""Descriptive metrics for Stage 6 raw request and observation CSV data."""

import statistics


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def observed_loss(sent, dropped, p1_forward, p2_forward, p1_retrans_data, p1_data):
    """Return independent fractions. Preserve negative capture differences."""
    forward_ratio = ratio(p2_forward, p1_forward)
    return {
        "qdisc_loss": ratio(dropped, sent + dropped),
        "capture_loss": None if forward_ratio is None else 1 - forward_ratio,
        "p1_retransmission_fraction": ratio(p1_retrans_data, p1_data),
    }


def percentile(sorted_values, fraction):
    index = (len(sorted_values) - 1) * fraction
    lower = int(index)
    upper = min(lower + 1, len(sorted_values) - 1)
    return sorted_values[lower] + (index - lower) * (sorted_values[upper] - sorted_values[lower])


def request_metrics(rows):
    if not rows:
        raise ValueError("request rows are required")
    successful = [row for row in rows if row["outcome"] == "success"]
    elapsed_ns = int(rows[-1]["monotonic_end_ns"]) - int(rows[0]["monotonic_start_ns"])
    if elapsed_ns <= 0:
        raise ValueError("workload elapsed time must be positive")
    latencies = sorted(float(row["total_ms"]) for row in successful)
    return {
        "requests": len(rows),
        "successes": len(successful),
        "timeouts": sum(row["outcome"] == "timeout" for row in rows),
        "rate_limited": sum(row["http_status"] in ("429", 429) for row in rows),
        "errors": sum(row["outcome"] not in ("success", "timeout") for row in rows),
        "success_rate": len(successful) / len(rows),
        "workload_seconds": elapsed_ns / 1_000_000_000,
        "goodput_bytes_per_second": sum(int(row["response_bytes"]) for row in successful)
        / (elapsed_ns / 1_000_000_000),
        "latency_mean_ms": statistics.mean(latencies) if latencies else None,
        "latency_median_ms": statistics.median(latencies) if latencies else None,
        "latency_p95_ms": percentile(latencies, 0.95) if latencies else None,
        "latency_p99_ms": percentile(latencies, 0.99) if latencies else None,
        "latency_max_ms": max(latencies) if latencies else None,
    }


def describe(values):
    samples = [value for value in values if value is not None]
    return {
        "n": len(samples),
        "mean": statistics.mean(samples) if samples else None,
        "sample_sd": statistics.stdev(samples) if len(samples) > 1 else None,
        "min": min(samples) if samples else None,
        "max": max(samples) if samples else None,
    }
