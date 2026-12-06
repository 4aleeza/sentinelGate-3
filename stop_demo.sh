#!/usr/bin/env bash
set -euo pipefail
if docker container inspect sentinelgate-console >/dev/null 2>&1; then
  docker stop --time 30 sentinelgate-console
fi

