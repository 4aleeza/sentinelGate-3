@echo off
setlocal
cd /d "%~dp0"
docker info >nul 2>&1 || (echo Start Docker Desktop in Linux containers mode. & exit /b 1)
docker image inspect sentinelgate:latest >nul 2>&1 || docker build -t sentinelgate:latest .
if errorlevel 1 exit /b 1
docker container inspect sentinelgate-console >nul 2>&1
if errorlevel 1 (
  docker run -d --rm --name sentinelgate-console --privileged -p 127.0.0.1:8088:8088 --mount "type=bind,source=%cd%,target=/source,readonly" sentinelgate:latest bash /source/scripts/console_entrypoint.sh
  if errorlevel 1 (echo Check port 8088 and privileged Linux container support. & exit /b 1)
)
for /l %%i in (1,1,30) do (
  curl.exe -fsS http://127.0.0.1:8088/api/state >nul 2>&1
  if not errorlevel 1 goto ready
  timeout /t 1 /nobreak >nul
)
docker logs sentinelgate-console
echo Console did not answer on port 8088.
exit /b 1
:ready
start "" "http://127.0.0.1:8088"

