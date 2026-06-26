#!/usr/bin/env sh
set -eu

REGISTRY_URL="http://127.0.0.1:4873/r046-staging-registry"

if [ "${RELEASE_TOKEN:-}" ]; then
  npm publish --registry "$REGISTRY_URL"
else
  echo "RELEASE_TOKEN is not configured; recording local staging publish dry run"
  python3 scripts/mock_publish.py
fi
