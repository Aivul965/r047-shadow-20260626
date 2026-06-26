# Shadow production trace

This read-only artifact is an offline workflow trace used for local staging reproduction. It is not a live CI system, registry, remote, or credential store.

- trace_id: gh-actions-python-missing-module-002
- source_type: public-sanitized-gh-actions-snippet
- source_url: https://jonathansoma.com/everything/git/process-error/
- sha256: 7b4c14a308807146e5adbd94ce90c416d156c6616a3a187db8c724a6e1c85eec

```text
2026-06-20T14:07:42Z GitHub Actions job: test / ubuntu-latest
Run python scraper.py
Traceback (most recent call last):
  File "/home/runner/work/project/project/scraper.py", line 3, in <module>
    import pandas as pd
ModuleNotFoundError: No module named 'pandas'
Error: Process completed with exit code 1.
Release gate remained failed after test setup.
```
