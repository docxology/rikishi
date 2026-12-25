import re
from pathlib import Path
from typing import Final
from urllib.parse import unquote, urlsplit

import pytest

INLINE_LINK: Final = re.compile(r"\[[^\]\n]*\]\(<?([^\s)>]+)>?(?:\s+\"[^\"\n]*\")?\)")


def _missing_local_links(root: Path, *, include_generated: bool = True) -> list[str]:
    documents = [root / name for name in ("README.md", "AGENTS.md", "CONTRIBUTING.md")]
    documents.extend(sorted((root / "docs").rglob("*.md")))
    documents.append(root / "docs/manuscript/native/rikishi.md.in")
    missing = []
    for document in documents:
        if not document.is_file():
            continue
        text = re.sub(r"```[^\n]*\n.*?```", "", document.read_text(), flags=re.DOTALL)
        for match in INLINE_LINK.finditer(text):
            href = match.group(1)
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            # The native renderer stages and hydrates this source before resolving links.
            base = (
                root / "output/manuscript"
                if document == root / "docs/manuscript/native/rikishi.md.in"
                else document.parent
            )
            if base != document.parent and url.path.startswith("{{"):
                continue  # Native publication metadata resolves this substitution.
            target = base / unquote(url.path)
            if not include_generated:
                resolved = target.resolve()
                generated = (root / "output", root / "dist", root / ".omo/evidence")
                if any(resolved.is_relative_to(path.resolve()) for path in generated):
                    continue
            if not target.exists():
                missing.append(f"{document.relative_to(root)}: {href}")
    return missing


def test_maintained_uv_run_invocations_are_locked(project_root: Path) -> None:
    offenders = []
    for directory in (project_root / "scripts", project_root / "src"):
        for path in sorted(directory.rglob("*")):
            if path.suffix not in {".sh", ".py"} or not path.is_file():
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if "uv run" not in line:
                    continue
                if "--locked" not in line or "--no-sync" not in line:
                    offenders.append(f"{path.relative_to(project_root)}:{number}: {line.strip()}")
    assert offenders == []


def test_testing_guide_mirrors_locked_makefile_gates(project_root: Path) -> None:
    text = (project_root / "docs/development/testing.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```bash\n(.*?)```", text, flags=re.DOTALL)
    commands = "\n".join(blocks)
    assert "uv sync --locked" in commands
    assert "uv run --locked --no-sync pytest" in commands
    assert "uv run --locked --no-sync python scripts/check_coverage.py" in commands
    assert "uv run --locked --no-sync ruff check src tests scripts typings" in commands
    assert "uv run --locked --no-sync basedpyright" in commands
    for line in commands.splitlines():
        if "uv run" in line:
            assert "--locked" in line and "--no-sync" in line, line


@pytest.mark.integration
def test_authored_documentation_links_resolve(project_root: Path) -> None:
    # Given the actual checkout's maintained guides.
    # When resolving their relative file links.
    missing = _missing_local_links(project_root)
    # Then every local target remains present.
    assert missing == []


def test_distributed_documentation_links_resolve(project_root: Path) -> None:
    # Given maintained guides, without assuming generated or private evidence.
    # When checking source/distribution links only.
    missing = _missing_local_links(project_root, include_generated=False)
    # Then every source target exists independently of a native production run.
    assert missing == []


def test_source_link_scope_does_not_hide_missing_guides(tmp_path: Path) -> None:
    # Given absent generated artifacts and one absent ordinary source guide.
    (tmp_path / "README.md").write_text(
        "[Edition](output/pdf/result.pdf)\n[Wheel](dist/package.whl)\n"
        "[Receipt](.omo/evidence/current/seal.json)\n[Guide](docs/missing.md)\n"
        "[Other private source](.omo/not-evidence.md)\n"
        "[Escaped receipt](.omo/evidence/../source.md)\n"
    )
    # When the explicitly source-only check runs.
    missing = _missing_local_links(tmp_path, include_generated=False)
    # Then only known generated roots are excluded; source mistakes still fail.
    assert missing == ["README.md: docs/missing.md", "README.md: .omo/not-evidence.md",
                       "README.md: .omo/evidence/../source.md"]
    assert len(_missing_local_links(tmp_path)) == 6


@pytest.mark.parametrize("href", ["missing.md", "nested/missing.md"])
def test_missing_documentation_target_is_reported(tmp_path: Path, href: str) -> None:
    # Given an actual document with an absent target.
    (tmp_path / "README.md").write_text(f"[Guide]({href})\n")
    # When resolving its link.
    missing = _missing_local_links(tmp_path)
    # Then the diagnostic identifies both source and target.
    assert missing == [f"README.md: {href}"]


def test_links_resolve_from_their_guide_with_encoded_paths(tmp_path: Path) -> None:
    # Given local, remote, anchor, titled, and illustrative fenced links.
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "guide space.md").write_text("# Topic\n")
    (docs / "README.md").write_text(
        '[Guide](<guide%20space.md> "Read more")\n'
        "[Remote](https://example.invalid/missing.md)\n"
        "[Anchor](#topic)\n"
        "```markdown\n[Example](absent-example.md)\n```\n"
    )
    # When resolving the guide's paths.
    missing = _missing_local_links(tmp_path)
    # Then external links and examples do not become filesystem requirements.
    assert missing == []
