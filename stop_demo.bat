@echo off
docker container inspect sentinelgate-console >nul 2>&1
if errorlevel 1 exit /b 0
docker stop --time 30 sentinelgate-console

