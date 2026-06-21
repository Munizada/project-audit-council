from __future__ import annotations

import json
import unittest

from tests.support import REPO_ROOT


class EvalDatasetTests(unittest.TestCase):
    def test_eval_dataset_exists_and_has_minimum_cases(self) -> None:
        path = REPO_ROOT / "evals" / "dataset.json"
        self.assertTrue(path.exists(), f"missing eval dataset: {path}")
        payload = json.loads(path.read_text(encoding="utf-8"))
        cases = payload["cases"]
        self.assertGreaterEqual(len(cases), 15)

    def test_eval_dataset_has_positive_negative_and_ambiguous_cases(self) -> None:
        path = REPO_ROOT / "evals" / "dataset.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        outcomes = {case["expectedActivation"] for case in payload["cases"]}
        self.assertEqual(outcomes, {"activate", "do_not_activate", "ambiguous"})

    def test_eval_cases_have_unique_ids_and_valid_prompts(self) -> None:
        path = REPO_ROOT / "evals" / "dataset.json"
        payload = json.loads(path.read_text(encoding="utf-8"))
        ids = [case["id"] for case in payload["cases"]]
        self.assertEqual(len(ids), len(set(ids)))
        for case in payload["cases"]:
            self.assertIsInstance(case["prompt"], str)
            self.assertTrue(case["prompt"].strip())
            self.assertIn(case["expectedActivation"], {"activate", "do_not_activate", "ambiguous"})


if __name__ == "__main__":
    unittest.main()
