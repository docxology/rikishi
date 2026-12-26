# Verification — Rikishi: Reproducible operation and analysis of the Suggested Upper Merged Ontology

Terminology: application programming interface (API).

Run these checks from a clean checkout (`v1.1.0`):

```bash
uv sync --locked
uv run --locked --no-sync pytest -m 'not integration' -q
python scripts/check_versioning.py --root .
python scripts/build_api_docs.py --check
python scripts/standard_render_manuscript.py --root . --validate-only
python scripts/check_compliance.py --root .
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `uv run --locked --no-sync pytest -m 'not integration' -q` |
| CI workflows | `.github/workflows/check.yml` |
| Manuscript sources | `python scripts/standard_render_manuscript.py --root . --validate-only` (and render/check when applicable) |
| API docs freshness | `python scripts/build_api_docs.py --check` |
| Version consistency | `python scripts/check_versioning.py --root .` |
| Standard conformance | `python scripts/check_compliance.py --root .` |

## What this proves

The checks establish that the code tests pass in the documented environment,
that `docs/manuscript/` sources are complete and have no unresolved
placeholders, that `docs/api/index.md` matches the generated source index,
that version `1.1.0` agrees across package metadata, citation, and
changelog, and that all required docxology public-repository standard surfaces
exist. They do not independently validate scientific claims or external
services; repository-specific evidence and limitations live in `docs/` and the
manuscript.
