import json
import re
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

    def test_bundle_markdown_links_do_not_escape_skill_directory(self):
        for source in SKILL.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
                if target.startswith(("https://", "http://", "mailto:", "#")):
                    continue
                path = (source.parent / target.split("#", 1)[0]).resolve()
                with self.subTest(source=source, target=target):
                    self.assertTrue(path.is_relative_to(SKILL.resolve()))
                    self.assertTrue(path.is_file())

    def test_evaluation_matrix_has_25_positive_cases_and_negatives(self):
        cases = (ROOT / "evals" / "activation-and-quality.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(cases.count("| EVAL-"), 29)
        self.assertIn("Should not activate by itself", cases)
        self.assertIn("NOT TESTED", cases)
        self.assertIn("Codex decision and implementation cases", cases)

    def test_new_knowledge_ids_and_evaluations_are_connected_to_sources(self):
        taxonomy = json.loads((SKILL / "references" / "taxonomy.json").read_text(encoding="utf-8"))
        concepts = {concept["id"]: concept for concept in taxonomy["concepts"]}
        graph_nodes = {node["id"]: node for node in taxonomy["graph_nodes"]}
        source_ids = {source["id"] for source in taxonomy["source_catalog"]}
        self.assertTrue({"SRC-038", "SRC-039"}.issubset(source_ids))
        self.assertIn("UXI-TECH-FLIP-TRANSITION", graph_nodes)
        self.assertIn("UXI-TECH-SHARED-ELEMENT-TRANSITION", graph_nodes)
        self.assertTrue({"SRC-011", "SRC-031", "SRC-032", "SRC-033", "SRC-034", "SRC-038", "SRC-039"}.issubset(set(concepts["UXI-FND-MOTION"]["source_ids"])))
        self.assertTrue({"SRC-028", "SRC-029", "SRC-030"}.issubset(set(concepts["UXI-FND-EVALUATION"]["source_ids"])))
        for node in graph_nodes.values():
            self.assertTrue(set(node.get("source_ids", [])).issubset(source_ids))
        for edge in taxonomy["graph_edges"]:
            self.assertTrue(set(edge.get("source_ids", [])).issubset(source_ids))

    def test_default_markdown_search_surfaces_ambiguity_contraindications_and_truncation(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        accessibility = module.search(graph, query="dragging movement 2.5.7", depth=2)
        self.assertIn("UXI-FND-EVALUATION", {item["id"] for item in accessibility["results"]})
        experiment = module.search(graph, query="A/B test power sample ratio mismatch", depth=2)
        self.assertIn("UXI-FND-RESEARCH", {item["id"] for item in experiment["results"]})
        ambiguous = module.markdown(module.search(graph, query="triage", depth=1))
        self.assertIn("## Ambiguous query", ambiguous)
        self.assertIn("UXI-COMP-INBOX", ambiguous)
        unsafe = module.markdown(module.search(graph, query="inbox triage bulk actions undo", depth=2, budget_chars=1000))
        self.assertIn("## Critical contraindications", unsafe)
        self.assertIn("## References omitted or truncated by limits", unsafe)
        self.assertIn("Sources:", unsafe)

    def test_reference_cap_omissions_are_reported_in_markdown(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="animação de saída modal foco", depth=2, max_docs=1)
        self.assertTrue(result["truncated_references"])
        self.assertIn("## References omitted or truncated by limits", module.markdown(result))

    def test_motion_queries_route_to_relevant_reference(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        for query in ("animação de saída modal foco", "scroll driven animation reduced motion", "lottie animation fallback"):
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=1, max_docs=4, budget_chars=50000)
                self.assertIn("foundations/motion-design.md", [item["path"] for item in result["recommended_references"]])

    def test_default_budget_includes_motion_and_modal_references(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="animação de saída modal foco", depth=2)
        refs = {item["path"] for item in result["recommended_references"]}
        self.assertTrue({"foundations/motion-design.md", "components/navigation-and-overlays.md"}.issubset(refs))
        self.assertLessEqual(sum(len(item["excerpt"]) for item in result["recommended_references"]), 12000)
        self.assertTrue(all(item["path"] in result["truncated_references"] for item in result["recommended_references"] if item["truncated"]))

    def test_unmentioned_search_problem_does_not_outrank_requested_feedback(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        mixed = module.search(graph, query="reduce motion while preserving search feedback", depth=2)
        top = [item["id"] for item in mixed["results"][:5]]
        self.assertNotIn("UXI-PROB-STALE-SEARCH", top)
        self.assertIn("UXI-PAT-SEARCH", top)
        self.assertIn("UXI-PAT-MOTION", top)
        stale = module.search(graph, query="filtro de clientes com busca ao digitar requisições fora de ordem", depth=2)
        self.assertIn("UXI-PROB-STALE-SEARCH", [item["id"] for item in stale["results"][:5]])

    def test_multiword_alias_does_not_match_generic_residual_word(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        generic = module.search(graph, query="stale search results race pagination", depth=1)
        self.assertNotIn("UXI-STATE-EMPTY", [item["id"] for item in generic["results"][:5]])
        exact = module.search(graph, query="no results", depth=1)
        self.assertIn("UXI-STATE-EMPTY", [item["id"] for item in exact["results"]])

    def test_short_exact_alias_is_not_scored_as_near_certain(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        focus = module.score(graph["nodes"]["UXI-FND-EVALUATION"], "foco")
        explicit = module.score(graph["nodes"]["UXI-FND-EVALUATION"], "avaliação heurística")
        self.assertGreaterEqual(focus, 65)
        self.assertLess(focus, 85)
        self.assertGreater(explicit, focus)

    def test_empty_search_keeps_reference_status_contract(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="no-such-ux-concept", depth=2)
        self.assertEqual(result["reference_status"], [])

    def test_intent_triage_alias_routes_to_triage_intent(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), intent="triage", depth=1)
        self.assertIn("UXI-INTENT-TRIAGE", [item["id"] for item in result["results"]])
        self.assertTrue(result["results"])

    def test_reference_retrieval_uses_candidates_beyond_display_limit(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="animação de saída modal foco", depth=2, max_results=1)
        self.assertEqual([item["id"] for item in result["results"]], ["UXI-FND-MOTION"])
        self.assertIn("components/navigation-and-overlays.md", [item["path"] for item in result["recommended_references"]])

    def test_generic_definition_terms_do_not_promote_unrelated_decisions(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        table = module.search(graph, query="data table grid selection keyboard", depth=1)
        self.assertNotIn("UXI-DEC-CHART", [item["id"] for item in table["results"][:5]])
        motion = module.search(graph, query="motion reduced motion accessibility", depth=1)
        self.assertNotIn("UXI-DEC-FORMS", [item["id"] for item in motion["results"][:5]])
        chart = module.search(graph, query="choose a chart for data", depth=1)
        self.assertIn("UXI-DEC-CHART", [item["id"] for item in chart["results"]])

    def test_graded_retrieval_dataset_has_valid_judgments_and_splits(self):
        data = json.loads((ROOT / "evals" / "graded-retrieval.json").read_text(encoding="utf-8"))
        taxonomy = json.loads((SKILL / "references" / "taxonomy.json").read_text(encoding="utf-8"))
        ids = {node["id"] for node in taxonomy["concepts"] + taxonomy["graph_nodes"]}
        cases = data["cases"]
        self.assertEqual(len(cases), 24)
        self.assertEqual(len({item["id"] for item in cases}), len(cases))
        self.assertEqual({split: sum(item["split"] == split for item in cases) for split in ("development", "holdout")}, {"development": 12, "holdout": 12})
        for item in cases:
            self.assertTrue(set(item["grades"]).issubset(ids))
            self.assertTrue(set(item["grades"].values()).issubset({0, 1, 2}))
            self.assertIn(2, item["grades"].values())

    def test_graded_results_preserve_each_judged_essential_recall(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("graded_eval", ROOT / "scripts" / "evaluate_graded_retrieval.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph_spec = importlib.util.spec_from_file_location("graded_graph", SKILL / "scripts" / "knowledge_graph.py")
        graph_module = importlib.util.module_from_spec(graph_spec)
        graph_spec.loader.exec_module(graph_module)
        cases = json.loads((ROOT / "evals" / "graded-retrieval.json").read_text(encoding="utf-8"))["cases"]
        actual = module.evaluate(graph_module, cases, SKILL / "references" / "taxonomy.json")
        baseline = json.loads((ROOT / "evals" / "graded-retrieval-baseline.json").read_text(encoding="utf-8"))["cases"]
        self.assertEqual([item["id"] for item in actual], [item["id"] for item in baseline])
        for case, before, after in zip(cases, baseline, actual):
            with self.subTest(case=before["id"]):
                self.assertGreaterEqual(after["essential_recall_at_10"], before["essential_recall_at_10"])
                essential = {key for key, grade in case["grades"].items() if grade == 2}
                self.assertTrue((essential & set(before["top10"])).issubset(set(after["top10"])))

    def test_reserved_queries_preserve_previously_recovered_targets(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("reserved_eval", ROOT / "scripts" / "evaluate_reserved_retrieval.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph_spec = importlib.util.spec_from_file_location("reserved_graph", SKILL / "scripts" / "knowledge_graph.py")
        graph_module = importlib.util.module_from_spec(graph_spec)
        graph_spec.loader.exec_module(graph_module)
        cases = json.loads((ROOT / "evals" / "competitive-w2-reserved.json").read_text(encoding="utf-8"))["cases"]
        baseline = json.loads((ROOT / "evals" / "competitive-w2-reserved-results.json").read_text(encoding="utf-8"))["results"]["w0"]["cases"]
        actual = module.evaluate(graph_module, cases)["cases"]
        self.assertEqual(len(cases), 12)
        self.assertEqual([item["id"] for item in actual], [item["id"] for item in baseline])
        for before, after in zip(baseline, actual):
            with self.subTest(case=before["id"]):
                essential = set(before["expected"])
                self.assertTrue((essential & set(before["top10"])).issubset(set(after["top10"])))

    def test_bulk_table_query_ranks_direct_grid_before_unmatched_notification(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        cases = json.loads((ROOT / "evals" / "graded-retrieval.json").read_text(encoding="utf-8"))["cases"]
        case = next(item for item in cases if item["id"] == "C02")
        result = module.search(module.load_graph(), query=case["query"], depth=2)
        top = [item["id"] for item in result["results"][:5]]
        self.assertIn("UXI-COMP-DATA", top)
        self.assertIn("UXI-PAT-DATA-GRID", top)
        self.assertNotIn("UXI-PAT-NOTIFICATION-INBOX", top)
        self.assertFalse(result["critical_contraindications"])
        self.assertFalse(result["conditional_guidance"])

    def test_short_generic_aliases_are_candidates_not_confident_seeds(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        for query in ("grid", "bulk actions"):
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=1)
                ids = {item["id"] for item in result["results"]}
                if query == "grid":
                    self.assertIn("UXI-PAT-DATA-GRID", ids)
                    self.assertIn("UXI-COMP-DATA", ids)
                    self.assertIn("UXI-PAT-CARDS", ids)
                else:
                    self.assertIn("UXI-PAT-INBOX", ids)
                    self.assertIn("UXI-COND-DESTRUCTIVE-ACTION", ids)
                    self.assertEqual(result["results"][0]["score"], 60)

    def test_contraindication_is_recovered_from_relevant_traversed_pattern(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        query = "UXI-INTENT-TRIAGE"
        self.assertLess(module.score(graph["nodes"]["UXI-PAT-INBOX"], query), 65)
        result = module.search(graph, query=query, depth=1)
        self.assertFalse(result["critical_contraindications"])
        self.assertTrue(result["conditional_guidance"])
        limited = module.search(graph, query=query, depth=1, max_results=1, types=["intent"])
        self.assertEqual([item["id"] for item in limited["results"]], ["UXI-INTENT-TRIAGE"])
        self.assertFalse(limited["critical_contraindications"])

    def test_conditional_contraindication_requires_destructive_or_recovery_evidence(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        positive_queries = (
            "Ao apagar mensagens em massa, permitir recuperação da ação",
            "Remove many messages at once and undo the action",
            "delete messages from the shared inbox",
        )
        for query in positive_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2, types=["component"], max_results=1)
                self.assertEqual([item["id"] for item in result["results"]], ["UXI-COMP-INBOX"])
                self.assertTrue(any(item["from"] == "UXI-PAT-INBOX" for item in result["critical_contraindications"]))
        negative_queries = (
            "inbox prioritize new messages",
            "triage incoming customer requests",
            "UXI-INTENT-TRIAGE",
            "bulk actions",
            "ações em massa",
            "delete a form field",
        )
        for query in negative_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                self.assertFalse(result["critical_contraindications"])
                if query in ("inbox prioritize new messages", "triage incoming customer requests", "UXI-INTENT-TRIAGE", "bulk actions", "ações em massa"):
                    self.assertTrue(result["conditional_guidance"])
                    self.assertEqual(result["conditional_guidance"][0]["condition_status"], "not_established_by_query")
                    self.assertIn("## Conditional guidance (condition not established)", module.markdown(result))
                else:
                    self.assertFalse(result["conditional_guidance"])
        unrelated_delete = module.search(graph, query="delete a form field", depth=2)
        self.assertFalse(unrelated_delete["critical_contraindications"])
        self.assertFalse(unrelated_delete["conditional_guidance"])

    def test_negation_scope_and_mixed_actions_keep_contraindication_uncertain(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        negated_queries = (
            "do not delete messages from the inbox",
            "don't delete messages from the inbox",
            "I do not want users to delete messages",
            "never allow users to permanently delete messages",
            "não apagar mensagens da caixa de entrada",
            "não permitir exclusão em massa",
            "delete messages only one at a time",
            "delete messages one by one",
            "excluir mensagens uma por vez",
        )
        for query in negated_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                self.assertFalse(result["critical_contraindications"])
                self.assertTrue(any(item["condition_status"] == "not_established_by_query" for item in result["conditional_guidance"]))
        folder = module.search(graph, query="delete the inbox folder", depth=2)
        self.assertFalse(folder["critical_contraindications"])
        self.assertFalse(folder["conditional_guidance"])
        for query in ("delete messages from inbox folder", "delete messages inside the inbox folder"):
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                self.assertTrue(any(item["from"] == "UXI-PAT-INBOX" for item in result["critical_contraindications"]))
        archived = module.search(graph, query="permanently archive inbox messages", depth=2)
        self.assertFalse(archived["critical_contraindications"])
        self.assertTrue(archived["conditional_guidance"])
        mixed = module.search(
            graph,
            query="In the shared inbox, mark messages as read because it is reversible, and permanently delete messages that must not be recovered.",
            depth=2,
        )
        warning = next(item for item in mixed["critical_contraindications"] if item["from"] == "UXI-PAT-INBOX")
        self.assertEqual(warning["condition_status"], "supported_by_query")
        self.assertIn("delete", warning["condition_evidence"])
        self.assertIn("other co-mentioned actions were not evaluated", warning["condition_scope_note"].lower())
        self.assertIn("Scope: ", module.markdown(mixed))

    def test_bounded_action_does_not_suppress_a_separate_destructive_action(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        supported_mixed_queries = (
            "delete messages one by one and permanently delete all inbox messages",
            "delete messages one by one; permanently delete all inbox messages",
        )
        for query in supported_mixed_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                warning = next(item for item in result["critical_contraindications"] if item["from"] == "UXI-PAT-INBOX")
                self.assertEqual(warning["condition_status"], "supported_by_query")
                self.assertIn("delete", warning["condition_evidence"])

        unrelated_actions = (
            "Do not delete inbox messages, but permanently delete the inbox folder",
            "Delete inbox messages one by one; permanently delete the user account",
            "delete messages one by one and remove the entire inbox",
        )
        for query in unrelated_actions:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                self.assertFalse(result["critical_contraindications"])
                self.assertTrue(any(item["condition_status"] == "not_established_by_query" for item in result["conditional_guidance"]))

        negated = module.search(
            graph,
            query="delete messages one by one and do not remove the entire inbox",
            depth=2,
        )
        self.assertFalse(negated["critical_contraindications"])
        self.assertTrue(any(item["condition_status"] == "not_established_by_query" for item in negated["conditional_guidance"]))

        mixed_negation = module.search(
            graph,
            query="do not delete individual messages but remove the entire inbox",
            depth=2,
        )
        self.assertFalse(mixed_negation["critical_contraindications"])
        self.assertTrue(any(item["condition_status"] == "not_established_by_query" for item in mixed_negation["conditional_guidance"]))

    def test_short_query_reports_lexical_ambiguity_without_changing_ranking(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        result = module.search(graph, query="grid", depth=1)
        self.assertEqual(result["results"][0]["id"], "UXI-COMP-DATA")
        self.assertGreaterEqual(len(result["ambiguous_candidates"]), 2)
        self.assertIn("UXI-COMP-DATA", {item["id"] for item in result["ambiguous_candidates"]})
        self.assertIn("UXI-PAT-DATA-GRID", {item["id"] for item in result["ambiguous_candidates"]})
        unique = module.search(graph, query="research", depth=1)
        self.assertFalse(unique["ambiguous_candidates"])

    def test_portuguese_bulk_message_deletion_surfaces_safety_with_filter(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="A pessoa precisa apagar mensagens em massa com recuperação da ação", types=["component"], max_results=1, depth=2)
        self.assertEqual([item["id"] for item in result["results"]], ["UXI-COMP-INBOX"])
        self.assertTrue(any(item["from"] == "UXI-PAT-INBOX" and item["type"] == "AVOID_WHEN" for item in result["critical_contraindications"]))
        english = module.search(module.load_graph(), query="Bulk delete messages with undo", types=["component"], max_results=1, depth=2)
        self.assertEqual([item["id"] for item in english["results"]], ["UXI-COMP-INBOX"])
        warning = next(item for item in english["critical_contraindications"] if item["from"] == "UXI-PAT-INBOX")
        self.assertEqual(warning["condition_status"], "supported_by_query")
        self.assertIn("delete", warning["condition_evidence"])
        self.assertIn("components/inbox-and-messaging.md", [item["path"] for item in english["recommended_references"]])

    def test_bulk_destructive_action_in_inbox_context_allows_implicit_object(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        positive_queries = (
            "triagem em lote inbox excluir em lote com segurança",
            "Inbox triage: safely delete in bulk",
            "triagem da caixa de entrada apagar vários de uma vez com recuperação",
        )
        for query in positive_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                warning = next(item for item in result["critical_contraindications"] if item["from"] == "UXI-PAT-INBOX")
                self.assertEqual(warning["condition_status"], "supported_by_query")
                self.assertTrue(set(warning["condition_evidence"]) & {"delete", "excluir", "apagar"})

        negative_queries = (
            "triagem inbox em lote, não excluir em lote",
            "inbox triage; delete records in bulk",
            "inbox bulk delete settings",
            "inbox bulk delete preferences",
            "inbox bulk delete contacts",
            "inbox bulk delete records",
            "inbox bulk delete data",
            "inbox triagem excluir configurações em lote",
            "inbox triagem excluir contatos em lote",
            "inbox triagem excluir registros em lote",
            "inbox triagem excluir dados em lote",
            "bulk delete the inbox folder",
            "bulk delete the user account from inbox settings",
        )
        for query in negative_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2)
                self.assertFalse(result["critical_contraindications"])
    def test_reference_recovery_includes_directly_matched_decisions_below_score_60(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        query = module.search(graph, query="table vs grid sortable selection for customers", depth=2, max_docs=4)
        self.assertIn("UXI-DEC-CARDS-TABLE", [item["id"] for item in query["results"]])
        self.assertIn("decisions/cards-vs-table.md", [item["path"] for item in query["recommended_references"]])
        self.assertNotIn("decisions/cards-vs-table.md", query["truncated_references"])
        navigation = module.search(module.load_graph(), query="menu navigation command palette", depth=2, max_docs=4)
        navigation_references = {item["path"] for item in navigation["recommended_references"]}
        self.assertTrue({"components/navigation-menus-and-command.md", "components/navigation-and-overlays.md", "decisions/search-vs-browse.md"}.issubset(navigation_references))
        self.assertNotIn("foundations/motion-design.md", navigation_references)
        negated = module.search(module.load_graph(), query="do not delete messages in bulk", depth=2, max_docs=8)
        self.assertNotIn("decisions/motion-or-stillness.md", [item["path"] for item in negated["recommended_references"]])
        without_undo = module.search(module.load_graph(), query="delete messages in bulk without undo", depth=2, max_docs=8)
        self.assertNotIn("decisions/autosave-save-undo.md", [item["path"] for item in without_undo["recommended_references"]])

    def test_search_explains_direct_and_traversed_match_evidence(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        direct = module.search(graph, query="bulk delete messages with undo", depth=2)
        inbox = next(item for item in direct["results"] if item["id"] == "UXI-COMP-INBOX")
        self.assertEqual(inbox["match_evidence"]["retrieval_basis"], "direct_match")
        self.assertTrue(inbox["match_evidence"]["alias_matches"])
        self.assertEqual(inbox["match_evidence"]["interpretation"], "lexical_matches_only")
        self.assertNotIn("affirmed_terms", inbox["match_evidence"])
        self.assertNotIn("negated_terms", inbox["match_evidence"])
        self.assertIn("Query evidence (direct_match; lexical matches only)", module.markdown(direct))
        negative_queries = (
            "Don't delete or remove messages in bulk",
            "Don’t delete or remove messages in bulk",
            "Do not delete or remove messages in bulk",
            "not only do not delete messages in bulk",
            "do not delete messages, remove records in bulk",
            "Não apagar nem remover mensagens em massa",
        )
        for query in negative_queries:
            with self.subTest(query=query):
                result = module.search(graph, query=query, depth=2, max_docs=8)
                self.assertNotIn("decisions/motion-or-stillness.md", [item["path"] for item in result["recommended_references"]])
        legacy_terms = module.search(graph, query="don't delete messages in bulk", depth=2)
        legacy_inbox = next(item for item in legacy_terms["results"] if item["id"] == "UXI-COMP-INBOX")
        self.assertTrue({"delete", "messages", "bulk"}.issubset(set(legacy_inbox["matched_terms"])))
        explicit = module.search(graph, concept="UXI-COMP-INBOX", depth=1)
        self.assertEqual(next(item for item in explicit["results"] if item["id"] == "UXI-COMP-INBOX")["match_evidence"]["retrieval_basis"], "explicit_seed")
        explicit_intent = module.search(graph, intent="triage", depth=1)
        self.assertTrue(all(item["match_evidence"]["retrieval_basis"] == "explicit_seed" for item in explicit_intent["results"] if item["depth"] == 0))
        self.assertTrue(all(item["match_evidence"]["retrieval_basis"] == "graph_traversal" for item in explicit_intent["results"] if item["depth"] > 0))
        traversed = next(item for item in direct["results"] if item["id"] == "UXI-INTENT-TRIAGE")
        self.assertEqual(traversed["match_evidence"]["retrieval_basis"], "graph_traversal")
        reached = module.search(graph, query="stale search results race pagination", depth=2)
        problem = next(item for item in reached["results"] if item["id"] == "UXI-PROB-STALE-SEARCH")
        self.assertIn(problem["match_evidence"]["retrieval_basis"], {"direct_match", "graph_traversal"})

    def test_research_query_does_not_promote_unrelated_stale_search(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        result = module.search(graph, query="teste de usabilidade moderado para entender abandono de clientes", depth=2)
        self.assertEqual(result["results"][0]["id"], "UXI-FND-RESEARCH")
        self.assertTrue(all(item["score"] > 0 for item in result["results"]))
        unrelated = module.search(graph, query="busca de pedidos com filtros e resultados paginados", depth=2)
        self.assertNotIn("UXI-PROB-STALE-SEARCH", [item["id"] for item in unrelated["results"][:5]])

    def test_dot_visualization_marks_symmetric_relation_bidirectional(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        graph["relation_types"]["TEST_SYMMETRIC"] = {"direction": "symmetric"}
        graph["edges"].append({"from": "UXI-PAT-DATA-TABLE", "to": "UXI-PAT-DATA-GRID", "type": "TEST_SYMMETRIC", "context": "test", "source_ids": [], "generated": False})
        module.view = lambda *args, **kwargs: (["UXI-PAT-DATA-TABLE", "UXI-PAT-DATA-GRID"], [graph["edges"][-1]])
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temporary, patch.object(sys, "argv", ["knowledge_graph.py", "visualize", "--format", "dot"]):
            output = Path(temporary) / "graph.dot"
            with patch.object(module, "load_graph", return_value=graph), patch.object(sys, "argv", ["knowledge_graph.py", "visualize", "--format", "dot", "--output", str(output)]):
                self.assertEqual(module.main(), 0)
            self.assertIn("dir=both", output.read_text(encoding="utf-8"))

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

    def test_reference_status_distinguishes_budget_and_candidate_omissions(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="inbox triage bulk actions undo", depth=2, budget_chars=1000)
        statuses = {item["status"] for item in result["reference_status"]}
        self.assertTrue({"truncated_by_budget", "omitted_by_budget"} & statuses)
        self.assertIn("truncated_by_budget", module.markdown(result))

    def test_reference_cap_is_reported_as_omission_not_truncation(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.search(module.load_graph(), query="animação de saída modal foco", depth=2, max_docs=1)
        statuses = {item["status"] for item in result["reference_status"]}
        self.assertIn("omitted_by_max_docs", statuses)

    def test_graph_diagnostics_report_alias_ambiguity_and_coverage_gaps(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.diagnose(module.load_graph())
        self.assertTrue(any(issue["kind"] == "ambiguous_alias" for issue in result["issues"]))
        self.assertTrue(result["coverage_gaps"])

    def test_search_returns_all_ranked_candidates_and_exposes_ambiguity(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        query = module.search(graph, query="triage", depth=1)
        result_ids = {item["id"] for item in query["results"]}
        self.assertIn("UXI-COMP-INBOX", result_ids)
        self.assertIn("UXI-INTENT-TRIAGE", result_ids)
        self.assertEqual({item["id"] for item in query["ambiguous_candidates"]}, {"UXI-COMP-INBOX", "UXI-INTENT-TRIAGE"})
        constrained = module.search(graph, query="triage", depth=1, types=["component"], max_results=1)
        self.assertEqual([item["id"] for item in constrained["results"]], ["UXI-COMP-INBOX"])
        self.assertEqual({item["id"] for item in constrained["ambiguous_candidates"]}, {"UXI-COMP-INBOX", "UXI-INTENT-TRIAGE"})

    def test_search_does_not_match_only_generic_or_unknown_tokens(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        result = module.search(graph, query="no-such-ux-concept", depth=2)
        self.assertEqual(result["results"], [])
        self.assertIn("no evidence", result["notes"][0].lower())

    def test_symmetric_relation_paths_are_reversible_and_explained(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        graph["relation_types"]["TEST_SYMMETRIC"] = {"direction": "symmetric"}
        graph["edges"].append({"from": "UXI-PAT-DATA-TABLE", "to": "UXI-PAT-DATA-GRID", "type": "TEST_SYMMETRIC", "context": "A test-only symmetric relation.", "source_ids": ["SRC-016"], "generated": False, "origin": "curated"})
        result = module.path_query(graph, "UXI-PAT-DATA-GRID", "UXI-PAT-DATA-TABLE")
        self.assertEqual(result["status"], "ok")
        step = result["topologically_shortest"][0]
        self.assertTrue(step["against_direction"])
        self.assertEqual(step["traversed_from"], "UXI-PAT-DATA-GRID")
        self.assertEqual(step["from"], "UXI-PAT-DATA-TABLE")

    def test_section_returns_stable_id_and_accepts_it_for_repeat_read(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        graph = module.load_graph()
        first = module.section(graph, "UXI-PAT-DATA-GRID", requested_heading="Data-grid behavior")
        second = module.section(graph, "UXI-PAT-DATA-GRID", requested_heading=first["section_id"])
        self.assertEqual(first["status"], "ok")
        self.assertEqual(first["section_id"], second["section_id"])
        self.assertEqual(first["text"], second["text"])

    def test_rendered_review_workflow_section_is_retrievable_and_bounded(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.section(module.load_graph(), "UXI-WF-REVIEW", requested_heading="Rendered verification when available", max_chars=3000)
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["heading"], "Rendered verification when available")
        self.assertIn("NOT TESTED", result["text"])
        self.assertLessEqual(len(result["text"]), 3000)

    def test_graph_health_reports_coverage_as_missing_documentation_not_safety_proof(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("knowledge_graph", SKILL / "scripts" / "knowledge_graph.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.diagnose(module.load_graph())
        by_kind = {item["kind"]: item for item in result["coverage_gaps"]}
        self.assertIn("no_contraindication_documented", by_kind)
        self.assertIn("not that the pattern is safe", by_kind["no_contraindication_documented"]["why"])
        self.assertEqual(result["generated_artifacts_stale"], [])


if __name__ == "__main__":
    unittest.main()
