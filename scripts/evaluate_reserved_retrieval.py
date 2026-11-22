#!/usr/bin/env python3
"""Evaluate a frozen sparse retrieval set; unlisted items are not necessarily irrelevant."""
import argparse
import importlib.util
import json
import statistics
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'ux-ui-intelligence'


def evaluate(module, cases):
    graph = module.load_graph(SKILL / 'references' / 'taxonomy.json')
    rows = []
    for case in cases:
        start = time.perf_counter()
        result = module.search(graph, query=case['query'], depth=2, max_results=10, max_docs=4)
        latency = (time.perf_counter() - start) * 1000
        found = [item['id'] for item in result['results']]
        expected = set(case['expected_concepts'])
        references = [item['path'] for item in result['recommended_references']]
        expected_refs = set(case['expected_references'])
        hits = expected & set(found[:5])
        rows.append({'id': case['id'], 'query': case['query'], 'top5': found[:5], 'top10': found,
                     'expected': sorted(expected), 'precision5': len(hits) / max(1, min(5, len(found))),
                     'recall5': len(hits) / len(expected), 'recall10': len(expected & set(found)) / len(expected),
                     'missing': sorted(expected - set(found)), 'expected_refs': sorted(expected_refs),
                     'refs': references, 'extra_refs': len(set(references) - expected_refs),
                     'words': sum(item['reading_cost_words'] for item in result['recommended_references']),
                     'truncated': result['truncated_references'], 'critical': result['critical_contraindications'],
                     'ambiguous': result['ambiguous_candidates'], 'latency_ms': round(latency, 3)})
    summary = {'precision5': round(statistics.mean(x['precision5'] for x in rows), 3),
               'recall5': round(statistics.mean(x['recall5'] for x in rows), 3),
               'recall10': round(statistics.mean(x['recall10'] for x in rows), 3),
               'mean_extra_refs': round(statistics.mean(x['extra_refs'] for x in rows), 3),
               'mean_words': round(statistics.mean(x['words'] for x in rows)),
               'median_latency_ms': round(statistics.median(x['latency_ms'] for x in rows), 3),
               'missing_ids': sum(len(x['missing']) for x in rows)}
    return {'method': 'Frozen sparse targets. Unlisted concepts are not necessarily irrelevant. Timing excludes graph load; no user outcomes.', 'summary': summary, 'cases': rows}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cases', type=Path, default=ROOT / 'evals' / 'competitive-w2-reserved.json')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    cases = json.loads(args.cases.read_text(encoding='utf-8'))['cases']
    spec = importlib.util.spec_from_file_location('reserved_graph', SKILL / 'scripts' / 'knowledge_graph.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = evaluate(module, cases)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result['summary'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
