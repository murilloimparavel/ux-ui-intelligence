#!/usr/bin/env python3
"""Reproduce curated UX/UI graph-retrieval evaluations using stdlib only."""
from __future__ import annotations
import importlib.util
import json
import platform
import statistics
import time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'skills'/'ux-ui-intelligence'/'scripts'/'knowledge_graph.py'
CASES=ROOT/'evals'/'graphify-evolution.json'
LEGACY_CASES=ROOT/'evals'/'graph-retrieval.json'
BASELINE=ROOT/'evals'/'graphify-evolution-baseline.json'
OUTPUT=ROOT/'evals'/'graphify-evolution-results.json'
def load_module():
 spec=importlib.util.spec_from_file_location('ux_ui_knowledge_graph',SCRIPT)
 if spec is None or spec.loader is None:raise RuntimeError(f'Cannot load {SCRIPT}')
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
def evaluate_case(module,graph,case):
 operation=case['operation']; timings=[]; depth=case.get('depth',2); max_results=case.get('max_results',10)
 if operation=='search' or operation=='ambiguous_search':
  for _ in range(2):
   started=time.perf_counter();result=module.search(graph,query=case['query'],depth=depth,max_results=max_results,max_docs=4);timings.append((time.perf_counter()-started)*1000)
  stable=json.dumps(result,ensure_ascii=False,sort_keys=True)==json.dumps(module.search(graph,query=case['query'],depth=depth,max_results=max_results,max_docs=4),ensure_ascii=False,sort_keys=True)
  found=[item['id'] for item in result['results']];refs=[item['path'] for item in result['recommended_references']]
  if operation=='ambiguous_search':
   expected=set(case['expected_candidates']);observed={item['id'] for item in result.get('ambiguous_candidates',[])}
   return {'id':case['id'],'operation':operation,'query':case['query'],'expected_candidates':sorted(expected),'observed_candidates':sorted(observed),'candidate_recall':round(len(expected&observed)/max(1,len(expected)),3),'deterministic':stable,'latency_ms':round(statistics.median(timings),3),'status':'pass' if expected<=observed else 'fail'}
  expected=set(case['expected_concepts']);hit=expected&set(found[:5]);p=len(hit)/max(1,min(5,len(found)));r=len(hit)/len(expected) if expected else (1.0 if not found else 0.0);expected_refs=set(case.get('expected_references',[]));contra=bool(result.get('critical_contraindications'))
  return {'id':case['id'],'operation':operation,'query':case['query'],'expected_concepts':sorted(expected),'retrieved_top_10':found,'precision_at_5':round(p,3),'recall_at_5':round(r,3),'expected_references':sorted(expected_refs),'retrieved_references':refs,'extra_documents':len(set(refs)-expected_refs),'reading_cost_words':sum(item.get('reading_cost_words') or 0 for item in result['recommended_references']),'expected_contraindication':case.get('expect_contraindication',False),'contraindication_retrieved':contra,'no_match_expected':case.get('expect_no_match',False),'no_match_observed':not found,'deterministic':stable,'latency_ms':round(statistics.median(timings),3),'truncated_references':result.get('truncated_references',[]),'status':'pass' if expected<=set(found[:10]) and (not case.get('expect_no_match') or not found) and (not case.get('expect_contraindication') or contra) else 'fail'}
 if operation=='path':
  started=time.perf_counter();result=module.path_query(graph,case['source'],case['target']);elapsed=(time.perf_counter()-started)*1000;types=[step['type'] for step in result.get('topologically_shortest',[])]
  good=result['status']==case['expected_status'] and (not case.get('expected_path_types') or types==case['expected_path_types'])
  return {'id':case['id'],'operation':operation,'source':case['source'],'target':case['target'],'status_observed':result['status'],'shortest_path_types':types,'path':result.get('topologically_shortest',[]),'expected_status':case['expected_status'],'deterministic':result==module.path_query(graph,case['source'],case['target']),'latency_ms':round(elapsed,3),'status':'pass' if good else 'fail'}
 if operation=='section':
  started=time.perf_counter();result=module.section(graph,case['concept'],max_chars=case.get('max_chars',1200),requested_heading=case['heading']);elapsed=(time.perf_counter()-started)*1000
  good=result['status']=='ok' and result['heading']==case['expected_heading'] and len(result['text'])<=case.get('max_chars',1200)
  return {'id':case['id'],'operation':operation,'concept':case['concept'],'section_id':result.get('section_id'),'path':result.get('path'),'heading_observed':result.get('heading'),'expected_heading':case['expected_heading'],'line_location':[result.get('start_line'),result.get('end_line')],'text_chars':len(result.get('text','')),'truncated':result.get('truncated'),'deterministic':result==module.section(graph,case['concept'],max_chars=case.get('max_chars',1200),requested_heading=case['heading']),'latency_ms':round(elapsed,3),'status':'pass' if good else 'fail'}
 raise ValueError(f'Unknown operation: {operation}')
def main():
 module=load_module();graph=module.load_graph();data=json.loads(CASES.read_text(encoding='utf-8'));cases=[evaluate_case(module,graph,item) for item in data['cases']]
 legacy_data=json.loads(LEGACY_CASES.read_text(encoding='utf-8'))
 legacy_cases=[evaluate_case(module,graph,{**item,'operation':'search','depth':1,'max_results':5}) for item in legacy_data['cases']]
 searches=[item for item in cases if item['operation']=='search'];expected_total=sum(len(item['expected_concepts']) for item in searches);retrieved_total=sum(len(set(item['expected_concepts'])&set(item['retrieved_top_10'][:5])) for item in searches);precision_values=[item['precision_at_5'] for item in searches];recall_values=[item['recall_at_5'] for item in searches]
 previous=json.loads(BASELINE.read_text(encoding='utf-8'))
 legacy_searches=legacy_cases
 legacy_expected_total=sum(len(item['expected_concepts']) for item in legacy_searches)
 legacy_hits=sum(len(set(item['expected_concepts'])&set(item['retrieved_top_10'][:5])) for item in legacy_searches)
 old_cases={item['id']:item for item in previous['cases']}
 same_query_comparison=[]
 for item in legacy_searches:
  before=old_cases.get(item['id'],{})
  same_query_comparison.append({'id':item['id'],'query':item['query'],'previous_precision':before.get('concept_precision'),'current_precision_at_5':item['precision_at_5'],'previous_recall':before.get('concept_recall'),'current_recall_at_5':item['recall_at_5'],'previous_extra_references':before.get('extra_reference_count'),'current_extra_references':item['extra_documents'],'current_references':item['retrieved_references'],'status':item['status']})
 comparison={'method':'The same ten authored queries and expected concept/reference sets are re-run against the current implementation. The previous values are the saved executed results from the published pre-evolution tool. Precision/recall use the top five concepts in both snapshots; reference counts use each snapshot’s recorded recommended references. These authored rubrics are not user outcomes.','cases':same_query_comparison,'previous_macro_precision_at_5':previous['metrics']['macro_concept_precision'],'current_macro_precision_at_5':round(statistics.mean(x['precision_at_5'] for x in legacy_searches),3),'previous_macro_recall_at_5':round(statistics.mean(x['concept_recall'] for x in previous['cases']),3),'current_macro_recall_at_5':round(statistics.mean(x['recall_at_5'] for x in legacy_searches),3),'previous_mean_extra_references':previous['metrics']['mean_extra_references'],'current_mean_extra_references':round(statistics.mean(x['extra_documents'] for x in legacy_searches),2),'all_cases_contract_pass':all(x['status']=='pass' for x in legacy_searches)}
 report={'method':'Executed current in-process operations twice where appropriate. Search latency excludes graph loading and interpreter startup. Curated targets are not user outcome ground truth. Previous-evolution metrics are descriptive and its expected-set rubric must be consulted before comparison.','runtime':{'python':platform.python_version(),'dependencies':'standard library only','node_count':len(graph['nodes']),'edge_count':len(graph['edges'])},'current':{'cases':cases,'all_contracts_pass':all(item['status']=='pass' for item in cases),'macro_precision_at_5':round(statistics.mean(precision_values),3) if precision_values else 0,'micro_recall_at_5':round(retrieved_total/max(1,expected_total),3),'contraindication_recall':round(sum(item['contraindication_retrieved'] for item in searches if item.get('expected_contraindication'))/max(1,sum(bool(item.get('expected_contraindication')) for item in searches)),3),'ambiguous_candidate_recall':round(statistics.mean(item['candidate_recall'] for item in cases if item['operation']=='ambiguous_search'),3) if any(item['operation']=='ambiguous_search' for item in cases) else None,'mean_extra_documents':round(statistics.mean(item['extra_documents'] for item in searches),2) if searches else 0,'median_latency_ms':round(statistics.median(item['latency_ms'] for item in cases),3) if cases else 0,'deterministic_cases':sum(bool(item['deterministic']) for item in cases),'case_count':len(cases)},'same_query_set_comparison':comparison,'same_query_set_executed_results':legacy_cases,'previous_evolution_baseline':previous}
 OUTPUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in report['current'].items() if k!='cases'},ensure_ascii=False,indent=2))
 for item in cases:print(item['id'],item['status'],item.get('precision_at_5'),item.get('recall_at_5'),item.get('contraindication_retrieved'),item.get('latency_ms'))
 print('Same-query-set comparison:',json.dumps({k:v for k,v in comparison.items() if k!='cases'},ensure_ascii=False))
 for item in same_query_comparison:print(item['id'],'before/after',item['previous_precision'],item['current_precision_at_5'],item['previous_recall'],item['current_recall_at_5'],'extra refs',item['previous_extra_references'],item['current_extra_references'])
 return 0 if report['current']['all_contracts_pass'] else 1
if __name__=='__main__':raise SystemExit(main())
