# Notes API, from laptop to server

One small Flask API and everything needed to ship it: a Docker image, a Compose file, a CI pipeline, Kubernetes manifests and Terraform for an AWS server.

## What is in here

| Path | What it does |
|---|---|
| `app/` | The Flask notes API, with a `/health` endpoint for probes |
| `tests/` | 3 tests for the API |
| `Dockerfile`, `docker-compose.yml` | Build the image, or run the app next to MongoDB |
| `ci-cd/ci.yml` | GitHub Actions: lint, test, then build the image only if the tests pass |
| `k8s/` | A Deployment with 2 replicas and health probes, plus a Service |
| `terraform/` | One small EC2 server and its security group |
| `scripts/` | A Bash health check and a Python access log report |

## Run it

```
pip install -r app/requirements.txt pytest
python app/app.py              # http://localhost:5000/health
pytest tests                   # 3 tests
python scripts/log_report.py   # report on a sample access log
```

With Docker:

```
docker build -t notes-api . && docker run -p 5000:5000 notes-api
```

## What has and has not been run

The API, its tests and the scripts have been run. The Docker, Kubernetes and Terraform files are written to be used but have not been deployed to a real cluster or AWS account. The API keeps notes in memory, so they disappear on restart. The [study notes](docs/GUIDE.md) go through each piece.

## About this repo

This is a worked project based on a Tutedude course, and I am still studying it. It is coursework, not original research, and nothing here was submitted to the course.
