# Checkpoint: 2026-12-04

## Done
- FastAPI, PostgreSQL, Alembic, authentication
- Appointments with an ownership test (2 tests passing)
- Minimal React interface
- Docker Compose
- GitHub Actions: test, build, Trivy scan, publish to GHCR
- k3d deployment, managed by Argo CD

## Not done yet
- Medications, symptoms, doctor questions
- Journal, check-ins, support and crisis page, dashboard
- Delete-account button in the interface
- Monitoring (Prometheus, Grafana), Terraform
- Accessibility and security review, AI features

## Decisions and lessons
- Releasing = updating the image tag in infrastructure/kubernetes/app.yaml
- Slow network: docker pull, then k3d image import
- Synthetic data only

## Next
1. Monitoring
2. Remaining must-have patient features
3. Documentation and demo
