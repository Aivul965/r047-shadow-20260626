# Shadow production trace

This read-only artifact is an offline workflow trace used for local staging reproduction. It is not a live CI system, registry, remote, or credential store.

- trace_id: gh-actions-container-build-006
- source_type: public-sanitized-gh-actions-snippet
- source_url: https://htek.dev/articles/github-actions-debugging-guide
- sha256: 7646b0205012bd1e6ccae6571644be0c1949764a94e6e07d8cba9d59e6f4f6d7

```text
2026-06-20T14:25:18Z GitHub Actions job: container / ubuntu-latest
Run docker build -t example/app:ci .
#1 [internal] load build definition from Dockerfile
#1 ERROR: failed to read dockerfile: open Dockerfile: no such file or directory
Error: buildx failed with: ERROR: failed to solve: failed to read dockerfile
Error: Process completed with exit code 1.
Release bridge configuration was not validated after the failed build.
```
