# DevOps — study guide

DevOps is about getting code from your laptop to a running server reliably and
repeatably. This folder takes one small app (a Flask "notes" API) and shows the
whole journey with **real, reviewable artifacts** for each topic in the course.

Docker, Kubernetes, AWS and Terraform need a daemon / cloud account that a study
repo can't run, so those are provided as correct config you apply on your own
machine. The app itself, the tests, and the Bash/Python scripts **do run here**.

```
devops/
├── app/            # the Flask app we deploy (+ requirements.txt)
├── tests/          # pytest tests (run in CI)        ← runs here ✓
├── Dockerfile      # containerize the app
├── .dockerignore
├── docker-compose.yml   # app + MongoDB together
├── ci-cd/ci.yml    # GitHub Actions pipeline (example — copy to .github/workflows/)
├── k8s/            # Kubernetes Deployment + Service
├── terraform/      # provision an AWS EC2 host as code
└── scripts/        # Bash health check + Python log report   ← run here ✓
```

## Run what runs here

```bash
python -m pytest devops/tests -q         # 3 app tests
python devops/scripts/log_report.py      # parse a sample access log
bash devops/scripts/health_check.sh      # poll /health (start the app first)

# the app locally:
pip install -r devops/app/requirements.txt
python devops/app/app.py                 # http://localhost:5000/health
```

## The 9 topics, mapped to files

1. **Linux basics** — the Dockerfile is a Linux environment; the scripts are
   Linux shell. Package installs, file permissions (`chmod +x`), `curl`.
2. **Python and Bash** — `scripts/log_report.py` (parse logs, Counter, exit
   codes) and `scripts/health_check.sh` (args, loops, `set -euo pipefail`).
3. **Flask and MongoDB** — `app/app.py` is the Flask service;
   `docker-compose.yml` runs it next to a MongoDB container.
4. **Version control (Git)** — this repo *is* the example: branches, commits,
   a `.gitignore`. In practice: `git switch -c feature`, commit small, open a PR.
5. **Docker** — `Dockerfile` builds a small image (deps cached in their own
   layer, `gunicorn` as the server, `EXPOSE 5000`). Build + run:
   `docker build -t notes-api devops/ && docker run -p 5000:5000 notes-api`.
6. **AWS** — `terraform/main.tf` creates a `t2.micro` (free-tier) EC2 instance
   and a security group. You could also deploy the image to ECS/EKS.
7. **Kubernetes** — `k8s/deployment.yaml` runs 2 replicas with **readiness/
   liveness probes** hitting `/health`; `service.yaml` gives them one address.
   `kubectl apply -f devops/k8s/`.
8. **Terraform** — infrastructure as code: `terraform init / plan / apply /
   destroy`. The server is described in a file, so it's reproducible and you can
   tear it down to stop paying.
9. **CI/CD pipeline** — `ci-cd/ci.yml` lints, tests, then builds the image on
   every push/PR, and only builds if tests pass (`needs: test`). Copy it to
   `.github/workflows/ci.yml` in a repo to activate it.

## How the pieces fit together (the deploy story)

```
 code push ─▶ GitHub Actions (lint + test + docker build)
                      │  tests pass
                      ▼
            push image to a registry
                      │
                      ▼
   Terraform-provisioned servers / Kubernetes pods pull the image
                      │
                      ▼
          health check confirms it's live  ◀─ scripts/health_check.sh
```

## Why `ci-cd/ci.yml` isn't in `.github/workflows/`

A workflow placed in `.github/workflows/` runs automatically on every push. This
is a study repo with many projects, so the pipeline lives in `ci-cd/` as an
example you copy when you want it — it won't fire unexpectedly on the whole repo.

Nothing here deploys to real infrastructure; no cloud credentials are included.
