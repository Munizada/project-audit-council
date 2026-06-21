#!/usr/bin/env python3
"""Run the full local validation suite for Project Audit Council."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from sync_packaging import sync_packaging

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run(command: list[str], *, optional: bool = False) -> int:
    print(f"[run_validation_suite] {' '.join(command)}", flush=True)
    completed = subprocess.run(command, cwd=ROOT, check=False)
    if completed.returncode != 0 and not optional:
        return completed.returncode
    return 0


def main() -> int:
    sync_packaging()

    commands: list[tuple[list[str], bool]] = [
        ([PYTHON, "scripts/validate_repo.py"], False),
        ([PYTHON, "-m", "compileall", "scripts", "skills/project-audit-council/scripts"], False),
        ([PYTHON, "-m", "unittest", "discover", "-s", "tests", "-v"], False),
        ([PYTHON, "skills/project-audit-council/scripts/audit_probe.py", "--root", ".", "--json"], False),
    ]

    if shutil.which("git"):
        commands.append((["git", "-c", "core.autocrlf=false", "diff", "--check"], False))
    if shutil.which("claude"):
        commands.append((["claude", "plugin", "validate", "."], False))

    for command, optional in commands:
        status = run(command, optional=optional)
        if status != 0:
            return status

    print("[run_validation_suite] Validation suite passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
