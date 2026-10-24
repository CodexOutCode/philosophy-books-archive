"""Read-only independent N11 audit. Writes checks only outside the research repository."""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import json,re,hashlib,datetime
from pypdf import PdfReader
B=Path('/workspace/shared/lebon_project/repo/books/le-bon-1895')
OUT=Path('/workspace/shared/lebon_n11')
load=lambda p:json.loads(p.read_text())
sha=lambda data:hashlib.sha256(data).hexdigest()
canon=lambda s:re.sub(r'\s+','',s)
class Blocks(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.active=None;self.buf=[];self.blocks=[]
 def handle_starttag(self,tag,attrs):
  if tag in {'h1','h2','h3','h4','p'}: self.active=tag;self.buf=[]
 def handle_data(self,data):
  if self.active:self.buf.append(data)
 def handle_endtag(self,tag):
  if tag==self.active:
   self.blocks.append((tag,' '.join(''.join(self.buf).split())));self.active=None
raw=Path('/workspace/shared/lebon_project/primary-fr.html').read_bytes()
parser=Blocks();parser.feed(raw.decode('iso-8859-1'))
book=chapter=count=0;section='FRONT';source={}
for tag,t in parser.blocks:
 if tag!='p':
  if 'TABLE DES MATIÈRES' in t: break
  if 'PRÉFACE' in t:section='PREF';count=0
  elif t=='INTRODUCTION':section='INTRO';count=0
  elif t.startswith('LIVRE'):book+=1;chapter=0
  elif 'CHAPITRE' in t:chapter+=1;section=f'B{book}C{chapter}';count=0
 elif section!='FRONT' and t:
  count+=1;source[f'{section}-P{count:03}']=t
D=load(B/'02-annotations/sentence-samples/N11-responsibility-units.json');U=D['dossiers'][0]['sentences'];I={p['id']:p for p in load(B/'01-sources/paragraph-index.json')}
contexts=[]
for p in D['complete_context_paragraphs']:
 contexts.append({'id':p['id'],'html_text_matches':p['text']==source[p['id']],'sha_matches_index':sha(source[p['id']].encode())==I[p['id']]['sha256']==p['sha256']})
sentences=[]
for u in U:
 p=source[u['paragraph_anchor']];sp=u['span_codepoints'];t=u['exact_text_fr']
 sentences.append({'id':u['sentence_id'],'exact_html_span':p[sp['start_inclusive']:sp['end_exclusive']]==t,'sha_matches':sha(t.encode())==u['sha256'],'id_suffix_matches':u['sentence_id'].endswith(u['sha256'][:12]),'span':sp})
paragraphs=[]
for a in D['dossiers'][0]['paragraph_anchors']:
 units=[u for u in U if u['paragraph_anchor']==a]
 paragraphs.append({'id':a,'count':len(units),'reconstructs_html_paragraph':' '.join(u['exact_text_fr'] for u in units)==source[a]})
S=load(B/'02-annotations/sentence-samples/ALL-SAMPLES.json');old=[];sets=[]
for st in S['sets']:
 f=B/'02-annotations/sentence-samples'/st['path']; sd=load(f);units=[u for d in sd['dossiers'] for u in d['sentences']]
 sets.append({'stage':st['stage'],'actual_count':len(units),'recorded_count':st['complete_sentences'],'dossier_count':len(sd['dossiers']),'file_sha_matches':sha(f.read_bytes())==st['sha256']})
 if st['stage']!='N11':old.extend(units)
new_hash={u['sha256'] for u in U};old_hash={u['sha256'] for u in old}
new_ids={u['sentence_id'] for u in U};old_ids={u['sentence_id'] for u in old}
P=PdfReader(B/'04-visuals/N11-responsibility-reading.pdf');pages=[]
for idx,page in enumerate(P.pages):
 text=page.extract_text();row={'page':idx+1,'nonempty':bool(text.strip()),'render_png_exists':(OUT/f'audit-render-final2/page-{idx+1:02}.png').exists()}
 if 1<=idx<=15:
  u=U[idx-1];row.update(sentence_id=u['sentence_id'],id_present=u['sentence_id'] in text,exact_french_ignoring_wrap=canon(u['exact_text_fr']) in canon(text),annotation_fields_present={k:canon(v) in canon(text) for k,v in u.items() if k.endswith('_zh')})
 pages.append(row)
G=load(B/'04-visuals/N11-argument-controls.json');C=load(B/'04-visuals/N11-argument-controls.canvas');MG=load(B/'04-visuals/argument-network-complete.json');MC=load(B/'04-visuals/claim-workbench.canvas')
nodeids={x['id'] for x in G['nodes']};cnodes={x['id']:x for x in C['nodes']};cedges={x['id']:x for x in C['edges']}
graph={'nodes':len(G['nodes']),'edges':len(G['edges']),'node_ids_unique':len(nodeids)==len(G['nodes']),'edge_ids_unique':len({x['id'] for x in G['edges']})==len(G['edges']),'not_causal_estimates':G['not_causal_estimates'],'canvas_ids_match':nodeids==set(cnodes) and {x['id'] for x in G['edges']}==set(cedges),'canvas_edges_match':all(e['source']==cedges[e['id']]['fromNode'] and e['target']==cedges[e['id']]['toNode'] for e in G['edges']),'canvas_node_labels_match':all(n['label'] in cnodes[n['id']]['text'] for n in G['nodes']),'all_endpoints_valid':all(e['source'] in nodeids and e['target'] in nodeids for e in G['edges']),'all_anchors_valid':all(all(a in I for a in x['anchors']) for x in G['nodes']+G['edges']),'all_sources_and_revision_triggers':all(x['source_id']=='S01' and bool(x['revision_trigger']) for x in G['nodes']+G['edges']),'main_nodes':len(MG['nodes']),'main_edges':len(MG['edges']),'main_n11_node':[n for n in MG['nodes'] if n['id']=='D-N11-RESPONSIBILITY'],'main_n11_edge':[n for n in MG['edges'] if n.get('id')=='E-N11-LB26'],'main_canvas_has_n11':any(n['id']=='D-N11-RESPONSIBILITY' for n in MC['nodes']) and any(e['id']=='E-N11-LB26' for e in MC['edges'])}
historical=[]
for x in load(B/'05-audit/N10/HISTORICAL-GUARD.json'):
 f=B.parents[1]/x['path'];data=f.read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();historical.append({'path':x['path'],'git_blob_matches_frozen_record':blob==x['sha']})
old10=load(Path('/workspace/shared/lebon_n10/INDEPENDENT-CHECKS.json'))
for path,h in old10['reviewed_file_sha256'].items():
 if ('N10' in path or path in ['01-sources/CHAPTERS.md','01-sources/classification-table.json']):historical.append({'path':path,'sha256_matches_n10_review':sha((B/path).read_bytes())==h})
selected=['00-control/N11-PLAN.md','00-control/TODO.md','00-control/HANDOFF.md','01-sources/paragraph-index.json','02-annotations/sentence-samples/N11-responsibility-units.json','02-annotations/sentence-samples/N11-responsibility-reading.md','02-annotations/sentence-samples/ALL-SAMPLES.json','02-annotations/sentence-samples/ALL-SAMPLES.md','03-comparisons/N11-ARGUMENT-REVIEW.md','READING-ROUTE.md','README.md','tools/validate_n11.py','tools/render_responsibility_reader.py','04-visuals/argument-network-complete.json','04-visuals/claim-workbench.canvas']+[str(p.relative_to(B)) for p in (B/'04-visuals').glob('N11-*')]
report={'scope':'Independent local source, sentence, aggregation, graph, PDF text and frozen-file audit; no remote verification or external peer-review claim','checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':{'encoding':'ISO-8859-1','html_sha256':sha(raw),'parsed_paragraphs':len(source)},'new_sentence_count':len(U),'sentence_checks':sentences,'paragraph_checks':paragraphs,'context_checks':contexts,'aggregate':{'sets':sets,'old_count':len(old),'new_count':len(U),'total':len(old)+len(U),'dossiers':sum(s['dossier_count'] for s in sets),'overlapping_sentence_hashes':list(new_hash&old_hash),'overlapping_sentence_ids':list(new_ids&old_ids),'full_book_coverage':S['full_book_sentence_coverage']},'pdf_checks':pages,'graph_checks':graph,'historical_guard':historical,'reviewed_file_sha256':{p:sha((B/p).read_bytes()) for p in sorted(selected)}}
(OUT/'INDEPENDENT-CHECKS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
checks=[]
for r in sentences+paragraphs+contexts+historical:
 checks.extend(v for k,v in r.items() if isinstance(v,bool))
checks.extend(s['file_sha_matches'] and s['actual_count']==s['recorded_count'] for s in sets)
checks.extend(v for k,v in graph.items() if isinstance(v,bool))
for p in pages:
 checks.extend(v for k,v in p.items() if isinstance(v,bool))
 checks.extend(p.get('annotation_fields_present',{}).values())
print(json.dumps({'all_boolean_checks':all(checks),'boolean_check_count':len(checks),'old_sentences':len(old),'new_sentences':len(U),'hash_overlap':len(new_hash&old_hash),'source_paragraphs':len(contexts),'historical_entries':len(historical),'pages':len(pages),'graph':{'module':[len(G['nodes']),len(G['edges'])],'main':[len(MG['nodes']),len(MG['edges'])]}},ensure_ascii=False))
for part in ['sentence_checks','paragraph_checks','context_checks','pdf_checks','historical_guard']:
 for r in report[part]:
  if False in r.values() or False in r.get('annotation_fields_present',{}).values():print('FAIL',part,r)
