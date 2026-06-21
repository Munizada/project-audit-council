from __future__ import annotations

import json
import unittest

from tests.support import REPO_ROOT


class BenchmarkManifestTests(unittest.TestCase):
    def test_benchmark_manifest_exists(self) -> None:
        path = REPO_ROOT / "benchmark" / "manifest.json"
        self.assertTrue(path.exists(), f"missing benchmark manifest: {path}")

    def test_benchmark_manifest_lists_known_defects(self) -> None:
        path = REPO_ROOT / "benchmark" / "manifest.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        cases = payload["cases"]
        self.assertGreaterEqual(len(cases), 1)
        first = cases[0]
        self.assertIn("expected_findings", first)
        self.assertGreaterEqual(len(first["expected_findings"]), 3)

    def test_benchmark_expected_finding_files_exist(self) -> None:
        path = REPO_ROOT / "benchmark" / "manifest.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        for case in payload["cases"]:
            fixture_root = REPO_ROOT / "benchmark" / case["fixture"]
            self.assertTrue(fixture_root.exists(), case["fixture"])
            for finding in case["expected_findings"]:
                self.assertTrue((fixture_root / finding["file"]).exists(), finding)


if __name__ == "__main__":
    unittest.main()
