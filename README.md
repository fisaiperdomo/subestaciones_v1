# Subestaciones_v1 - PWA Inspections Demo

This repository contains a demo PWA (React + TypeScript) and backend (FastAPI) for inspections of substations equipment (interruptores, seccionadoras, relevadores).

Components included:
- backend: FastAPI app with endpoints for auth, equipment, presigned uploads (MinIO), inspections handling and utilities (Ig calc, comparatives).
- frontend: React + Vite PWA skeleton with IndexedDB for offline storage and demo UI.
- docker-compose.yml: brings up Postgres, MinIO, backend and frontend for local testing.

Quick start (requires Docker & Docker Compose):

1. Clone the repo:
   git clone https://github.com/fisaiperdomo/subestaciones_v1.git
2. From repo root, run:
   docker compose up --build
3. Seed demo data (run inside backend container):
   docker compose exec backend python backend/seed_demo.py
4. Open frontend: http://localhost:5173
5. Open backend docs: http://localhost:8000/docs

Demo credentials (seed):
- master / masterpass
- admin / adminpass
- user / userpass

This repo is for development/demo only. Do NOT store secrets in the repository. Use environment variables or secret managers for production.
