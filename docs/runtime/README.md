# Native runtime operation

Install and inspect the pinned native environment, run controlled problems, and interpret fresh-cache and translation diagnostics.

- [Install and diagnose native tools](runtime.md)
- [Source-only cache inheritance](cache-inheritance.md)
- [Run controlled competency questions](inference-tutorial.md)
- [Interpret translation and cache findings](runtime-upstream-report.md)

For catalog inspection and finite methods, start with the
[portable source-checkout setup](../getting-started/installation.md#portable-methods-from-a-source-checkout).

## Python qualification

The documented native workflow uses Python 3.12, the committed uv lock, and
mounted external storage. The v1.1.0 verification summary records the release's full
qualification on CPython 3.12.13. [Native workstation setup](../getting-started/installation.md#native-workstation-workflow) · [Release verification summary](https://github.com/docxology/rikishi/releases/download/v1.1.0/rikishi-1.1.0-verification.md)

The reader-guide revision ran 35 focused tests on each of CPython 3.12.14,
3.14.10, and 3.15.2. These runs covered Knowledge Interchange Format (KIF) parsing, local ontology indexing and
lookup, documentation-language fallback, and source documentation links.
[Reader-guide checks](https://github.com/docxology/rikishi/pull/8)

See the [runtime contributor guide](AGENTS.md) when editing setup, diagnostics,
or qualification notes.

Return to the [documentation map](../README.md).
