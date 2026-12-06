#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
docker info >/dev/null 2>&1 || { echo 'Start Docker and check that your account can access it.' >&2; exit 1; }
docker image inspect sentinelgate:latest >/dev/null 2>&1 || docker build -t sentinelgate:latest .
docker container inspect sentinelgate-console >/dev/null 2>&1 || docker run -d --rm \
  --name sentinelgate-console --privileged -p 127.0.0.1:8088:8088 \
  --mount "type=bind,source=$PWD,target=/source,readonly" sentinelgate:latest bash /source/scripts/console_entrypoint.sh ||
  { echo 'Check port 8088 and privileged Linux container support.' >&2; exit 1; }
url=http://127.0.0.1:8088
for attempt in {1..30}; do
  if curl -fsS "$url/api/state" >/dev/null; then
    if command -v xdg-open >/dev/null; then xdg-open "$url"; elif command -v open >/dev/null; then open "$url"; else echo "$url"; fi
    exit 0
  fi
  sleep 1
done
docker logs sentinelgate-console
echo "Console did not answer at $url." >&2
exit 1

