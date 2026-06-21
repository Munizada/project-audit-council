#!/usr/bin/env python3
"""Build release archives for Project Audit Council."""

from __future__ import annotations

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from sync_packaging import sync_packaging

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
VERSION = "v0.1.0"

SKILL_ROOT = ROOT / "skills" / "project-audit-council"
SKILL_ZIP = DIST / f"project-audit-council-skill-{VERSION}.zip"
PLUGIN_ZIP = DIST / f"project-audit-council-plugin-{VERSION}.zip"

PLUGIN_INCLUDE = [
    ".agents",
    ".claude-plugin",
    ".codex-plugin",
    ".github",
    "assets",
    "benchmark",
    "docs",
    "evals",
    "examples",
    "plugins",
    "scripts",
    "skills",
    "tests",
    "AGENTS.md",
    "CHANGELOG.md",
    "CLAUDE.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "README.md",
    "SECURITY.md",
]


def add_path(zip_file: ZipFile, path: Path, arc_prefix: str = "") -> None:
    if path.is_dir():
        for child in sorted(path.rglob("*")):
            if child.is_dir():
                continue
            if "dist" in child.parts or ".git" in child.parts or "__pycache__" in child.parts:
                continue
            arcname = Path(arc_prefix) / child.relative_to(ROOT)
            zip_file.write(child, arcname.as_posix())
    else:
        arcname = Path(arc_prefix) / path.relative_to(ROOT)
        zip_file.write(path, arcname.as_posix())


def build_skill_zip() -> None:
    with ZipFile(SKILL_ZIP, "w", compression=ZIP_DEFLATED) as zf:
        for child in sorted(SKILL_ROOT.rglob("*")):
            if child.is_dir():
                continue
            if "__pycache__" in child.parts:
                continue
            arcname = Path("project-audit-council") / child.relative_to(SKILL_ROOT)
            zf.write(child, arcname.as_posix())


def build_plugin_zip() -> None:
    with ZipFile(PLUGIN_ZIP, "w", compression=ZIP_DEFLATED) as zf:
        for item in PLUGIN_INCLUDE:
            add_path(zf, ROOT / item)


def main() -> int:
    DIST.mkdir(exist_ok=True)
    sync_packaging()
    build_skill_zip()
    build_plugin_zip()
    print(SKILL_ZIP)
    print(PLUGIN_ZIP)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
