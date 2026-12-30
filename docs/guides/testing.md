# Testing

Tests live under `tests/` and run with:

```bash
uv run --locked --no-sync pytest -m 'not integration' -q
```

CI configuration: `.github/workflows/check.yml`. The suite is deterministic and offline; tests use real
files or temporary fixtures and avoid mocking conformance-critical behavior.
The repository-standard checks in `../verification.md` accompany the domain
test suite.
