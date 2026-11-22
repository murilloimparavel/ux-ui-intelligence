import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_skill.py"
SKILL = ROOT / "skills" / "ux-ui-intelligence"


class SkillBundleTests(unittest.TestCase):
    def run_validator(self, root=ROOT):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_validator_accepts_repository_bundle(self):
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_taxonomy_covers_each_routed_reference_owner(self):
        taxonomy = json.loads(
            (SKILL / "references" / "taxonomy.json").read_text(encoding="utf-8")
        )
        concepts = taxonomy["concepts"]
        owners = {concept["owner"] for concept in concepts}
        indexed = {
            link.split(")", 1)[0]
            for line in (SKILL / "references" / "INDEX.md").read_text(encoding="utf-8").splitlines()
            for link in line.split("](")[1:]
        }
        self.assertEqual(len({concept["id"] for concept in concepts}), len(concepts))
        self.assertTrue(owners)
        self.assertTrue(all((SKILL / "references" / owner).is_file() for owner in owners))
        self.assertTrue(all(owner in {item.split("#", 1)[0] for item in indexed} for owner in owners))
        self.assertTrue(all(concept["canonical_ref"] == concept["owner"] for concept in concepts))
        self.assertEqual(len(taxonomy["domains"]), 6)
        self.assertGreaterEqual(sum(concept["type"] == "pattern" for concept in concepts), 25)

    def test_component_references_cover_requested_surface_areas(self):
        references = SKILL / "references" / "components"
        required = (
            "inbox-and-messaging.md",
            "search-and-filtering.md",
            "inputs-and-forms.md",
            "navigation-menus-and-command.md",
            "collections-and-data-grids.md",
            "charts-and-dashboards.md",
            "forms-settings-and-permissions.md",
            "feedback-notifications-onboarding.md",
            "collaboration-and-universal-states.md",
        )
        self.assertTrue(all((references / name).is_file() for name in required))
        taxonomy = json.loads(
            (SKILL / "references" / "taxonomy.json").read_text(encoding="utf-8")
        )
        concepts = {concept["id"]: concept for concept in taxonomy["concepts"]}
        required_patterns = {
            "UXI-PAT-INBOX",
            "UXI-PAT-MESSAGING-THREAD",
            "UXI-PAT-SEARCH",
            "UXI-PAT-FILTER",
            "UXI-PAT-COMBOBOX",
            "UXI-PAT-MENU",
            "UXI-PAT-DIALOG",
            "UXI-PAT-CARDS",
            "UXI-PAT-LISTS",
            "UXI-PAT-DATA-TABLE",
            "UXI-PAT-DATA-GRID",
            "UXI-PAT-DASHBOARD",
            "UXI-PAT-CHART",
            "UXI-PAT-SETTINGS",
            "UXI-PAT-PERMISSIONS",
            "UXI-PAT-ONBOARDING",
            "UXI-PAT-ONBOARDING-CHECKLIST",
            "UXI-PAT-TOAST",
            "UXI-PAT-NOTIFICATION-BANNER",
            "UXI-PAT-NOTIFICATION-INBOX",
            "UXI-PAT-COMMAND-PALETTE",
        }
        self.assertTrue(required_patterns.issubset(concepts))
        self.assertTrue(all(concepts[item]["type"] == "pattern" for item in required_patterns))

    def test_evaluation_matrix_has_25_positive_cases_and_negatives(self):
        cases = (ROOT / "evals" / "activation-and-quality.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(cases.count("| EVAL-"), 25)
        self.assertIn("Should not activate by itself", cases)
        self.assertIn("NOT TESTED", cases)
        self.assertIn("Codex decision and implementation cases", cases)

    def test_large_search_guidance_preserves_race_and_performance_criteria(self):
        module = (SKILL / "references" / "components" / "search-and-filtering.md").read_text(encoding="utf-8")
        for term in (
            "server-side",
            "Debounce",
            "ignore stale responses",
            "stable unique tie-breaker",
            "Reset pagination",
            "p95 end-to-end latency",
            "task completion/success",
        ):
            self.assertIn(term.lower(), module.lower())

    def test_validator_rejects_unknown_related_taxonomy_id(self):
        with tempfile.TemporaryDirectory() as temporary:
            copy = Path(temporary) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            taxonomy_path = copy / "skills" / "ux-ui-intelligence" / "references" / "taxonomy.json"
            taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8"))
            taxonomy["concepts"][0]["related_ids"].append("UXI-UNKNOWN-000")
            taxonomy_path.write_text(json.dumps(taxonomy), encoding="utf-8")
            result = self.run_validator(copy)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Unknown related ID", result.stdout)

    def test_validator_rejects_unknown_domain_and_duplicate_source_id(self):
        with tempfile.TemporaryDirectory() as temporary:
            copy = Path(temporary) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            taxonomy_path = copy / "skills" / "ux-ui-intelligence" / "references" / "taxonomy.json"
            taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8"))
            taxonomy["concepts"][0]["domain"] = "UXI-UNKNOWN-DOMAIN"
            taxonomy_path.write_text(json.dumps(taxonomy), encoding="utf-8")
            sources_path = copy / "SOURCES.md"
            sources_path.write_text(
                sources_path.read_text(encoding="utf-8") + "\n- `SRC-001` | duplicate\n",
                encoding="utf-8",
            )
            result = self.run_validator(copy)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Unknown domain", result.stdout)
            self.assertIn("Duplicate source ID", result.stdout)

    def test_validator_rejects_duplicate_alias_across_concepts(self):
        with tempfile.TemporaryDirectory() as temporary:
            copy = Path(temporary) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            taxonomy_path = copy / "skills" / "ux-ui-intelligence" / "references" / "taxonomy.json"
            taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8"))
            taxonomy["concepts"][1]["aliases"].append(taxonomy["concepts"][0]["aliases"][0])
            taxonomy_path.write_text(json.dumps(taxonomy), encoding="utf-8")
            result = self.run_validator(copy)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Duplicate taxonomy alias", result.stdout)

    def test_validator_rejects_orphan_reference(self):
        with tempfile.TemporaryDirectory() as temporary:
            copy = Path(temporary) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            orphan = copy / "skills" / "ux-ui-intelligence" / "references" / "orphan.md"
            orphan.write_text("# Orphan\n", encoding="utf-8")
            result = self.run_validator(copy)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Reference is not directly indexed", result.stdout)

    def test_graph_preserves_legacy_ids_and_deterministic_retrieval(self):
        import importlib.util
        taxonomy = json.loads((SKILL / "references" / "taxonomy.json").read_text(encoding="utf-8"))
        baseline = json.loads((ROOT / "tests" / "fixtures" / "taxonomy-v1-concept-ids.json").read_text(encoding="utf-8"))
        self.assertTrue(set(baseline).issubset({item["id"] for item in taxonomy["concepts"]}))
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        graph_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(graph_module)
        graph = graph_module.load_graph()
        first = graph_module.search(graph, query="stale search results", depth=2)
        second = graph_module.search(graph, query="stale search results", depth=2)
        self.assertEqual(first, second)
        self.assertEqual(first["results"][0]["id"], "UXI-PROB-STALE-SEARCH")
        self.assertIn("components/search-and-filtering.md", [item["path"] for item in first["recommended_references"]])
        self.assertTrue(all("path" in item and "score" in item for item in first["results"]))

    def test_graph_search_handles_intent_limits_and_no_match(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        graph_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(graph_module)
        graph = graph_module.load_graph()
        result = graph_module.search(graph, intent="UXI-INTENT-TRIAGE", depth=1, max_results=5, max_docs=2)
        self.assertTrue(result["results"])
        self.assertLessEqual(len(result["results"]), 5)
        self.assertLessEqual(len(result["recommended_references"]), 2)
        self.assertEqual(graph_module.search(graph, query="no-such-ux-concept")["results"], [])

    def test_graph_validator_rejects_edge_without_context(self):
        with tempfile.TemporaryDirectory() as temporary:
            copy = Path(temporary) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            taxonomy_path = copy / "skills" / "ux-ui-intelligence" / "references" / "taxonomy.json"
            taxonomy = json.loads(taxonomy_path.read_text(encoding="utf-8"))
            taxonomy["graph_edges"][0]["context"] = ""
            taxonomy_path.write_text(json.dumps(taxonomy), encoding="utf-8")
            result = self.run_validator(copy)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Graph edge requires context", result.stdout)

    def test_graph_explain_is_safe_on_ambiguous_and_missing_concepts(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        ambiguous = module.explain(graph, "triage")
        self.assertEqual(ambiguous["status"], "ambiguous")
        self.assertGreaterEqual(len(ambiguous["candidates"]), 2)
        missing = module.explain(graph, "unknown concept without evidence")
        self.assertEqual(missing["status"], "not_found")

    def test_graph_path_direction_and_no_path_contract(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        path = module.path_query(graph, "UXI-PAT-SEARCH", "UXI-PROB-STALE-SEARCH")
        self.assertEqual(path["status"], "ok")
        self.assertEqual(path["topologically_shortest"][0]["type"], "SOLVES")
        reverse = module.path_query(graph, "UXI-PROB-STALE-SEARCH", "UXI-PAT-SEARCH")
        self.assertEqual(reverse["status"], "no_path")

    def test_graph_section_is_bounded_and_selects_specific_heading(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.section(module.load_graph(), "UXI-PAT-DATA-GRID", max_chars=1500)
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["heading"], "Data-grid behavior")
        self.assertLessEqual(len(result["text"]), 1500)
        self.assertIn("components/collections-and-data-grids.md:", result["message"])

    def test_graph_budget_reports_truncated_references_and_keeps_contraindications(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="inbox triage bulk actions undo", depth=2, budget_chars=1000)
        self.assertTrue(result["truncated_references"])
        self.assertTrue(result["critical_contraindications"])

    def test_graph_diagnostics_report_alias_ambiguity_and_coverage_gaps(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.diagnose(module.load_graph())
        self.assertTrue(any(issue["kind"] == "ambiguous_alias" for issue in result["issues"]))
        self.assertTrue(result["coverage_gaps"])


if __name__ == "__main__":
    unittest.main()
