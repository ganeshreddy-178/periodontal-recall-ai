# 🐳 Docker — Container Deployment

**Technology:** Docker, Docker Compose

## What This Folder Contains
Docker configuration for running the entire stack in containers.

## Services
| Service | Image | Port |
|---------|-------|------|
| `db` | mysql:8.0 | 3306 |
| `backend` | (built from backend/Dockerfile) | 5000 |
| `redis` | redis:7-alpine | 6379 |

## How to Run
```bash
cd docker
docker-compose up --build
```

API available at: http://localhost:5000
