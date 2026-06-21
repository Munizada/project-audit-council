from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tests.support import REPO_ROOT, run_python


class AuditProbeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.script = REPO_ROOT / "skills" / "project-audit-council" / "scripts" / "audit_probe.py"

    def test_invalid_package_json_is_reported_as_structured_warning(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "package.json").write_text("{ invalid json", encoding="utf-8")

            result = run_python(self.script, REPO_ROOT, "--root", str(root), "--json")

            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertIn("parsing_warnings", payload)
            self.assertEqual(payload["parsing_warnings"][0]["file"], "package.json")

    def test_probe_emits_explicit_command_risk_categories(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "package.json").write_text(
                json.dumps(
                    {
                        "scripts": {
                            "lint": "eslint .",
                            "format": "prettier --write .",
                            "format:check": "prettier --check .",
                            "test": "vitest run",
                            "build": "vite build",
                        }
                    }
                ),
                encoding="utf-8",
            )
            (root / "package-lock.json").write_text("{}", encoding="utf-8")

            result = run_python(self.script, REPO_ROOT, "--root", str(root), "--json")

            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            categories = payload["command_categories"]
            self.assertIn("dependency_install_commands", categories)
            self.assertIn("potentially_mutating_commands", categories)
            self.assertIn("verification_commands_with_local_artifacts", categories)
            self.assertIn("npm ci", categories["dependency_install_commands"])
            self.assertIn("npm run format", categories["potentially_mutating_commands"])
            self.assertIn("npm run format:check", categories["read_only_commands"])

    def test_probe_classifies_nested_package_scripts_for_monorepo(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            app = root / "apps" / "api"
            app.mkdir(parents=True)
            (app / "package.json").write_text(
                json.dumps({"scripts": {"test": "node --test", "format": "prettier --write ."}}),
                encoding="utf-8",
            )

            result = run_python(self.script, REPO_ROOT, "--root", str(root), "--json")

            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            categories = payload["command_categories"]
            self.assertIn("npm --prefix apps/api run test", categories["verification_commands_with_local_artifacts"])
            self.assertIn("npm --prefix apps/api run format", categories["potentially_mutating_commands"])

    def test_probe_returns_stable_top_level_keys_for_empty_repo(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)

            result = run_python(self.script, REPO_ROOT, "--root", str(root), "--json")

            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(
                sorted(payload.keys()),
                [
                    "command_categories",
                    "config_files",
                    "env_files_present",
                    "evidence",
                    "file_count_sampled",
                    "frameworks",
                    "human_review_required",
                    "important_files",
                    "languages",
                    "limitations",
                    "lockfiles",
                    "package_managers",
                    "parsing_warnings",
                    "root",
                    "stack",
                ],
            )

    def test_nonexistent_root_fails_cleanly(self) -> None:
        missing = REPO_ROOT / "definitely-missing-root-for-probe"
        result = run_python(self.script, REPO_ROOT, "--root", str(missing), "--json")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Root is not a directory", result.stderr + result.stdout)


if __name__ == "__main__":
    unittest.main()
