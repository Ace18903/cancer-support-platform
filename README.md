# AI-Assisted Cancer Support Platform

![CI](https://github.com/Ace18903/cancer-support-platform/actions/workflows/ci.yml/badge.svg)

A calm, private companion for adults living with cancer, helping them organize their care and keep a private journal. It is paired with a complete DevOps pipeline: tests, containers, security scanning, a container registry, Kubernetes and GitOps.

> **Not medical advice.** This is a portfolio and learning project. It uses synthetic data only and must not be used with real patient information.

## Architecture

```mermaid
flowchart LR
  Dev[Developer] -->|git push| GH[GitHub]
  GH --> CI[GitHub Actions]
  CI -->|tests, build, Trivy scan| GHCR[(GHCR images)]
  GH -->|watched by| Argo[Argo CD]
  Argo -->|syncs manifests| K8s[Kubernetes: k3d]
  GHCR -->|image pull| K8s
  User[Browser] --> Ingress --> FE[Frontend: Nginx + React]
  FE -->|/api| BE[Backend: FastAPI]
  BE --> DB[(PostgreSQL)]
```

## Status

| Area | State |
|---|---|
| Accounts, login, delete account | Done |
| Appointments (with tested per-user data isolation) | Done |
| Private journal and support page | Done |
| Docker, Docker Compose | Done |
| CI: tests, build, Trivy scan, publish to GHCR | Done |
| Kubernetes (k3d) and Argo CD GitOps | Done |
| Medications, symptoms, check-ins, doctor questions | Planned |
| Prometheus and Grafana monitoring | Planned |
| Terraform | Planned |
| AI explanations (local model, optional) | Planned |

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite, Nginx |
| Backend | Python, FastAPI, SQLAlchemy, Alembic, Pytest |
| Database | PostgreSQL |
| Containers | Docker, Docker Compose |
| CI | GitHub Actions, Trivy, GitHub Container Registry |
| Orchestration | Kubernetes (k3d), Argo CD |

## Design principles

- Privacy first: users can only access their own data, and this is covered by automated tests.
- No pressure: optional features, calm wording, no scores or streaks.
- Works without AI: AI features will be optional.
- Safety: emergency contacts are always visible, and no diagnosis or treatment advice is given.

## Run locally

Requires Docker.

```bash
git clone git@github.com:Ace18903/cancer-support-platform.git
cd cancer-support-platform
printf 'POSTGRES_PASSWORD=%s\nSECRET_KEY=%s\n' "$(openssl rand -hex 16)" "$(openssl rand -hex 32)" > .env
docker compose up -d --build
```

Open http://localhost:8080 and create an account with made-up data.

## Development

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
```

## Deploy to Kubernetes (k3d)

```bash
k3d cluster create support -p "127.0.0.1:8080:80@loadbalancer"
kubectl create secret generic app-secrets --from-env-file=.env
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl apply -f gitops/application.yaml
```

Argo CD then syncs `infrastructure/kubernetes/` from this repository. To release a new version, update the image tags in `infrastructure/kubernetes/app.yaml` to a commit ID whose CI run succeeded.

## Repository layout

| Path | Purpose |
|---|---|
| `backend/` | FastAPI app, migrations, tests |
| `frontend/` | React app, Nginx config |
| `infrastructure/kubernetes/` | Kubernetes manifests |
| `gitops/` | Argo CD application definition |
| `.github/workflows/` | CI pipeline |
| `docs/` | Requirements, architecture, database design |
| `scripts/` | Smoke test |

## Limitations

Single-replica database without backups, secrets created manually, image tags updated by hand, and no TLS. See `docs/` for the roadmap.
