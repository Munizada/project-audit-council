from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

from tests.support import make_temp_repo


class ValidateRepoTests(unittest.TestCase):
    def run_validator(self, repo_root: Path) -> subprocess.CompletedProcess[str]:
        script = repo_root / "scripts" / "validate_repo.py"
        return subprocess.run(
            [str(Path(__import__("sys").executable)), str(script)],
            cwd=repo_root,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_validator_rejects_overlong_skill_description(self) -> None:
        temp_dir, repo_root = make_temp_repo()
        self.addCleanup(temp_dir.cleanup)
        skill = repo_root / "skills" / "project-audit-council" / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        lines = text.splitlines()
        lines[2] = "description: " + ("very long description " * 30).strip()
        text = "\n".join(lines) + "\n"
        skill.write_text(text, encoding="utf-8")

        result = self.run_validator(repo_root)

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("description", result.stdout.lower())

    def test_validator_detects_extra_packaged_skill_file(self) -> None:
        temp_dir, repo_root = make_temp_repo()
        self.addCleanup(temp_dir.cleanup)
        extra = repo_root / "plugins" / "project-audit-council" / "skills" / "project-audit-council" / "references" / "extra-packaged-only.md"
        extra.write_text("packaged drift", encoding="utf-8")

        result = self.run_validator(repo_root)

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("extra-packaged-only.md", result.stdout)

    def test_validator_detects_marketplace_version_mismatch(self) -> None:
        temp_dir, repo_root = make_temp_repo()
        self.addCleanup(temp_dir.cleanup)
        marketplace = repo_root / ".claude-plugin" / "marketplace.json"
        text = marketplace.read_text(encoding="utf-8").replace('"version": "0.1.0"', '"version": "9.9.9"', 1)
        marketplace.write_text(text, encoding="utf-8")

        result = self.run_validator(repo_root)

        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("version", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
