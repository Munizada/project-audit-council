from __future__ import annotations

import subprocess
import unittest
from zipfile import ZipFile

from tests.support import PYTHON, REPO_ROOT


class BuildReleaseTests(unittest.TestCase):
    def test_plugin_archive_contains_validation_assets(self) -> None:
        result = subprocess.run(
            [PYTHON, str(REPO_ROOT / "scripts" / "build_release.py")],
            cwd=REPO_ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

        archive = REPO_ROOT / "dist" / "project-audit-council-plugin-v0.1.0.zip"
        with ZipFile(archive) as zip_file:
            names = set(zip_file.namelist())

        self.assertIn("evals/dataset.json", names)
        self.assertIn("benchmark/manifest.json", names)
        self.assertIn("tests/test_audit_probe.py", names)


if __name__ == "__main__":
    unittest.main()
