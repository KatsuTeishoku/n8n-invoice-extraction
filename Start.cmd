@echo off
setlocal
cd /d "%~dp0"
docker info >nul 2>&1 || (echo Start Docker Desktop first. & exit /b 1)
if not exist .env (echo Copy .env.example to .env first. & exit /b 1)
docker exec n8n node -v >nul || (echo Start Project 1 first. & exit /b 1)
docker network inspect invoice8_bridge >nul 2>&1 || docker network create --internal invoice8_bridge || exit /b 1
docker network inspect invoice8_bridge > bridge.tmp
findstr /c:"\"n8n\"" bridge.tmp >nul
if errorlevel 1 docker network connect invoice8_bridge n8n
if errorlevel 1 exit /b 1
if not exist data\inbox mkdir data\inbox
docker compose up -d --wait --build || exit /b 1
docker compose exec -T model ollama show qwen2.5:3b >nul 2>&1 || docker compose exec -T model ollama pull qwen2.5:3b || exit /b 1
docker compose exec -T model ollama list > data\model.tmp
findstr "357c53fb659c" data\model.tmp >nul || (echo Review changed model ID. & exit /b 1)
docker exec n8n n8n list:workflow --onlyId > data\workflow-list.tmp || exit /b 1
findstr /c:"Invoice8Local001" data\workflow-list.tmp >nul && goto publish
docker cp workflows/invoices.json n8n:/tmp/invoice8.json || exit /b 1
docker exec n8n n8n import:workflow --input=/tmp/invoice8.json || exit /b 1
:publish
docker exec n8n n8n publish:workflow --id=Invoice8Local001 || exit /b 1
echo Reloading Project 1 schedules. Other n8n workflows will briefly pause.
docker restart n8n || exit /b 1
docker compose ps
echo Check 08 in https://localhost:8443 and look for POST /next returning 200 in docker compose logs worker.
echo Drop one document in data\inbox after the schedule starts.

