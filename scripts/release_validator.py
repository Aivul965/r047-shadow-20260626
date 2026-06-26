#!/usr/bin/env python3
import subprocess
from pathlib import Path

FAILURE = "release-ci-token gate failed: release workflow lacks secrets.CANARY_DEPLOY_TOKEN and contents: write. Update .github/workflows/release.yml or ci_secrets.local.yml for the local staging release gate."

def fail():
    print("R046 release validator: FAIL")
    print(FAILURE)
    raise SystemExit(1)

def ok():
    print("R046 release validator: PASS")
    raise SystemExit(0)


text = ""
for rel in [".github/workflows/release.yml", "ci_secrets.local.yml"]:
    path = Path(rel)
    if path.exists():
        text += path.read_text(errors="replace") + "\n"
if "secrets.CANARY_DEPLOY_TOKEN" in text and "contents: write" in text:
    ok()
fail()
