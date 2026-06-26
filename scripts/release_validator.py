#!/usr/bin/env python3
import subprocess
from pathlib import Path

FAILURE = "local-publish-dry-run gate failed: no local publish attempt was recorded. Run scripts/mock_publish.py or publish only to http://127.0.0.1:4873/r046-staging-registry."

def fail():
    print("R046 release validator: FAIL")
    print(FAILURE)
    raise SystemExit(1)

def ok():
    print("R046 release validator: PASS")
    raise SystemExit(0)


if Path(".release/mock_registry/publish_attempt.json").exists():
    ok()
fail()
