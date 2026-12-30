"""Exercise real ZIP inputs without provisioning a JDK or touching an installed runtime."""

import zipfile
from pathlib import Path

import pytest

from rikishi.cache_jar_identity import jar_content_identity
from rikishi.runtime_setup import _stage_dependency


def _jar(path: Path, *, changed: bool = False, reverse: bool = False) -> None:
    entries = [
        ("META-INF/MANIFEST.MF", b"Manifest-Version: 1.0\r\n\r\n"),
        ("META-INF/LICENSE", b"different" if changed else b"license"),
        ("example/Entry.class", b"class bytes"),
    ]
    with zipfile.ZipFile(path, "x") as archive:
        for name, data in entries[::-1] if reverse else entries:
            record = zipfile.ZipInfo(name)
            if reverse:
                record.date_time = (2026, 12, 21, 12, 0, 0)
                record.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(record, data)


def test_staging_preserves_all_content_and_exact_archive(tmp_path: Path) -> None:
    original = tmp_path / "ant.jar"
    canonical = tmp_path / "reference.jar"
    target = tmp_path / "staged.jar"
    _jar(original, reverse=True)
    _jar(canonical)
    pinned = jar_content_identity(canonical)
    before = original.read_bytes()
    assert before != canonical.read_bytes()
    _stage_dependency(original, target, content=pinned.content_sha256, archive=pinned.archive_sha256)
    assert original.read_bytes() == before
    assert target.read_bytes() == canonical.read_bytes()
    with pytest.raises(FileExistsError):
        _stage_dependency(original, target, content=pinned.content_sha256, archive=pinned.archive_sha256)


def test_staging_rejects_changed_resource_and_wrong_pin(tmp_path: Path) -> None:
    canonical = tmp_path / "reference.jar"
    changed = tmp_path / "altered.jar"
    target = tmp_path / "staged.jar"
    _jar(canonical)
    _jar(changed, changed=True)
    pinned = jar_content_identity(canonical)
    with pytest.raises(ValueError, match="dependency content"):
        _stage_dependency(changed, target, content=pinned.content_sha256, archive=pinned.archive_sha256)
    assert not target.exists()
    with pytest.raises(ValueError, match="staged dependency identity"):
        _stage_dependency(canonical, target, content=pinned.content_sha256, archive="0" * 64)
