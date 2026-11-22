import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_skill.py"


class SkillBundleTests(unittest.TestCase):
    def test_validator_accepts_repository_bundle(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_all_routed_modules_exist_and_are_nonempty(self):
        skill_dir = ROOT / "skills" / "ux-ui-intelligence"
        modules = list((skill_dir / "references").glob("*.md"))
        self.assertGreaterEqual(len(modules), 7)
        self.assertTrue(all(module.stat().st_size > 200 for module in modules))

    def test_eval_cases_include_positive_and_negative_routing(self):
        cases = (ROOT / "evals" / "activation-and-quality.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Should activate", cases)
        self.assertIn("Should not activate", cases)
        self.assertIn("Output review questions", cases)

    def test_large_search_guidance_covers_scale_and_race_conditions(self):
        module = (
            ROOT
            / "skills"
            / "ux-ui-intelligence"
            / "references"
            / "journeys-and-information-architecture.md"
        ).read_text(encoding="utf-8")
        cases = (ROOT / "evals" / "activation-and-quality.md").read_text(
            encoding="utf-8"
        )
        for term in (
            "server-side",
            "Debounce",
            "ignore responses",
            "stable unique tie-breaker",
            "reset pagination",
            "p95",
            "task completion/success",
        ):
            self.assertIn(term, module)
        self.assertIn("A lista tem muitos clientes", cases)


if __name__ == "__main__":
    unittest.main()
