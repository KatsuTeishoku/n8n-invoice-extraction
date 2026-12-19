@echo off
setlocal
cd /d "%~dp0"
docker info >nul 2>&1 || (echo Start Docker Desktop first. & exit /b 1)
docker exec n8n n8n unpublish:workflow --id=Invoice8Local001 || echo Check publication in Project 1 before restarting n8n.
if not errorlevel 1 docker restart n8n
docker compose stop || exit /b 1
docker compose ps -a
echo Project 8 containers stopped. Volumes and documents retained.

