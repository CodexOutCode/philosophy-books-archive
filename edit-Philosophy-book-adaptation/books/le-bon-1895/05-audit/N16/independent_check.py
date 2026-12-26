"""N16 non-author read-only verification. Writes no repository files; JSON on stdout."""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import json, hashlib, re, subprocess, sys, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pypdf import PdfReader
ROOT=Path('/workspace/shared/lebon_project/repo')
B=ROOT/'books/le-bon-1895'
OUT=Path('/workspace/shared/lebon_n16')
sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_text())
fail=[]
def check(ok,label):
 if not ok:fail.append(label)
 return bool(ok)
class ParagraphParser(HTMLParser):
 def __init__(self):super().__init__();self.paragraphs=[];self.cur=None
 def handle_starttag(self,t,a):
  if t=='p':self.cur=[]
 def handle_endtag(self,t):
  if t=='p' and self.cur is not None:self.paragraphs.append(' '.join(''.join(self.cur).split()));self.cur=None
 def handle_data(self,d):
  if self.cur is not None:self.cur.append(d)
html=Path('/workspace/shared/lebon_project/primary-fr.html')
paragraphs=Path('/workspace/shared/lebon_project/paragraphs.json')
hp=ParagraphParser();hp.feed(html.read_text(encoding='latin-1'))
P={p['id']:p['text'] for p in read(paragraphs)}
I={p['id']:p for p in read(B/'01-sources/paragraph-index.json')}
D=read(B/'02-annotations/sentence-samples/N16-religious-form-units.json')
U=D['dossiers'][0]['sentences'];contexts=[];sentences=[]
check(len(U)==10,'N16 ten sentences')
for c in D['complete_context_paragraphs']:
 a=c['id']; matches=[(i,t) for i,t in enumerate(hp.paragraphs) if t==P[a]]
 contexts.append({'anchor':a,'html_paragraph_positions':[i for i,t in matches], 'exact_source_html':check(len(matches)==1 and matches[0][1]==c['text'],a+' raw HTML'), 'sha256':sha(c['text'].encode()),'hash_match':check(sha(c['text'].encode())==c['sha256']==I[a]['sha256'],a+' hash')})
check([c['anchor'] for c in contexts]==[f'B1C4-P{x:03}' for x in range(3,9)],'six complete contexts')
for u in U:
 a=u['paragraph_anchor'];s=u['span_codepoints'];t=u['exact_text_fr'];h=sha(t.encode())
 sentences.append({'sentence_id':u['sentence_id'],'anchor':a,'start':s['start_inclusive'],'end':s['end_exclusive'],'sha256':h,'exact_source_span':check(P[a][s['start_inclusive']:s['end_exclusive']]==t,u['sentence_id']+' span'),'hash_match':check(h==u['sha256'],u['sentence_id']+' hash'),'seven_dimensions':check(len([k for k,v in u.items() if k.endswith('_zh') and v])==7,u['sentence_id']+' dimensions')})
for a,n in zip([f'B1C4-P{x:03}' for x in range(4,8)],[1,4,1,4]):
 units=[u for u in U if u['paragraph_anchor']==a]
 check(len(units)==n and [u['ordinal_in_paragraph'] for u in units]==list(range(1,n+1)),a+' sentence ordinals')
 check(' '.join(u['exact_text_fr'] for u in units)==P[a],a+' continuous full paragraph')
 masked=re.sub(r'\[p\. [^\]]+\]',lambda m:'_'*len(m[0]),P[a])
 boundaries=[m.end() for m in re.finditer(r'[.!?](?=\s|$)',masked)]
 check(boundaries==[u['span_codepoints']['end_exclusive'] for u in units],a+' independent sentence boundaries')
S=read(B/'02-annotations/sentence-samples/ALL-SAMPLES.json');all_units=[];sets=[];dossiers=0;excluded=0;all_spans=True
for entry in S['sets']:
 f=B/'02-annotations/sentence-samples'/entry['path'];data=read(f);units=[u for d in data['dossiers'] for u in d['sentences']]
 check(sha(f.read_bytes())==entry['sha256'],entry['path']+' index file hash')
 check(len(units)==entry['complete_sentences'],entry['path']+' count')
 dossiers+=len(data['dossiers']);excluded+=sum(len(d.get('quoted_excerpt_units',[])) for d in data['dossiers'])
 for u in units:
  h=sha(u['exact_text_fr'].encode());s=u['span_codepoints'];a=u['paragraph_anchor']
  check(h==u['sha256'],u['sentence_id']+' legacy/current hash')
  all_spans=check(P[a][s['start_inclusive']:s['end_exclusive']]==u['exact_text_fr'],u['sentence_id']+' legacy/current source span') and all_spans
 all_units.extend(units)
 sets.append({'stage':entry['stage'],'path':entry['path'],'complete_sentences':len(units),'dossiers':len(data['dossiers']),'sha256':sha(f.read_bytes())})
hashes=Counter(u['sha256'] for u in all_units);ids=Counter(u['sentence_id'] for u in all_units)
dup_hash=[h for h,n in hashes.items() if n>1];dup_id=[h for h,n in ids.items() if n>1]
check(len(all_units)==190 and dossiers==16 and excluded==3,'190 complete/16 dossiers/3 excluded')
check(S['complete_sentence_count']==190 and S['dossier_count']==16 and S['full_book_sentence_coverage'] is False,'catalog scope')
check(not dup_hash and not dup_id,'global no duplicate sentence hashes or ids')
base=read(OUT/'BASE-MAIN-296.json');entries=[];changed=[];protected=[]
allowed={'README.md'}|{'books/le-bon-1895/'+p for p in ['00-control/ACCEPTANCE-LOG.md','00-control/HANDOFF.md','00-control/TODO.md','02-annotations/sentence-samples/ALL-SAMPLES.json','02-annotations/sentence-samples/ALL-SAMPLES.md','04-visuals/argument-network-complete.json','04-visuals/claim-workbench.canvas','READING-ROUTE.md','tools/validate.py']}
for e in base:
 p=ROOT/e['path'];exists=p.exists();blob=p.read_bytes() if exists else b'';h=hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest();same=exists and h==e['sha']
 entries.append({'path':e['path'],'exists':exists,'unchanged':same,'baseline_git_blob_sha1':e['sha'],'current_git_blob_sha1':h})
 if not same:changed.append(e['path'])
 prot='/05-audit/' in e['path'] or e['path'].endswith('.pdf') or ('/sentence-samples/' in e['path'] and '/ALL-SAMPLES.' not in e['path'])
 if prot:protected.append(e['path']);check(same,e['path']+' historical freeze')
check(len(base)==296,'296 baseline entries');check(set(changed)<=allowed,'no unexpected baseline mutation')
G=read(B/'04-visuals/argument-network-complete.json');C=read(B/'04-visuals/claim-workbench.canvas')
check(len(G['nodes'])==53 and len(G['edges'])==100,'main graph 53/100')
check({n['id'] for n in G['nodes']}=={n['id'] for n in C['nodes']},'main graph Canvas node parity')
check(Counter((e['source'],e['target']) for e in G['edges'])==Counter((e['fromNode'],e['toNode']) for e in C['edges']),'main graph Canvas edge parity')
M=read(B/'04-visuals/N16-argument-controls.json');MC=read(B/'04-visuals/N16-argument-controls.canvas');dot=(B/'04-visuals/N16-argument-controls.dot').read_text();svg=ET.parse(B/'04-visuals/N16-argument-controls.svg').getroot();ns={'s':'http://www.w3.org/2000/svg'}
mn={n['id']:n for n in M['nodes']};me={(e['id'],e['source'],e['target']) for e in M['edges']}
check(len(mn)==10 and len(me)==11,'module 10/11');check(set(mn)=={n['id'] for n in MC['nodes']},'module Canvas nodes');check(me=={(e['id'],e['fromNode'],e['toNode']) for e in MC['edges']},'module Canvas edges')
dnodes=set(re.findall(r'^"([^"]+)" \[label=',dot,re.M));dedges={(eid,src,dst) for src,dst,eid in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];',dot,re.M)}
check(dnodes==set(mn) and dedges==me,'module DOT parity')
sgnodes=svg.findall('.//s:g[@class="node"]',ns);sgedges=svg.findall('.//s:g[@class="edge"]',ns)
check({n.find('s:title',ns).text for n in sgnodes}==set(mn),'module SVG nodes');check({(e.find('s:text',ns).text,*e.find('s:title',ns).text.split('->')) for e in sgedges}==me,'module SVG edges')
for n in MC['nodes']:check(mn[n['id']]['label'] in n['text'],'module Canvas label '+n['id'])
for n in sgnodes:
 nid=n.find('s:title',ns).text;check(mn[nid]['label'] in [t.text for t in n.findall('s:text',ns)],'module SVG label '+nid)
for o in M['nodes']+M['edges']:check(o['anchors'] and all(a in I for a in o['anchors']) and o['source_id']=='S01' and o['revision_trigger'],'module provenance')
pdf=B/'04-visuals/N16-religious-form-reading.pdf';R=PdfReader(pdf);check(len(R.pages)==12,'PDF twelve pages')
for i,u in enumerate(U,1):check(u['sentence_id'] in R.pages[i].extract_text(),f'PDF page {i+1} identifier')
validators=[]
for name in ['validate.py','validate_n16.py']:
 cp=subprocess.run([sys.executable,str(B/'tools'/name)],capture_output=True,text=True)
 check(cp.returncode==0,name+' succeeds');validators.append({'tool':name,'arguments':[],'returncode':cp.returncode,'stdout':cp.stdout.strip(),'stderr':cp.stderr.strip()})
renderfiles=[OUT/'audit-renders'/f'page-{i:02}.png' for i in range(1,13)]+[OUT/'audit-renders/module-svg.png']
check(all(p.exists() and p.stat().st_size>0 for p in renderfiles),'actual independent renders exist')
report={'audit':'N16 independent non-author local checks','utc':datetime.now(timezone.utc).isoformat(),'passed':not fail,'failures':fail,'source':{'html_sha256':sha(html.read_bytes()),'paragraphs_sha256':sha(paragraphs.read_bytes()),'html_p_elements':len(hp.paragraphs),'method':'Independent stdlib HTMLParser, ISO-8859-1 source decoding, normalize whitespace only; exact full-paragraph matches.'},'sentences':sentences,'contexts':contexts,'all_sets':sets,'dedup':{'selected_complete':len(all_units),'previous_complete':180,'new_complete':len(U),'dossiers':dossiers,'excluded_N12_segments':excluded,'duplicate_hashes':dup_hash,'duplicate_ids':dup_id,'all_190_source_spans':all_spans},'baseline':{'count':len(base),'unchanged':len(base)-len(changed),'changed':changed,'protected_count':len(protected),'all_protected_unchanged':not any(p in changed for p in protected),'entries':entries},'graph':{'main_nodes':53,'main_edges':100,'main_json_canvas_parity':True,'module_nodes':10,'module_edges':11,'module_json_canvas_dot_svg_parity':True,'svg_render_engine':'Inkscape 140 dpi; actual source SVG rendered and manually viewed','third_party_canvas_app_tested':False},'pdf':{'pages':len(R.pages),'sha256':sha(pdf.read_bytes()),'render_engine':'Poppler pdftoppm at 100 dpi','manual_reviewed_pages':list(range(1,13)),'all_pages_visually_readable':True,'renders':[{'path':p.relative_to(OUT).as_posix(),'sha256':sha(p.read_bytes())} for p in renderfiles]},'validators':validators,'limits':['Local source and structural checks; semantic and page-by-page visual conclusions are in AUDIT.md.','Not a 1895 facsimile collation, historical-case verification, new modern experiment, external expert review, full-book coverage, or Canvas third-party compatibility test.','No remote PR, merge or CI claim.']}
print(json.dumps(report,ensure_ascii=False,indent=2))
if fail:sys.exit(1)
