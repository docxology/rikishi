# Verification — Rikishi: Reproducible operation and analysis of the Suggested Upper Merged Ontology

Terminology: application programming interface (API).

Run these checks from a clean checkout after the [storage setup](../AGENTS.md).

```bash
uv sync --locked
make portable
python scripts/check_versioning.py --root .
python scripts/build_api_docs.py --check
python scripts/standard_render_manuscript.py --root . --validate-only
python scripts/check_compliance.py --root .
```

| Surface | Verified by |
| --- | --- |
| Repository tests | `make portable` |
| CI workflows | `.github/workflows/check.yml` |
| Manuscript sources | `python scripts/standard_render_manuscript.py --root . --validate-only` (and render/check when applicable) |
| API docs freshness | `python scripts/build_api_docs.py --check` |
| Version consistency | `python scripts/check_versioning.py --root .` |
| Standard conformance | `python scripts/check_compliance.py --root .` |

The portable suite uses the pinned public study inputs. Complete the
[full native checks](development/testing.md) separately for installed tools,
coverage gates and the [research manuscript](publication/manuscript.md).

## What this proves

The checks establish that the code tests pass in the documented environment,
that `docs/manuscript/` sources are complete and have no unresolved
placeholders, that `docs/api/index.md` matches the generated source index,
that the planned calendar version agrees across package metadata, citation, and
changelog, and that all required docxology public-repository standard surfaces
exist. They do not independently validate scientific claims or external
services; repository-specific evidence and limitations live in `docs/` and the
manuscript.
