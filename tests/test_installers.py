from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.support import REPO_ROOT


class InstallerTests(unittest.TestCase):
    def powershell_command(self) -> list[str]:
        executable = shutil.which("powershell") or shutil.which("pwsh")
        if not executable:
            self.skipTest("PowerShell is not available")
        if Path(executable).name.lower().startswith("pwsh"):
            return [executable, "-NoProfile", "-File"]
        return [executable, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File"]

    def test_codex_powershell_installer_dry_run_does_not_create_destination(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            dest = Path(temp_dir) / ".agents" / "skills" / "project-audit-council"
            result = subprocess.run(
                self.powershell_command()
                + [
                    str(REPO_ROOT / "scripts" / "install-codex.ps1"),
                    "-Destination",
                    str(dest),
                    "-DryRun",
                ],
                cwd=REPO_ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(dest.exists())

    def test_claude_powershell_installer_dry_run_does_not_create_destination(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            project_path = Path(temp_dir) / "project"
            project_path.mkdir()
            result = subprocess.run(
                self.powershell_command()
                + [
                    str(REPO_ROOT / "scripts" / "install-claude.ps1"),
                    "-Scope",
                    "project",
                    "-ProjectPath",
                    str(project_path),
                    "-DryRun",
                ],
                cwd=REPO_ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((project_path / ".claude" / "skills" / "project-audit-council").exists())

    def test_codex_shell_installer_is_idempotent_in_temp_destination(self) -> None:
        bash = shutil.which("bash")
        if not bash:
            self.skipTest("bash is not available")
        with tempfile.TemporaryDirectory() as temp_dir:
            dest = Path(temp_dir) / "codex-skill"
            for _ in range(2):
                result = subprocess.run(
                    [
                        bash,
                        str(REPO_ROOT / "scripts" / "install-codex.sh"),
                        "--destination",
                        str(dest),
                        "--force",
                    ],
                    cwd=REPO_ROOT,
                    text=True,
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((dest / "SKILL.md").exists())

    def test_claude_shell_installer_is_idempotent_in_temp_project(self) -> None:
        bash = shutil.which("bash")
        if not bash:
            self.skipTest("bash is not available")
        with tempfile.TemporaryDirectory() as temp_dir:
            project_path = Path(temp_dir) / "project"
            project_path.mkdir()
            dest = project_path / ".claude" / "skills" / "project-audit-council"
            for _ in range(2):
                result = subprocess.run(
                    [
                        bash,
                        str(REPO_ROOT / "scripts" / "install-claude.sh"),
                        "--scope",
                        "project",
                        "--project-path",
                        str(project_path),
                        "--force",
                    ],
                    cwd=REPO_ROOT,
                    text=True,
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((dest / "SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
