#!/usr/bin/env python3
"""Validate structure and metadata for the cross-agent UX/UI skill bundle."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_PATTERN = re.compile(r"^\s*(```|~~~)", re.MULTILINE)
PLACEHOLDER_PATTERN = re.compile(r"(?im)^\s*(TODO|TBD|FIXME|PLACEHOLDER)\b")
SOURCE_ID_PATTERN = re.compile(r"`(SRC-\d{3})`\s*\|")


def validate(root: Path) -> list[str]:
    root = root.resolve()
    skill_dir = root / "skills" / "ux-ui-intelligence"
    skill_file = skill_dir / "SKILL.md"
    references = skill_dir / "references"
    index_file = references / "INDEX.md"
    taxonomy_file = references / "taxonomy.json"
    sources_file = root / "SOURCES.md"
    errors: list[str] = []

    required_files = [
        root / "README.md",
        root / "LICENSE",
        sources_file,
        root / "evals" / "activation-and-quality.md",
        skill_file,
        index_file,
        taxonomy_file,
    ]
    for path in required_files:
        if not path.is_file():
            errors.append(f"Missing required file: {path.relative_to(root)}")
    if not skill_file.is_file():
        return errors

    content = skill_file.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if frontmatter is None:
        errors.append("SKILL.md must start with a YAML frontmatter block")
        return errors

    fields = frontmatter.group(1)
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fields, re.MULTILINE)
    description_match = re.search(r"^description:\s*(.+?)\s*$", fields, re.MULTILINE)
    if name_match is None:
        errors.append("Frontmatter must contain a lowercase hyphenated name")
    elif name_match.group(1) != skill_dir.name:
        errors.append("Frontmatter name must match the skill directory name")
    if description_match is None or not (20 <= len(description_match.group(1)) <= 1024):
        errors.append("Frontmatter description must contain 20 to 1024 characters")

    markdown_files = [
        path
        for path in root.rglob("*.md")
        if ".git" not in path.parts and "audit" not in path.relative_to(root).parts
    ]
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        fences = FENCE_PATTERN.findall(text)
        if len(fences) % 2:
            errors.append(f"Unbalanced code fence: {path.relative_to(root)}")
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            local_path = target.split("#", 1)[0]
            if not local_path:
                continue
            resolved = (path.parent / local_path).resolve()
            if not resolved.is_file():
                errors.append(f"Broken local link in {path.relative_to(root)}: {target}")
        if path != root / "evals" / "activation-and-quality.md" and PLACEHOLDER_PATTERN.search(text):
            errors.append(f"Unfinished placeholder found: {path.relative_to(root)}")

    if not index_file.is_file() or not taxonomy_file.is_file() or not sources_file.is_file():
        return errors

    reference_files = {path.resolve() for path in references.rglob("*.md")}
    if not reference_files:
        errors.append("The skill should contain at least one reference")
        return errors
    index_text = index_file.read_text(encoding="utf-8")
    indexed_files = {
        (index_file.parent / match.group(1).split("#", 1)[0]).resolve()
        for match in LINK_PATTERN.finditer(index_text)
        if not match.group(1).startswith(("https://", "http://", "mailto:", "#"))
    }
    for path in sorted(reference_files - {index_file.resolve()} - indexed_files):
        errors.append(f"Reference is not directly indexed: {path.relative_to(root)}")

    try:
        taxonomy = json.loads(taxonomy_file.read_text(encoding="utf-8"))
        concepts = taxonomy["concepts"]
        if not isinstance(concepts, list):
            raise TypeError("concepts must be an array")
        domains = taxonomy["domains"]
        if not isinstance(domains, list):
            raise TypeError("domains must be an array")
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        errors.append(f"Invalid taxonomy.json: {error}")
        return errors

    domain_ids = [domain.get("id") for domain in domains if isinstance(domain, dict)]
    if len(domain_ids) != len(set(domain_ids)):
        errors.append("Duplicate taxonomy domain ID")
    for domain in domains:
        if not isinstance(domain, dict) or not isinstance(domain.get("owner_refs"), list):
            errors.append("Every taxonomy domain must define owner_refs")
            continue
        for owner_ref in domain["owner_refs"]:
            owner_path = references / owner_ref
            if not owner_path.exists():
                errors.append(f"Missing domain owner: {owner_ref}")

    ids: list[str] = []
    alias_owners: dict[str, str] = {}
    for concept in concepts:
        if not isinstance(concept, dict):
            errors.append("Taxonomy concepts must be objects")
            continue
        concept_id = concept.get("id")
        if not isinstance(concept_id, str) or re.fullmatch(r"UXI-(FND|COMP|DEC|WF|PAT)-[A-Z0-9-]+", concept_id) is None:
            errors.append(f"Invalid taxonomy concept ID: {concept_id}")
            continue
        ids.append(concept_id)
        owner = concept.get("owner")
        owner_path = references / owner if isinstance(owner, str) else None
        if owner_path is None or not owner_path.is_file():
            errors.append(f"Missing owner file for {concept_id}: {owner}")
        elif owner_path.resolve() not in indexed_files:
            errors.append(f"Owner file is not indexed for {concept_id}: {owner}")
        if concept.get("type") not in {"foundation", "component", "decision", "workflow", "pattern"}:
            errors.append(f"Invalid type for {concept_id}")
        if concept.get("status") not in {"active", "deprecated", "draft"}:
            errors.append(f"Invalid status for {concept_id}")
        for field in (
            "title",
            "aliases",
            "related_ids",
            "source_ids",
            "reviewed",
            "domain",
            "canonical_ref",
            "definition",
            "evidence_level",
        ):
            if field not in concept:
                errors.append(f"Missing {field} for {concept_id}")
        if concept.get("canonical_ref") != owner:
            errors.append(f"Canonical reference must match owner for {concept_id}")
        if concept.get("domain") not in set(domain_ids):
            errors.append(f"Unknown domain for {concept_id}: {concept.get('domain')}")
        if concept.get("evidence_level") not in {
            "standard",
            "practice",
            "mixed",
            "primary-research",
            "standard+practice",
            "practice+primary-research",
        }:
            errors.append(f"Invalid evidence level for {concept_id}")
        if (
            not isinstance(concept.get("aliases"), list)
            or not all(isinstance(alias, str) for alias in concept["aliases"])
            or len(concept["aliases"]) != len(set(concept["aliases"]))
        ):
            errors.append(f"Aliases must be a unique array for {concept_id}")
        elif isinstance(concept_id, str):
            for alias in concept["aliases"]:
                normalized_alias = alias.strip().casefold()
                previous_owner = alias_owners.get(normalized_alias)
                if previous_owner is not None and previous_owner != concept_id:
                    errors.append(
                        f"Duplicate taxonomy alias '{alias}' in {previous_owner} and {concept_id}"
                    )
                alias_owners[normalized_alias] = concept_id
        if concept.get("reviewed") != taxonomy.get("reviewed"):
            errors.append(f"Review date mismatch for {concept_id}")

    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    for duplicate in duplicates:
        errors.append(f"Duplicate taxonomy concept ID: {duplicate}")
    known_ids = set(ids)
    titles = [concept.get("title", "").strip().casefold() for concept in concepts if isinstance(concept, dict)]
    if len(titles) != len(set(titles)):
        errors.append("Duplicate canonical taxonomy title")
    for concept in concepts:
        if not isinstance(concept, dict):
            continue
        for related_id in concept.get("related_ids", []):
            if related_id not in known_ids:
                errors.append(f"Unknown related ID for {concept.get('id')}: {related_id}")

    registered_source_ids = SOURCE_ID_PATTERN.findall(sources_file.read_text(encoding="utf-8"))
    source_ids = set(registered_source_ids)
    for duplicate in sorted({item for item in registered_source_ids if registered_source_ids.count(item) > 1}):
        errors.append(f"Duplicate source ID: {duplicate}")
    for concept in concepts:
        if not isinstance(concept, dict):
            continue
        for source_id in concept.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"Unknown source ID for {concept.get('id')}: {source_id}")

    # Versioned graph schema checks. Legacy related_ids remain navigation metadata,
    # not typed edges, until each relationship is explicitly authored and reviewed.
    try:
        if taxonomy.get("schema_version") != 2 or taxonomy.get("graph_schema_version") != 1:
            errors.append("Taxonomy must use schema_version 2 and graph_schema_version 1")
        baseline_path = root / "tests" / "fixtures" / "taxonomy-v1-concept-ids.json"
        baseline_ids = set(json.loads(baseline_path.read_text(encoding="utf-8")))
        missing_baseline = sorted(baseline_ids - known_ids)
        if missing_baseline:
            errors.append(f"Legacy taxonomy IDs removed: {', '.join(missing_baseline)}")
        graph_nodes = taxonomy.get("graph_nodes", [])
        graph_ids = [node.get("id") for node in graph_nodes]
        if len(graph_ids) != len(set(graph_ids)) or set(graph_ids) & known_ids:
            errors.append("Graph node IDs must be unique and distinct from taxonomy concept IDs")
        relation_types = {item.get("type"): item for item in taxonomy.get("graph_relation_types", [])}
        if len(relation_types) != len(taxonomy.get("graph_relation_types", [])):
            errors.append("Duplicate graph relation type")
        node_types = {**{item["id"]: item.get("type") for item in concepts}, **{node.get("id"): node.get("type") for node in graph_nodes}}
        graph_ids_set = set(node_types)
        catalog = taxonomy.get("source_catalog", [])
        catalog_ids = [item.get("id") for item in catalog]
        if len(catalog_ids) != len(set(catalog_ids)) or set(catalog_ids) != source_ids:
            errors.append("source_catalog must contain every registered source exactly once")
        for node in graph_nodes:
            if not re.fullmatch(r"UXI-(PRIN|TECH|PROB|COND|STATE|INTENT)-[A-Z0-9-]+", str(node.get("id", ""))):
                errors.append(f"Invalid graph node ID: {node.get('id')}")
            if node.get("type") not in {"principle", "technique", "problem", "condition", "state", "intent"}:
                errors.append(f"Invalid graph node type: {node.get('id')}")
            if node.get("domain") not in set(domain_ids):
                errors.append(f"Unknown graph node domain: {node.get('id')}")
            ref = node.get("canonical_ref")
            if not isinstance(ref, str) or not (references / ref).is_file() or (references / ref).resolve() not in indexed_files:
                errors.append(f"Unresolvable or unindexed canonical_ref for {node.get('id')}: {ref}")
            for source_id in node.get("source_ids", []):
                if source_id not in source_ids:
                    errors.append(f"Unknown graph node source ID for {node.get('id')}: {source_id}")
        seen_edges = set()
        for edge in taxonomy.get("graph_edges", []):
            source, target, relation = edge.get("from"), edge.get("to"), edge.get("type")
            key = (source, target, relation)
            if key in seen_edges:
                errors.append(f"Duplicate graph edge: {key}")
            seen_edges.add(key)
            if source not in graph_ids_set or target not in graph_ids_set:
                errors.append(f"Graph edge references unknown node: {key}")
            definition = relation_types.get(relation)
            if definition is None:
                errors.append(f"Unknown graph relation type: {relation}")
                continue
            if not isinstance(edge.get("context"), str) or not edge["context"].strip():
                errors.append(f"Graph edge requires context: {key}")
            if edge.get("origin") not in {"explicit", "curated", "inferred", "ambiguous"}:
                errors.append(f"Graph edge requires a valid provenance origin: {key}")
            if edge.get("editorial_status") not in {"draft", "reviewed", "deprecated"}:
                errors.append(f"Graph edge requires an editorial review status: {key}")
            if edge.get("reviewed") != taxonomy.get("reviewed"):
                errors.append(f"Graph edge review date must match taxonomy review date: {key}")
            if definition.get("requires_source") and (not edge.get("source_ids") or any(sid not in source_ids for sid in edge.get("source_ids", []))):
                errors.append(f"Graph edge requires registered evidence source: {key}")
            if source in node_types and definition.get("from_types") != ["*"] and node_types[source] not in definition.get("from_types", []):
                errors.append(f"Invalid source type for graph relation {relation}: {source}")
            if target in node_types and definition.get("to_types") != ["*"] and node_types[target] not in definition.get("to_types", []):
                errors.append(f"Invalid target type for graph relation {relation}: {target}")
        if not graph_nodes or not taxonomy.get("graph_edges"):
            errors.append("Knowledge graph requires explicit graph nodes and authored edges")
        graph_script = skill_dir / "scripts" / "knowledge_graph.py"
        if not graph_script.is_file():
            errors.append("Missing local graph retrieval script")
        else:
            import subprocess
            result = subprocess.run([sys.executable, str(graph_script), "build", "--check"], capture_output=True, text=True, check=False)
            if result.returncode:
                errors.append("Generated graph artifacts are stale: " + (result.stdout + result.stderr).strip())
    except (json.JSONDecodeError, KeyError, TypeError, OSError) as error:
        errors.append(f"Invalid graph metadata: {error}")

    evals = (root / "evals" / "activation-and-quality.md")
    if evals.is_file():
        eval_text = evals.read_text(encoding="utf-8")
        eval_ids = re.findall(r"\| (EVAL-\d{2}) \|", eval_text)
        for duplicate in sorted({item for item in eval_ids if eval_ids.count(item) > 1}):
            errors.append(f"Duplicate evaluation ID: {duplicate}")
        if len(eval_ids) < 15:
            errors.append(f"Expected at least 15 positive evaluation cases, found {len(eval_ids)}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"Validation failed with {len(errors)} issue(s).")
        return 1
    print("Skill bundle structure, routes, taxonomy, sources, and frontmatter are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
