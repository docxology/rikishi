# Versioning and releases

Development uses calendar versions in the form `YYYY.MM.DD` with an optional
numeric revision. The planned version is `2026.12.31`. Record it in
`pyproject.toml`, the runtime package, `CITATION.cff`, `codemeta.json`,
`.zenodo.json`, the [companion configuration](../manuscript/config.yaml)
and the planned [changelog](../../CHANGELOG.md) heading. Python package
metadata and `uv.lock` normalize numeric segments, so `2027.01.03` appears
there as `2027.1.3`. When the lock changes, refresh its checksum in both
packaged study files and prepare a fresh portable input bundle.

The published [software](https://doi.org/10.5281/zenodo.23987623) and
[manuscript](https://doi.org/10.5281/zenodo.23987671) each have their own
digital object identifier (DOI) for version 1.1.0. Keep those citations
with the archived editions. The development version has no release date
or version DOI.

Before a release, complete [verification](../verification.md) and the
[release checklist](../publication/release-checklist.md). Create a tag only
with maintainer authorization. Never move existing tags or minted DOIs.
