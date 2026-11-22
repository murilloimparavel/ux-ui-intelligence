#!/usr/bin/env python3
"""Portable deterministic graph retrieval for ux-ui-intelligence."""
from __future__ import annotations
import argparse,json,re,sys
from collections import Counter,deque
from pathlib import Path
HERE=Path(__file__).resolve().parents[1]; TAXONOMY=HERE/'references'/'taxonomy.json'; GENERATED=HERE/'references'/'generated'
def norm(v): return re.sub(r'[^\w]+',' ',v.casefold(),flags=re.UNICODE).strip()
def load_graph(path=TAXONOMY):
 t=json.loads(path.read_text(encoding='utf-8')); nodes={}; docs={}
 for c in t['concepts']:
  nodes[c['id']]={**c,'node_kind':'concept'}; docs[c['canonical_ref']]={'id':'DOC:'+c['canonical_ref'],'type':'document','title':c['canonical_ref'],'canonical_ref':c['canonical_ref'],'domain':c['domain'],'node_kind':'document'}
 for n in t.get('graph_nodes',[]): nodes[n['id']]={**n,'node_kind':'graph'}
 for s in t.get('source_catalog',[]): nodes[s['id']]={**s,'type':'source','node_kind':'source'}
 nodes.update({x['id']:x for x in docs.values()}); rels={r['type']:r for r in t['graph_relation_types']}; edges=[]
 for c in t['concepts']:
  edges += [{'from':c['id'],'to':sid,'type':'SUPPORTED_BY','context':'Inherited from canonical source_ids.','source_ids':[sid],'generated':True} for sid in c.get('source_ids',[])]
  edges.append({'from':c['id'],'to':'DOC:'+c['canonical_ref'],'type':'DOCUMENTED_IN','context':'Inherited from canonical_ref.','source_ids':[],'generated':True})
 for n in t.get('graph_nodes',[]):
  edges += [{'from':n['id'],'to':sid,'type':'SUPPORTED_BY','context':'Inherited from graph node source_ids.','source_ids':[sid],'generated':True} for sid in n.get('source_ids',[])]
  edges.append({'from':n['id'],'to':'DOC:'+n['canonical_ref'],'type':'DOCUMENTED_IN','context':'Inherited from canonical_ref.','source_ids':[],'generated':True})
 edges += [{**e,'generated':False} for e in t.get('graph_edges',[])]
 return {'schema_version':t['graph_schema_version'],'taxonomy_schema_version':t['schema_version'],'nodes':nodes,'edges':edges,'relation_types':rels,'taxonomy':t}
def score(n,q):
 q=norm(q); title=norm(n.get('title','')); aliases=[norm(a) for a in n.get('aliases',[])]; ident=norm(n['id']); fields=' '.join([title,ident,*aliases,norm(n.get('definition',''))])
 if not q:return 0
 if q==ident:return 100
 if q in aliases:return 90
 if q==title:return 85
 if q in fields:return 72 if q in title else 64
 ts=set(q.split()); ws=set(fields.split()); overlap=len(ts&ws)
 if ts and ts<=ws:return 50
 return 20+int(20*overlap/max(1,len(ts))) if overlap and overlap/max(1,len(ts))>=0.34 else 0
def search(g,query='',concept=None,domain=None,types=None,component_type=None,intent=None,relations=None,depth=1,max_results=10,max_docs=4,budget_chars=12000):
 if not 0<=depth<=3: raise ValueError('depth must be 0..3')
 if not 1<=max_results<=20 or not 0<=max_docs<=8: raise ValueError('result limits out of range')
 if not 500<=budget_chars<=50000:raise ValueError('budget-chars must be 500..50000')
 seeds=[]
 if concept:
  if concept not in g['nodes']:raise ValueError(f'unknown concept: {concept}')
  seeds=[concept]
 elif intent:
  seeds=[e['from'] for e in g['edges'] if e['type']=='SUPPORTS_INTENT' and e['to']==intent]
  if intent in g['nodes']:seeds.append(intent)
  if not seeds:seeds=[n['id'] for n in g['nodes'].values() if n['type']=='intent' and score(n,intent)>=65]
 else:
  ranked=sorted(((score(n,query),i) for i,n in g['nodes'].items() if n['type'] not in {'source','document'}),key=lambda x:(-x[0],x[1])); seeds=[i for s,i in ranked if s>0][:12]
 if not seeds:return {'query':query,'results':[],'recommended_references':[],'critical_contraindications':[],'truncated_references':[],'remaining_budget_chars':budget_chars,'notes':['No matching concepts. This graph contains no evidence for the query. Try a canonical ID/alias or use INDEX.md.']}
 allowed=set(relations or []); best={}; queue=deque()
 for i in seeds: queue.append((i,0,max(score(g['nodes'][i],query),85 if concept or intent else 0),[i],[]))
 while queue:
  i,d,s,path,ep=queue.popleft()
  old=best.get(i)
  if old and (old[0]>s or old[0]==s and old[1]<=d):continue
  best[i]=(s,d,path,ep)
  if d>=depth:continue
  for e in sorted(g['edges'],key=lambda x:(x['type'],x['from'],x['to'])):
   if allowed and e['type'] not in allowed:continue
   other=e['to'] if e['from']==i else e['from'] if e['to']==i else None
   if not other or other in path or g['nodes'][other]['type'] in {'source','document'}:continue
   w=g['relation_types'][e['type']]['weight']; queue.append((other,d+1,s-int(20*(1-w)),path+[other],ep+[e]))
 results=[]
 for i,(s,d,path,ep) in best.items():
  n=g['nodes'][i]
  if n['type'] in {'source','document'} or domain and n.get('domain')!=domain or types and n['type'] not in types:continue
  if component_type and norm(component_type) not in norm(n.get('title','')+' '+' '.join(n.get('aliases',[]))):continue
  refs=[]
  for pid in path:
   ref=g['nodes'][pid].get('canonical_ref')
   if ref and ref not in refs:refs.append(ref)
  relations_path=[]
  for j,e in enumerate(ep):
   prev=path[j]; nxt=path[j+1]
   relations_path.append({'from':e['from'],'type':e['type'],'to':e['to'],'context':e.get('context',''),'traversed_from':prev,'traversed_to':nxt,'against_direction':e['from']!=prev})
  evidence=[]
  for sid in n.get('source_ids',[]):
   src=g['nodes'].get(sid,{})
   evidence.append({'id':sid,'type':src.get('evidence_type'),'title':src.get('title'),'scope_limitations':src.get('scope_limitations')})
  results.append({'id':i,'type':n['type'],'title':n['title'],'definition':n.get('definition',''),'score':s,'depth':d,'node_path':path,'path':relations_path,'references':refs,'source_ids':n.get('source_ids',[]),'evidence':evidence,'aliases':n.get('aliases',[])})
 results.sort(key=lambda x:(-x['score'],x['depth'],x['id'])); results=results[:max_results]; tally=Counter()
 for r in results:
  for ref in r['references']:tally[ref]+=max(1,r['score'])
 docs=[]; remaining=budget_chars; truncated=[]
 for ref,_ in sorted(tally.items(),key=lambda x:(-x[1],x[0]))[:max_docs]:
  path=(HERE/'references'/ref).resolve(); base=(HERE/'references').resolve()
  try:path.relative_to(base)
  except ValueError:continue
  if path.suffix.lower()!='.md' or not path.is_file():continue
  raw=path.read_text(encoding='utf-8'); size=len(raw)
  if size>remaining:
   if not docs and remaining>0:
    docs.append({'path':ref,'reading_cost_words':len(raw.split()),'excerpt':raw[:remaining],'truncated':True,'why':'Canonical reference truncated to the remaining character budget.'});truncated.append(ref);remaining=0
   else:truncated.append(ref)
   continue
  docs.append({'path':ref,'reading_cost_words':len(raw.split()),'excerpt':raw,'truncated':False,'why':'Canonical reference for a high-ranked result.'});remaining-=size
 # Always recover critical contraindications when they match the query concepts.
 critical=[]
 for e in g['edges']:
  if e['type']!='AVOID_WHEN':continue
  if e['from'] in best or e['to'] in best:
   critical.append({'from':e['from'],'to':e['to'],'type':e['type'],'context':e['context'],'source_ids':e['source_ids']})
 return {'query':query,'results':results,'recommended_references':docs,'critical_contraindications':critical,'truncated_references':truncated,'remaining_budget_chars':remaining,'notes':['Ranking is a deterministic lexical/traversal heuristic, not a probability.','Legacy related_ids remain intact and are excluded from graph traversal.','Use INDEX.md for direct Markdown fallback; omitted/truncated references are listed explicitly.']}
def markdown(d):
 o=['# Graph search results','','Query: '+(d['query'] or '(seeded)'), '','## Concepts']
 for r in d['results']:
  o += ['',f"- **{r['title']}** (`{r['id']}`, {r['type']}, score {r['score']})"]
  for e in r['path']:o.append(f"  - Path: `{e['from']}` -{e['type']}-> `{e['to']}`: {e['context']}")
 o+=['','## Recommended references']
 o += [f"- `{x['path']}` (~{x['reading_cost_words']} words): {x['why']}" for x in d['recommended_references']]
 o+=['','## Notes']+['- '+x for x in d['notes']];return '\n'.join(o)+'\n'
def view(g,domain=None,types=None,relations=None,depth=1,limit=100):
 # Grow from every graph node for global snapshots. Depth zero honors the
 # requested node filter directly, avoiding accidental all-node expansion.
 if depth==0:
  seeds={i for i,n in g['nodes'].items() if (not domain or n.get('domain')==domain) and (not types or n['type'] in types)}
 else:
  seeds=set(g['nodes'])
 allowed=set(); frontier=seeds
 for _ in range(depth+1):
  allowed|=frontier; nxt=set()
  for e in g['edges']:
   if relations and e['type'] not in relations:continue
   if e['from'] in frontier:nxt.add(e['to'])
   if e['to'] in frontier:nxt.add(e['from'])
  frontier=nxt-allowed
 candidates={i for i in allowed if i in g['nodes'] and (not domain or g['nodes'][i].get('domain')==domain) and (not types or g['nodes'][i]['type'] in types)}
 if relations:
  eligible=[e for e in g['edges'] if e['type'] in relations and e['from'] in allowed and e['to'] in allowed]
  linked={e['from'] for e in eligible}|{e['to'] for e in eligible}
  candidates={i for i in candidates if i in linked}
  # Add relation endpoints outside the domain/type filter only when needed so
  # the selected edge remains interpretable as an intact directed statement.
  for e in eligible:
   if e['from'] in candidates:candidates.add(e['to'])
   if e['to'] in candidates:candidates.add(e['from'])
 ids=sorted(candidates)[:limit]; keep=set(ids)
 edges=[e for e in g['edges'] if e['from'] in keep and e['to'] in keep and (not relations or e['type'] in relations)]
 return ids,edges

def analyze(g):
 degree=Counter()
 for e in g['edges']:degree[e['from']]+=1;degree[e['to']]+=1
 typed=[e for e in g['edges'] if not e['generated']]; counts=Counter(e['type'] for e in g['edges'])
 return {'nodes':len(g['nodes']),'edges':len(g['edges']),'authored_edges':len(typed),'generated_edges':len(g['edges'])-len(typed),'relation_counts':dict(sorted(counts.items())),'isolated_content_nodes':[n['id'] for n in g['nodes'].values() if n['type'] not in {'source','document'} and not degree[n['id']]],'generic_related_to_share':round(counts['RELATED_TO']/max(1,len(typed)),4),'legacy_related_ids_excluded':sum(len(c.get('related_ids',[])) for c in g['taxonomy']['concepts'])}
def resolve(g,query):
 if query in g['nodes']:return g['nodes'][query],[]
 q=norm(query); candidates=[]
 for n in g['nodes'].values():
  if n['type'] in {'document','source'}:continue
  title=norm(n.get('title','')); aliases=[norm(a) for a in n.get('aliases',[])]
  rank=100 if q==title else 95 if q in aliases else 80 if title.startswith(q) else 70 if any(a.startswith(q) for a in aliases) else 0
  if rank:candidates.append((rank,n['id'],n))
 if not candidates:return None,[]
 top=max(x[0] for x in candidates); winners=sorted((n for r,_,n in candidates if r==top),key=lambda n:n['id'])
 if len(winners)>1:return None,[{'id':n['id'],'type':n['type'],'title':n['title']} for n in winners]
 return winners[0],[]
def explain(g, query, max_chars=5000):
 node, ambiguous=resolve(g,query)
 if ambiguous:return {'status':'ambiguous','query':query,'candidates':ambiguous,'message':'Query has multiple equally specific candidates. Use a stable ID or more specific alias.'}
 if node is None:return {'status':'not_found','query':query,'message':'No matching concept. This graph contains no evidence for the requested concept.'}
 result=search(g,concept=node['id'],depth=1,max_results=12,max_docs=8,budget_chars=max_chars)
 incoming=[]; outgoing=[]
 for e in g['edges']:
  if e['to']==node['id'] or e['from']==node['id']:
   other=e['from'] if e['to']==node['id'] else e['to']; n=g['nodes'].get(other,{})
   item={'type':e['type'],'from':e['from'],'to':e['to'],'context':e.get('context',''),'source_ids':e.get('source_ids',[]),'generated':e.get('generated',False),'origin':e.get('origin','generated'),'editorial_status':e.get('editorial_status','generated'),'reviewed':e.get('reviewed'),'other_title':n.get('title',other)}
   (incoming if e['to']==node['id'] else outgoing).append(item)
 return {'status':'ok','concept':{'id':node['id'],'type':node['type'],'title':node.get('title'),'definition':node.get('definition',''),'canonical_ref':node.get('canonical_ref'),'aliases':node.get('aliases',[]),'source_ids':node.get('source_ids',[]),'evidence':next((r['evidence'] for r in result['results'] if r['id']==node['id']),[])},'incoming':incoming,'outgoing':outgoing,'references':result['recommended_references'],'critical_contraindications':result['critical_contraindications'],'notes':result['notes']}

def path_query(g,source,target,max_hops=6):
 a,aa=resolve(g,source);b,bb=resolve(g,target)
 if aa or bb:return {'status':'ambiguous','source_candidates':aa,'target_candidates':bb}
 if not a or not b:return {'status':'not_found','message':'No path: at least one endpoint has no exact, alias, or prefix match.'}
 if a['id']==b['id']:return {'status':'same_node','message':'Both endpoints resolve to the same concept.'}
 def bfs(weighted=False):
  q=deque([(a['id'],[])]); seen={a['id']}
  while q:
   cur,steps=q.popleft()
   if len(steps)>=max_hops:continue
   edges=sorted((e for e in g['edges'] if e['from']==cur),key=lambda e:(e['type'],e['to']))
   for e in edges:
    nxt=e['to']
    if g['nodes'].get(nxt,{}).get('type') in {'source','document'} or nxt in seen:continue
    step={'from':cur,'to':nxt,'type':e['type'],'context':e.get('context',''),'source_ids':e.get('source_ids',[]),'generated':e.get('generated',False),'origin':e.get('origin','generated'),'editorial_status':e.get('editorial_status','generated'),'reviewed':e.get('reviewed')}
    if nxt==b['id']:return steps+[step]
    seen.add(nxt);q.append((nxt,steps+[step]))
  return None
 shortest=bfs()
 if not shortest:return {'status':'no_path','source':a['id'],'target':b['id'],'message':'No directed evidence path exists. No connection was inferred.'}
 # Among paths up to shortest+2 hops, prefer stronger authored semantics and evidence.
 paths=[]; max_depth=min(max_hops,len(shortest)+2); q=deque([(a['id'],[],{a['id']})])
 while q:
  cur,steps,seen=q.popleft()
  if len(steps)>=max_depth:continue
  for e in sorted((e for e in g['edges'] if e['from']==cur),key=lambda e:(e['type'],e['to'])):
   nxt=e['to']
   if nxt in seen or g['nodes'].get(nxt,{}).get('type') in {'source','document'}:continue
   st={'from':cur,'to':nxt,'type':e['type'],'context':e.get('context',''),'source_ids':e.get('source_ids',[]),'generated':e.get('generated',False),'origin':e.get('origin','generated'),'editorial_status':e.get('editorial_status','generated'),'reviewed':e.get('reviewed')}
   if nxt==b['id']:paths.append(steps+[st])
   else:q.append((nxt,steps+[st],seen|{nxt}))
  if len(paths)>=100:break
 def utility(p):return (sum(2 if not x['generated'] and x['source_ids'] else 1 if not x['generated'] else 0 for x in p),-len(p))
 useful=max(paths,key=lambda p:(utility(p),tuple((x['type'],x['from'],x['to']) for x in p))) if paths else shortest
 return {'status':'ok','source':a['id'],'target':b['id'],'topologically_shortest':shortest,'semantically_preferred':useful,'preferred_is_shortest':useful==shortest,'notes':['Paths follow stored edge direction.','Semantic preference favors authored, source-linked edges, then fewer hops; it is a transparent ranking rule, not a truth probability.']}
def section(g,query,max_chars=8000):
 if not 200<=max_chars<=16000:raise ValueError('max-chars must be 200..16000')
 node,amb=resolve(g,query)
 if amb:return {'status':'ambiguous','candidates':amb}
 if not node:return {'status':'not_found','message':'No matching section concept.'}
 ref=node.get('canonical_ref')
 if not ref:return {'status':'not_found','message':'Concept has no canonical Markdown reference.'}
 base=(HERE/'references').resolve();path=(base/ref).resolve()
 try:path.relative_to(base)
 except ValueError:return {'status':'refused','message':'Reference escapes the skill reference directory.'}
 if path.suffix.lower()!='.md' or not path.is_file():return {'status':'not_found','message':'Canonical Markdown reference does not exist.'}
 raw=path.read_text(encoding='utf-8')
 # Resolve the section with the most specific heading title/alias matching concept.
 headings=[]; fence=False; lines=raw.splitlines()
 for i,line in enumerate(lines):
  if line.lstrip().startswith('```') or line.lstrip().startswith('~~~'):fence=not fence;continue
  if fence:continue
  m=re.match(r'^(#{1,6})\s+(.+?)\s*#*\s*$',line)
  if m:headings.append((i,len(m.group(1)),m.group(2)))
 title=node.get('title',''); aliases=node.get('aliases',[]); qnorm=norm(title)
 def heading_rank(h):
  htitle=norm(h[2])
  if node['id']=='UXI-PAT-DATA-GRID':
   return 0 if htitle=='data grid behavior' else 1 if htitle=='table versus data grid' else 3
  if node['id']=='UXI-PAT-DATA-TABLE':
   return 0 if htitle=='table versus data grid' else 3
  return 0 if htitle==qnorm else 1 if any(norm(x)==htitle for x in aliases) else 3 if htitle in norm(title) or norm(title) in htitle else 4
 ranked=sorted(headings,key=lambda h:(heading_rank(h),h[0]))
 if not ranked:return {'status':'no_heading','path':ref,'message':'No Markdown heading found; read the canonical reference directly.'}
 start,level,label=ranked[0];end=next((i for i,lvl,_ in headings if i>start and lvl<=level),len(lines));body='\n'.join(lines[start:end]).strip();truncated=len(body)>max_chars
 return {'status':'ok','path':ref,'heading':label,'start_line':start+1,'end_line':end,'text':body[:max_chars],'truncated':truncated,'message':f"Section {label} at {ref}:{start+1}-{end}." if not truncated else f"Section truncated at {max_chars} characters; read {ref}:{start+1}-{end} for the rest."}
def diagnose(g):
 a=analyze(g); issues=[]; aliases={}
 for n in g['nodes'].values():
  if n['type'] in {'source','document'}:continue
  for al in n.get('aliases',[]):aliases.setdefault(norm(al),[]).append(n['id'])
 for al,ids in aliases.items():
  if len(ids)>1:issues.append({'kind':'ambiguous_alias','alias':al,'concept_ids':sorted(ids),'why':'The alias resolves to multiple concepts.'})
 for e in g['taxonomy'].get('graph_edges',[]):
  if not e.get('context') or not e.get('source_ids'):issues.append({'kind':'weak_provenance','edge':[e.get('from'),e.get('type'),e.get('to')],'why':'Authored claim lacks context or traceable source.'})
 degree=Counter()
 for e in g['edges']:degree[e['from']]+=1;degree[e['to']]+=1
 hubs=[{'id':n['id'],'degree':degree[n['id']],'why':'High degree can dominate broad retrieval and merits relevance review.'} for n in g['nodes'].values() if n['type'] not in {'source','document'} and degree[n['id']]>=12]
 return {'summary':a,'high_degree_nodes':sorted(hubs,key=lambda x:(-x['degree'],x['id'])),'issues':issues,'coverage_gaps':['Most legacy concepts have no explicitly authored typed relations.','Technique-to-alternative and technique-to-contraindication coverage is partial; absence means undocumented, not that none exists.']}
def main():
 p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True);b=sub.add_parser('build');b.add_argument('--check',action='store_true');s=sub.add_parser('search');s.add_argument('--query',default='');s.add_argument('--concept');s.add_argument('--domain');s.add_argument('--type',action='append');s.add_argument('--component-type');s.add_argument('--intent');s.add_argument('--relation',action='append');s.add_argument('--depth',type=int,default=1);s.add_argument('--max-results',type=int,default=10);s.add_argument('--max-docs',type=int,default=4);s.add_argument('--budget-chars',type=int,default=12000);s.add_argument('--format',choices=['markdown','json'],default='markdown')
 ex=sub.add_parser('explain');ex.add_argument('concept');ex.add_argument('--max-chars',type=int,default=5000)
 pa=sub.add_parser('path');pa.add_argument('source');pa.add_argument('target');pa.add_argument('--max-hops',type=int,default=6)
 sec=sub.add_parser('section');sec.add_argument('query');sec.add_argument('--max-chars',type=int,default=8000)
 sub.add_parser('diagnose');v=sub.add_parser('visualize');v.add_argument('--domain');v.add_argument('--node-type',action='append');v.add_argument('--relation',action='append');v.add_argument('--depth',type=int,default=1);v.add_argument('--max-nodes',type=int,default=100);v.add_argument('--format',choices=['mermaid','dot'],default='mermaid');v.add_argument('--output',type=Path);sub.add_parser('analyze');a=p.parse_args();g=load_graph()
 if a.cmd=='build':
  GENERATED.mkdir(parents=True,exist_ok=True);ids,edges=view(g,depth=0,limit=200);payload={'schema_version':g['schema_version'],'taxonomy_schema_version':g['taxonomy_schema_version'],'nodes':list(g['nodes'].values()),'edges':g['edges'],'relation_types':list(g['relation_types'].values())};lines=['flowchart LR'];ids=[i for i in ids if g['nodes'][i]['type'] not in {'source','document'}]
  for i in ids:
   n=g['nodes'][i];label=n.get('title',i).replace('"',"'");lines.append(f'  {json.dumps(i)}["{label}"]')
  for e in edges:
   if e['type'] not in {'SUPPORTED_BY','DOCUMENTED_IN'}:lines.append(f'  {json.dumps(e["from"])} -->|{e["type"]}| {json.dumps(e["to"])}')
  files={GENERATED/'knowledge-graph.json':json.dumps(payload,ensure_ascii=False,indent=2)+'\n',GENERATED/'overview.mmd':'\n'.join(lines)+'\n'};stale=[]
  for path,content in files.items():
   if a.check:
    if not path.is_file() or path.read_text(encoding='utf-8')!=content:stale.append(str(path.relative_to(HERE)))
   else:path.write_text(content,encoding='utf-8')
  if stale:print('Stale or missing generated artifacts: '+', '.join(stale));return 1
  print('Generated artifacts are current.' if a.check else 'Generated graph JSON and Mermaid overview.')
 elif a.cmd=='search':
  d=search(g,a.query,a.concept,a.domain,a.type,a.component_type,a.intent,a.relation,a.depth,a.max_results,a.max_docs,a.budget_chars);print(json.dumps(d,ensure_ascii=False,indent=2) if a.format=='json' else markdown(d))
 elif a.cmd=='explain':print(json.dumps(explain(g,a.concept,a.max_chars),ensure_ascii=False,indent=2))
 elif a.cmd=='path':
  if not 1<=a.max_hops<=12:print('max-hops must be 1..12',file=sys.stderr);return 2
  print(json.dumps(path_query(g,a.source,a.target,a.max_hops),ensure_ascii=False,indent=2))
 elif a.cmd=='section':print(json.dumps(section(g,a.query,a.max_chars),ensure_ascii=False,indent=2))
 elif a.cmd=='diagnose':print(json.dumps(diagnose(g),ensure_ascii=False,indent=2))
 elif a.cmd=='visualize':
  if not 0<=a.depth<=3 or not 1<=a.max_nodes<=100:print('depth 0..3 and max-nodes 1..100 required',file=sys.stderr);return 2
  ids,edges=view(g,a.domain,a.node_type,a.relation,a.depth,a.max_nodes);lines=['flowchart LR'] if a.format=='mermaid' else ['digraph UXI {',' rankdir=LR;']
  for i in ids:
   label=g['nodes'][i].get('title',i).replace('"',"'");lines.append(f'  {json.dumps(i)}["{label}"]' if a.format=='mermaid' else f'  "{i}" [label="{label}"];')
  for e in edges:
   if a.format=='mermaid':
    if e['type'] not in {'SUPPORTED_BY','DOCUMENTED_IN'} and e['from'] in ids and e['to'] in ids:lines.append(f'  {json.dumps(e["from"])} -->|{e["type"]}| {json.dumps(e["to"])}')
   else:lines.append(f'  "{e["from"]}" -> "{e["to"]}" [label="{e["type"]}"];')
  if a.format=='dot':lines.append('}')
  result='\n'.join(lines)+'\n';a.output.write_text(result,encoding='utf-8') if a.output else print(result,end='')
 elif a.cmd=='analyze':print(json.dumps(analyze(g),ensure_ascii=False,indent=2))
 return 0
if __name__=='__main__':raise SystemExit(main())
