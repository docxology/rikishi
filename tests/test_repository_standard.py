"""Repository-standard conformance tests for rikishi."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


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
    assert "files:" in text and "1.1.0" in text
    names = re.findall(r"  - ([^\s]+\.md)", text)
    assert names
    pattern = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
    for name in names:
        content = (ROOT / "docs/manuscript" / name).read_text(encoding="utf-8")
        assert content.strip() and not pattern.search(content), name


def test_version_alignment() -> None:
    assert "1.1.0" in (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = [
        m.group(1)
        for m in re.finditer(r"^##\s+\[?([^\]\s]+)\]?", changelog, re.MULTILINE)
        if m.group(1).lower() != "unreleased"
    ]
    assert headings and headings[0] == "1.1.0"
