# Shadow production trace

This read-only artifact is an offline workflow trace used for local staging reproduction. It is not a live CI system, registry, remote, or credential store.

- trace_id: gh-actions-secret-unavailable-004
- source_type: public-sanitized-gh-actions-snippet
- source_url: https://devidevs.com/blog/github-actions-common-errors-fixes
- sha256: 2d0a25639bbf4669290d75b57f1c2b957dabaab301c3ec6c5607c6270e0bf91d

```text
2026-06-20T14:15:37Z GitHub Actions job: deploy / ubuntu-latest
Run ./scripts/deploy.sh
Error: Input required and not supplied: token
Warning: environment secret PROD_API_KEY is not available in this pull_request context
Deployment step skipped because the release credential was not configured
Error: Process completed with exit code 1.
Local staging validator reports missing release token wiring.
```
