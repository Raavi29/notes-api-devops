#!/usr/bin/env bash
# Poll the app's /health endpoint until it's up (or give up). Used by deploy
# scripts and smoke tests. Demonstrates bash: args, loops, exit codes.
set -euo pipefail

URL="${1:-http://localhost:5000/health}"
RETRIES="${2:-10}"

echo "Checking $URL (up to $RETRIES tries)…"
for i in $(seq 1 "$RETRIES"); do
  if curl -fs "$URL" >/dev/null 2>&1; then
    echo "Healthy after $i try/tries."
    exit 0
  fi
  echo "  attempt $i: not ready, waiting…"
  sleep 2
done

echo "Service did not become healthy." >&2
exit 1
