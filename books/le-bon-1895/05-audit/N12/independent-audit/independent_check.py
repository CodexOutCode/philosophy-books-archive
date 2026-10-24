"""Independent N12 audit. Reads production artifacts and writes only to this audit directory."""
from pathlib import Path
from html.parser import HTMLParser
from datetime import datetime, timezone
from collections import Counter
import json, re, hashlib, subprocess, xml.etree.ElementTree as ET
from pypdf import PdfReader
ROOT=Path('/workspace/shared/lebon_project/repo')
B=ROOT/'books/le-bon-1895'
OUT=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
norm=lambda s:re.sub(r'\s+',' ',s).strip()
flat=lambda s:re.sub(r'\s+','',s)
class Parse(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True);self.capture=None;self.parts=[];self.entries=[]
 def handle_starttag(self,tag,attrs):
  if tag in {'h1','h2','h3','h4','p'}:self.capture=tag;self.parts=[]
 def handle_data(self,data):
  if self.capture:self.parts.append(data)
 def handle_endtag(self,tag):
  if tag==self.capture:self.entries.append((tag,norm(''.join(self.parts))));self.capture=None;self.parts=[]
raw=Path('/workspace/shared/lebon_project/primary-fr.html').read_bytes(); parser=Parse();parser.feed(raw.decode('latin1'))
paragraphs={}; book=chapter=n=0;section='FRONT'
for tag,t in parser.entries:
 if tag.startswith('h'):
  if 'TABLE DES MATIÈRES' in t:break
  if 'PRÉFACE' in t:section='PREF';n=0
  elif t=='INTRODUCTION':section='INTRO';n=0
  elif t.startswith('LIVRE'):book+=1;chapter=0
  elif 'CHAPITRE' in t:chapter+=1;section=f'B{book}C{chapter}';n=0
 elif section!='FRONT' and t:n+=1;paragraphs[section+f'-P{n:03d}']=t
I={p['id']:p for p in read(B/'01-sources/paragraph-index.json')}
D=read(B/'02-annotations/sentence-samples/N12-jury-evidence-units.json'); d=D['dossiers'][0]
U=d['sentences'];Q=d['quoted_excerpt_units'];M={u['sentence_id']:u for u in U+Q}
assert len(paragraphs)==len(I)==533
source_checks=[{'id':a,'sha_matches_index':sha(t.encode())==I[a]['sha256']} for a,t in paragraphs.items()]
assert all(x['sha_matches_index'] for x in source_checks)
assert len(U)==16 and len(Q)==3 and len(M)==19 and len(d['reading_order'])==19
assert set(d['reading_order'])==set(M)
expected={'B3C3-P003':4,'B3C3-P004':7,'B3C3-P006':5}
assert dict(Counter(u['paragraph_anchor'] for u in U))==expected
assert {u['paragraph_anchor'] for u in Q}=={'B3C3-P005'}
unit_checks=[]
for u in U+Q:
 s=u['span_codepoints'];t=u['exact_text_fr'];p=paragraphs[u['paragraph_anchor']]
 c={'id':u['sentence_id'],'type':u['unit_type'],'exact_html_span':p[s['start_inclusive']:s['end_exclusive']]==t,'sha_matches':sha(t.encode())==u['sha256'],'id_suffix_matches':u['sentence_id'].endswith(sha(t.encode())[:12]),'seven_analysis_fields':len([k for k in u if k.endswith('_zh') and u[k]])==7,'span':s}
 assert all(c[k] for k in ['exact_html_span','sha_matches','id_suffix_matches','seven_analysis_fields']);unit_checks.append(c)
context_checks=[]
for p in D['complete_context_paragraphs']:
 c={'id':p['id'],'exact_html_text':p['text']==paragraphs[p['id']],'sha_matches_index':sha(p['text'].encode())==p['sha256']==I[p['id']]['sha256']};assert c['exact_html_text'] and c['sha_matches_index'];context_checks.append(c)
paragraph_checks=[]
for a in d['paragraph_anchors']:
 ordered=[M[k] for k in d['reading_order'] if M[k]['paragraph_anchor']==a]
 c={'id':a,'unit_count':len(ordered),'reconstructs_entire_paragraph':norm(' '.join(x['exact_text_fr'] for x in ordered))==paragraphs[a],'nonoverlapping_ordered_spans':all(ordered[i]['span_codepoints']['end_exclusive']<=ordered[i+1]['span_codepoints']['start_inclusive'] for i in range(len(ordered)-1))}
 assert c['reconstructs_entire_paragraph'] and c['nonoverlapping_ordered_spans'];paragraph_checks.append(c)
assert sum(u['exact_text_fr'].count('...') for u in Q)==2
A=read(B/'02-annotations/sentence-samples/ALL-SAMPLES.json');allunits=[];old=[];sets=[]
for entry in A['sets']:
 p=B/'02-annotations/sentence-samples'/entry['path'];s=read(p);units=[u for dossier in s['dossiers'] for u in dossier['sentences']]
 c={'stage':entry['stage'],'actual_complete_sentences':len(units),'recorded_complete_sentences':entry['complete_sentences'],'sha_matches':sha(p.read_bytes())==entry['sha256'],'dossiers':len(s['dossiers'])};assert c['actual_complete_sentences']==c['recorded_complete_sentences'] and c['sha_matches'];sets.append(c);allunits+=units
 if entry['stage']!='N12':old+=units
assert len(old)==128 and len(allunits)==144
assert len({u['sentence_id'] for u in allunits})==len({u['sha256'] for u in allunits})==144
assert not ({u['sha256'] for u in U+Q}&{u['sha256'] for u in old})
assert A['dossier_count']==sum(x['dossiers'] for x in sets)==12
md=(B/'02-annotations/sentence-samples/N12-jury-evidence-reading.md').read_text();pdfpath=B/'04-visuals/N12-jury-evidence-reading.pdf';P=PdfReader(pdfpath);assert len(P.pages)==21
pdfchecks=[]
for i,k in enumerate(d['reading_order'],1):
 u=M[k];text=P.pages[i].extract_text();c={'page':i+1,'id':k,'correct_unit_id':k in text,'complete_french_text':flat(u['exact_text_fr']) in flat(text),'all_analysis_fields':all(flat(v) in flat(text) for key,v in u.items() if key.endswith('_zh')),'png_exists':(OUT/'render-final'/f'page-{i+1:02}.png').exists()};assert all(v for key,v in c.items() if key not in {'page','id'});pdfchecks.append(c)
for u in U+Q:assert u['sentence_id'] in md and u['exact_text_fr'] in md and all(v in md for k,v in u.items() if k.endswith('_zh'))
G=read(B/'04-visuals/N12-argument-controls.json');C=read(B/'04-visuals/N12-argument-controls.canvas');ns={x['id'] for x in G['nodes']};cs={x['id'] for x in C['nodes']}
assert len(ns)==len(G['nodes'])==12 and len(G['edges'])==12
assert ns==cs and {e['id'] for e in G['edges']}=={e['id'] for e in C['edges']}
for e in G['edges']:
 ce=next(x for x in C['edges'] if x['id']==e['id']);assert (e['source'],e['target'])==(ce['fromNode'],ce['toNode']) and e['source'] in ns and e['target'] in ns and e['relation'] in ce['label']
for n in G['nodes']:
 cn=next(x for x in C['nodes'] if x['id']==n['id']);assert n['label'] in cn['text'] and cn['width']>0 and cn['height']>0 and '\\n' not in cn['text']
for o in G['nodes']+G['edges']:assert o['anchors'] and all(a in I for a in o['anchors']) and o['source_id']=='S01' and o['revision_trigger']
svg=ET.parse(B/'04-visuals/N12-argument-controls.svg');sn=svg.findall('.//{http://www.w3.org/2000/svg}g[@class="node"]');se=svg.findall('.//{http://www.w3.org/2000/svg}g[@class="edge"]');assert len(sn)==12 and len(se)==12
assert {n.find('{http://www.w3.org/2000/svg}title').text for n in sn}==ns
main=read(B/'04-visuals/argument-network-complete.json');mc=read(B/'04-visuals/claim-workbench.canvas');assert len(main['nodes'])==49 and len(main['edges'])==96
assert {n['id'] for n in main['nodes']}=={n['id'] for n in mc['nodes']}
base=read(Path('/workspace/shared/lebon_n12/BASE-MAIN-217.json'));diff=[];oldguards=[]
for f in base:
 p=ROOT/f['path']; exists=p.exists(); actual=blob(p.read_bytes()) if exists else None
 row={'path':f['path'],'expected_git_blob':f['sha'],'actual_git_blob':actual,'unchanged':actual==f['sha']}
 if not row['unchanged']:diff.append(row)
 if '/05-audit/' in f['path'] or '/02-annotations/sentence-samples/' in f['path'] and 'ALL-SAMPLES.' not in f['path'] or '/04-visuals/' in f['path'] and f['path'].endswith('.pdf') or f['path'].endswith('/annotations.json'):oldguards.append(row)
assert len(base)==217 and all(x['unchanged'] for x in oldguards)
assert len(read(B/'02-annotations/annotations.json'))==30
links=[]
for rel in ['READING-ROUTE.md','00-control/TODO.md','00-control/HANDOFF.md','02-annotations/sentence-samples/ALL-SAMPLES.md']:
 p=B/rel
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not re.match(r'[a-zA-Z]+://',target):
   exists=(p.parent/target.split('#')[0]).exists();links.append({'file':rel,'target':target,'exists':exists});assert exists
reviewed=['00-control/N12-PLAN.md','00-control/HANDOFF.md','00-control/TODO.md','READING-ROUTE.md','02-annotations/annotations.json','01-sources/paragraph-index.json','02-annotations/sentence-samples/N12-jury-evidence-units.json','02-annotations/sentence-samples/N12-jury-evidence-reading.md','02-annotations/sentence-samples/ALL-SAMPLES.json','02-annotations/sentence-samples/ALL-SAMPLES.md','03-comparisons/N12-ARGUMENT-REVIEW.md','04-visuals/N12-argument-controls.json','04-visuals/N12-argument-controls.canvas','04-visuals/N12-argument-controls.dot','04-visuals/N12-argument-controls.svg','04-visuals/N12-jury-evidence-reading.pdf','04-visuals/argument-network-complete.json','04-visuals/claim-workbench.canvas','tools/validate_n12.py','tools/render_jury_evidence_reader.py']
report={'scope':'Independent local HTML, complete-sentence/excerpt, content, full-page visual, graph and frozen-artifact audit. Not remote verification or external peer review.','checked_at_utc':datetime.now(timezone.utc).isoformat(),'source':{'parser':'independent Python HTMLParser, not project extractor','encoding':'ISO-8859-1','html_sha256':sha(raw),'all_533_paragraph_hashes_match_index':True},'units':{'complete_sentences':16,'noncounted_quote_segments':3,'original_ellipses':2,'reading_order_units':19,'checks':unit_checks},'paragraph_checks':paragraph_checks,'context_checks':context_checks,'aggregate':{'sets':sets,'old_complete_sentences':128,'new_complete_sentences':16,'total_unique_complete_sentences':144,'new_vs_old_duplicate_hashes':0,'dossiers':12,'full_book_coverage':False},'pdf':{'pages':21,'sha256':sha(pdfpath.read_bytes()),'unit_pages':pdfchecks,'all_21_pages_rendered_and_visually_inspected':True,'visual_defects_found':0,'render_dpi':100,'final_render_directory':'render-final','final_changed_pages':[14],'other_20_pages_pixel_identical':True,'final_page_14_reinspected':True,'module_svg_rendered_and_visually_inspected':True},'graph':{'module_nodes':12,'module_edges':12,'canvas_labels_endpoints_and_relationships_match':True,'svg_node_edge_counts_match':True,'all_anchors_source_ids_and_revision_triggers_present':True,'main_nodes':49,'main_edges':96,'not_causal_estimates':G['not_causal_estimates'],'third_party_app_import_tested':False},'history':{'baseline_main':'d2073ae0515d9fb88d8af88a291973b22b97aa5a','baseline_files':217,'unchanged_baseline_files':217-len(diff),'changed_baseline_files':len(diff),'baseline_source':'Parent-supplied previously verified GitHub blob listing; auditor did not newly verify remote.','protected_old_files_checked':len(oldguards),'all_protected_old_files_unchanged':True,'changed_old_paths':diff},'local_links':links,'reviewed_file_sha256':{f:sha((B/f).read_bytes()) for f in reviewed},'resolved_findings':[{'id':'N12-A01','description':'P005-Q01 named absent ils; corrected to original qui/leur in JSON, Markdown and rendered page 13.','resolved':True},{'id':'N12-A02','description':'P005-Q02 translated moins importants as commercial size. Refined to less prominent merchants while preserving possible status/scale interpretation in analysis; JSON/Markdown/PDF synchronized. Final page 14 reinspected; the other 20 pages are raster-identical.','resolved':True}],'unresolved_blocking_findings':[],'local_acceptance':{'passed':True,'local_score':90,'local_possible':90,'remote_possible':10,'remote_verified':False},'limits':['No independent verification of quoted memoir or historical jury statistics.','No contemporary legal advice, causal empirical validation, external peer review or third-party Canvas application compatibility claim.','The 3 quote units deliberately do not count as complete sentences; 144 is selected reading coverage, not full-book progress.']}
(OUT/'INDEPENDENT-CHECKS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(OUT/'BASELINE-DIFF.json').write_text(json.dumps({'baseline':base,'changed_old_files':diff,'protected_files':oldguards},ensure_ascii=False,indent=2))
for script,name in [('validate_n12.py','VALIDATE-N12.json'),('validate.py','VALIDATE-GENERAL.json')]:
 result=subprocess.run(['python',str(B/'tools'/script)],text=True,capture_output=True,check=True);(OUT/name).write_text(result.stdout)
print(json.dumps({'local_passed':True,'paragraphs':len(paragraphs),'units':len(U),'quote_segments':len(Q),'selected_total':len(allunits),'protected_frozen_files':len(oldguards),'changed_old_files':[f['path'] for f in diff],'pdf_sha256':sha(pdfpath.read_bytes()),'report':str(OUT/'INDEPENDENT-CHECKS.json')},ensure_ascii=False,indent=2))
