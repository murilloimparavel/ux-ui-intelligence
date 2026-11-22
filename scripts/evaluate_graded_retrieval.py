#!/usr/bin/env python3
"""Evaluate independently graded, incomplete relevance judgments without treating unjudged as irrelevant."""
import argparse
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'ux-ui-intelligence'


def evaluate(module, cases, taxonomy):
    graph = module.load_graph(taxonomy)
    output = []
    for case in cases:
        result = module.search(graph, query=case['query'], depth=2, max_results=10)
        ids = [item['id'] for item in result['results']]
        grades = case['grades']
        essential = {key for key, value in grades.items() if value == 2}
        judged = [(i, grades[item]) for i, item in enumerate(ids[:5]) if item in grades]
        dcg = sum((2 ** grade - 1) / math.log2(i + 2) for i, grade in judged)
        ideal = sorted((grade for grade in grades.values() if grade > 0), reverse=True)[:5]
        idcg = sum((2 ** grade - 1) / math.log2(i + 2) for i, grade in enumerate(ideal))
        output.append({'id': case['id'], 'split': case['split'], 'query': case['query'],
                       'top10': ids, 'judged_top5': len(judged),
                       'unjudged_top5': sum(item not in grades for item in ids[:5]),
                       'known_irrelevant_top5': sum(grade == 0 for _, grade in judged),
                       'ndcg_at_5_judged_proxy': round(dcg / idcg, 4) if idcg else None,
                       'essential_recall_at_10': round(len(essential & set(ids)) / len(essential), 4) if essential else None,
                       'missing_essential': sorted(essential - set(ids))})
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--module', type=Path, default=SKILL / 'scripts' / 'knowledge_graph.py')
    parser.add_argument('--cases', type=Path, default=ROOT / 'evals' / 'graded-retrieval.json')
    parser.add_argument('--taxonomy', type=Path, default=SKILL / 'references' / 'taxonomy.json')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    data = json.loads(args.cases.read_text())
    spec = importlib.util.spec_from_file_location('graded_graph', args.module)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.HERE = SKILL
    results = evaluate(module, data['cases'], args.taxonomy)
    summary = {}
    for split in ('development', 'holdout'):
        items = [x for x in results if x['split'] == split]
        summary[split] = {'cases': len(items), 'mean_ndcg_judged_proxy': round(sum(x['ndcg_at_5_judged_proxy'] for x in items if x['ndcg_at_5_judged_proxy'] is not None) / max(1, sum(x['ndcg_at_5_judged_proxy'] is not None for x in items)), 4),
                          'mean_essential_recall_at_10': round(sum(x['essential_recall_at_10'] for x in items if x['essential_recall_at_10'] is not None) / max(1, sum(x['essential_recall_at_10'] is not None for x in items)), 4),
                          'known_irrelevant_top5': sum(x['known_irrelevant_top5'] for x in items), 'unjudged_top5': sum(x['unjudged_top5'] for x in items)}
    payload = {'method': 'Incomplete judgments: nDCG proxy assigns zero gain to unjudged for calculation, without labeling them irrelevant; an incomplete ideal means this is not a bound or population estimate. Essential recall covers explicitly judged grade-2 IDs only. Results are not user outcomes.', 'summary': summary, 'cases': results}
    text = json.dumps(payload, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(text)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
