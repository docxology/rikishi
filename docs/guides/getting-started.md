# Getting started

Terminology: Standard Upper Ontology Knowledge Interchange Format (SUO-KIF); automated theorem proving (ATP); Free Energy Principle (FEP); Model Context Protocol (MCP).

A source-bound operator and research workbench for the Suggested Upper Merged Ontology (SUMO): installs Sigma and an ATP environment, indexes SUO-KIF source with provenance, provides a local dashboard and read-only MCP tools, and develops scoped FEP/active-inference research examples.

## Setup and checks

```bash
uv sync --locked
uv run --locked --no-sync pytest -m 'not integration' -q
```

- Documentation map: [../README.md](../README.md)
- Verification commands: [../verification.md](../verification.md)
- Standard contract: [../repository-standard.md](../repository-standard.md)
- Manuscript: [../manuscript/README.md](../manuscript/README.md)
