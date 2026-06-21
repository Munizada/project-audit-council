#!/usr/bin/env python3
"""Synchronize packaged plugin copies from canonical repository sources."""

from __future__ import annotations

import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_SKILL_ROOT = ROOT / "skills" / "project-audit-council"
PACKAGED_PLUGIN_ROOT = ROOT / "plugins" / "project-audit-council"
PACKAGED_SKILL_ROOT = PACKAGED_PLUGIN_ROOT / "skills" / "project-audit-council"
ROOT_MANIFEST = ROOT / ".codex-plugin" / "plugin.json"
PACKAGED_MANIFEST = PACKAGED_PLUGIN_ROOT / ".codex-plugin" / "plugin.json"
IGNORED_NAMES = {"__pycache__"}
LOCK_DIR = ROOT / ".sync-packaging.lock"


class PackagingLock:
    def __enter__(self) -> None:
        deadline = time.monotonic() + 30
        while True:
            try:
                LOCK_DIR.mkdir()
                return
            except FileExistsError:
                if time.monotonic() > deadline:
                    raise RuntimeError(f"Timed out waiting for packaging sync lock: {LOCK_DIR}")
                time.sleep(0.1)

    def __exit__(self, exc_type, exc, tb) -> None:
        if LOCK_DIR.exists():
            LOCK_DIR.rmdir()


def sync_tree(source: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    expected_files: set[str] = set()

    for child in sorted(source.rglob("*")):
        if any(part in IGNORED_NAMES for part in child.parts):
            continue
        target = destination / child.relative_to(source)
        if child.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            expected_files.add(child.relative_to(source).as_posix())
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(child, target)

    for child in sorted(destination.rglob("*"), reverse=True):
        if child == destination:
            continue
        if child.is_file() or child.is_symlink():
            relative = child.relative_to(destination).as_posix()
            if relative not in expected_files:
                child.unlink()
        elif not any(child.iterdir()):
            child.rmdir()


def sync_packaging() -> None:
    with PackagingLock():
        sync_tree(CANONICAL_SKILL_ROOT, PACKAGED_SKILL_ROOT)
        PACKAGED_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT_MANIFEST, PACKAGED_MANIFEST)


def main() -> int:
    sync_packaging()
    print(PACKAGED_MANIFEST)
    print(PACKAGED_SKILL_ROOT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
