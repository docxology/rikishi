"""Repository-standard conformance tests for rikishi."""

import re
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VERSION = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]


def test_required_standard_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/documentation-index.md",
        "docs/repository-standard.md",
        "docs/verification.md",
        "docs/manuscript/README.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
        "docs/api/index.md",
        "CONTRIBUTING.md",
        "CHANGELOG.md",
        "CITATION.cff",
    ):
        assert (ROOT / rel).is_file() and (ROOT / rel).stat().st_size > 0, rel


def test_manuscript_declares_files_version_and_no_placeholders() -> None:
    text = (ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    config = yaml.safe_load(text)
    assert config["paper"]["version"] == VERSION
    publication = config["publication"]
    assert publication["release_status"] == "unreleased"
    assert publication["intended_version"] == VERSION
    assert publication["last_published_version"] == "1.1.0"
    names = re.findall(r"  - ([^\s]+\.md)", text)
    assert names
    pattern = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
    for name in names:
        content = (ROOT / "docs/manuscript" / name).read_text(encoding="utf-8")
        assert content.strip() and not pattern.search(content), name


def test_version_alignment() -> None:
    citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["version"] == VERSION
    assert not {"doi", "date-released", "identifiers"} & citation.keys()
    archived, = citation["references"]
    assert archived["version"] == "1.1.0"
    assert archived["doi"] == "10.5281/zenodo.23987623"
    assert archived["identifiers"][0]["value"] == "10.5281/zenodo.23987622"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = [
        m.group(1)
        for m in re.finditer(r"^##\s+\[?([^\]\s]+)\]?", changelog, re.MULTILINE)
        if m.group(1).lower() != "unreleased"
    ]
    assert headings and headings[0] == VERSION
    assert f"## [{VERSION}] (planned)" in changelog.splitlines()
    assert "1.1.0" in headings[1:]
