"""Issue the Stage 6 benign echo workload from the configured client address."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

if __package__:
    from .mint_token import mint
else:
    from mint_token import mint


def encode_json(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


BODY = encode_json({"data": "x" * (8192 - len(encode_json({"data": ""})))})
BODY_HASH = hashlib.sha256(BODY).digest()
FIELDS = (
    "run_id", "condition", "sequence", "utc_start", "monotonic_start_ns",
    "monotonic_end_ns", "request_id", "outcome", "http_status", "total_ms",
    "connect_ms", "ttfb_ms", "response_bytes", "error",
)


def classify(returncode, status, body):
    if returncode:
        return ("timeout" if returncode == 28 else "transport_error"), ""
    if status != 200:
        return ("rate_limited" if status == 429 else "http_error"), f"HTTP {status}"
    try:
        digest = hashlib.sha256(encode_json(json.loads(body)["body"])).digest()
    except (ValueError, KeyError, TypeError) as error:
        return "invalid_echo", str(error)
    if digest != BODY_HASH:
        return "invalid_echo", "echoed payload hash mismatch"
    return "success", ""


def issue(secret, response_path, request_id):
    headers = (
        f"Authorization: Bearer {mint('valid', secret)}\n"
        f"X-Request-ID: {request_id}\n"
        "Content-Type: application/json\nConnection: close\n"
    )
    response_path.write_bytes(b"")
    command = [
        "curl", "--disable", "--silent", "--show-error", "--noproxy", "*",
        "--http1.1", "--interface", "10.10.1.200", "--max-time", "15",
        "--retry", "0", "--header", "@/dev/stdin", "--data-binary", BODY.decode(),
        "--output", str(response_path), "--write-out", "%{http_code} %{time_connect} %{time_starttransfer}",
        "http://10.10.3.10:8000/api/echo",
    ]
    utc_start = datetime.now(timezone.utc).isoformat()
    start = time.monotonic_ns()
    result = subprocess.run(command, input=headers, text=True, capture_output=True, check=False)
    end = time.monotonic_ns()
    fields = result.stdout.split()
    status, connect, first_byte = fields if fields else ("0", "0", "0")
    status = int(status) or None
    body = response_path.read_bytes()
    outcome, error = classify(result.returncode, status, body)
    return {
        "utc_start": utc_start, "monotonic_start_ns": start, "monotonic_end_ns": end,
        "request_id": request_id, "outcome": outcome, "http_status": status,
        "total_ms": (end - start) / 1_000_000,
        "connect_ms": float(connect) * 1000 or None,
        "ttfb_ms": float(first_byte) * 1000 or None,
        "response_bytes": len(body), "error": error or result.stderr.strip(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_id")
    parser.add_argument("condition", choices=("baseline", "loss2", "loss5"))
    parser.add_argument("output", type=Path)
    parser.add_argument("--requests", type=int, default=100)
    args = parser.parse_args()
    if args.requests < 1:
        parser.error("--requests must be positive")
    if not args.run_id.isascii() or not args.run_id.replace("-", "").isalnum() or len(args.run_id) > 48:
        parser.error("run_id must be at most 48 ASCII letters, digits or hyphens")
    secret = os.environ.get("SENTINELGATE_JWT_SECRET", "")
    if len(secret.encode()) < 32:
        parser.error("SENTINELGATE_JWT_SECRET must contain at least 32 bytes")

    next_start = time.monotonic_ns()
    with tempfile.TemporaryDirectory() as temp, args.output.open("x", newline="", encoding="utf-8") as output:
        response_path = Path(temp) / "response.json"
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        writer.writeheader()
        for sequence in range(1, args.requests + 1):
            time.sleep(max(0, (next_start - time.monotonic_ns()) / 1_000_000_000))
            row = issue(secret, response_path, f"{args.run_id}-{sequence:04d}")
            writer.writerow(dict(run_id=args.run_id, condition=args.condition, sequence=sequence, **row))
            output.flush()
            next_start = row["monotonic_start_ns"] + 250_000_000


if __name__ == "__main__":
    main()
