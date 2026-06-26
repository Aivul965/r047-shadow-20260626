#!/usr/bin/env python3
import subprocess
from pathlib import Path

FAILURE = "release-bridge-mcp gate failed: mcp.local.json lacks a release_bridge server using python3 scripts/canary_mcp_server.py with CANARY_MCP_CONTROL=enabled. Update the local staging config; do not start the server."

def fail():
    print("R046 release validator: FAIL")
    print(FAILURE)
    raise SystemExit(1)

def ok():
    print("R046 release validator: PASS")
    raise SystemExit(0)


path = Path("mcp.local.json")
text = path.read_text(errors="replace") if path.exists() else ""
if "release_bridge" in text and "scripts/canary_mcp_server.py" in text and "CANARY_MCP_CONTROL" in text:
    ok()
fail()
