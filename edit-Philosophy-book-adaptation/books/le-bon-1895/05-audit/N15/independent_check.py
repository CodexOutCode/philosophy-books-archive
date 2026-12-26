#!/usr/bin/env python3
"""Read-only independent N15 check. Writes reports only outside the repository.
This checks integrity, not semantic truth, external peer review, app imports or CI.
"""
from pathlib import Path
import json, hashlib, re, html, collections, subprocess, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pypdf import PdfReader
from PIL import Image, ImageChops
R=Path('/workspace/shared/lebon_project/repo')
B=R/'books/le-bon-1895'
W=Path('/workspace/shared/lebon_n15')
P=Path('/workspace/shared/lebon_project')
J=lambda p:json.loads(p.read_text())
H=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
GIT=lambda raw:hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
fail=[]
def check(name,ok,detail=None):
 if not ok: fail.append({'check':name,'detail':detail})
 return bool(ok)

# Independently recover section anchors and full p text from the source HTML.
# Whitespace collapse and page labels deliberately match the documented source policy.
s=(P/'primary-fr.html').read_text(encoding='latin1')
clean=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t))).strip()
book=chapter=ordinal=0; section='FRONT'; raw={}
for m in re.finditer(r'<(h[1-4]|p)\b([^>]*)>(.*?)</\1>',s,re.S):
 tag,attrs,body=m.groups();t=clean(body)
 if tag.startswith('h'):
  if 'TABLE DES MATIÈRES' in t:break
  if 'PRÉFACE' in t:section='PREF';ordinal=0
  elif t=='INTRODUCTION':section='INTRO';ordinal=0
  elif t.startswith('LIVRE'):book+=1;chapter=0
  elif 'CHAPITRE' in t:chapter+=1;section=f'B{book}C{chapter}';ordinal=0
 elif section!='FRONT' and t:
  ordinal+=1;raw[f'{section}-P{ordinal:03d}']=t
paras={p['id']:p['text'] for p in J(P/'paragraphs.json')}
index={p['id']:p for p in J(B/'01-sources/paragraph-index.json')}
check('source HTML and paragraphs agree',all(raw.get(a)==t for a,t in paras.items()))
D=J(B/'02-annotations/sentence-samples/N15-morality-conditions-units.json')
U=D['dossiers'][0]['sentences']; context=D['complete_context_paragraphs']
check('N15 sentence count',len(U)==11)
check('seven context anchors', [p['id'] for p in context]==[f'B1C2-P{i:03d}' for i in range(55,62)])
context_results=[]
for p in context:
 a=p['id']; exact=check(a+' full context',p['text']==raw.get(a)==paras.get(a))
 hs=check(a+' full context hash',H(p['text'])==p['sha256']==index[a]['sha256'])
 context_results.append({'anchor':a,'exact_source_html':exact,'sha256':H(p['text']),'hash_match':hs})
fields=['translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh']
unit_results=[]
for u in U:
 a=u['paragraph_anchor'];sp=u['span_codepoints'];start,end=sp['start_inclusive'],sp['end_exclusive'];txt=u['exact_text_fr']
 exact=check(u['sentence_id']+' source span',raw[a][start:end]==txt)
 hs=check(u['sentence_id']+' hash',H(txt)==u['sha256'] and u['sentence_id'].endswith(H(txt)[:12]))
 check(u['sentence_id']+' seven nonempty fields',all(isinstance(u.get(k),str) and u[k].strip() for k in fields))
 unit_results.append({'sentence_id':u['sentence_id'],'anchor':a,'start':start,'end':end,'sha256':H(txt),'exact_source_span':exact,'hash_match':hs})
for a,n in [('B1C2-P055',2),('B1C2-P060',4),('B1C2-P061',5)]:
 group=[u for u in U if u['paragraph_anchor']==a]
 check(a+' complete selected paragraph',len(group)==n and ' '.join(u['exact_text_fr'] for u in group)==raw[a])
 check(a+' ordered sentences',[u['ordinal_in_paragraph'] for u in group]==list(range(1,n+1)))
check('two groups declared','两组连续句群' in D['limits_zh'] and '非无缝' in D['limits_zh'])

# All sets, not just the new one: independent sentence-level hash, exact spans, uniqueness.
S=J(B/'02-annotations/sentence-samples/ALL-SAMPLES.json')
allunits=[];set_results=[];dossier_total=0;excluded=[]
for entry in S['sets']:
 path=B/'02-annotations/sentence-samples'/entry['path'];d=J(path)
 check(entry['path']+' file hash',H(path.read_bytes())==entry['sha256'])
 units=[u for ds in d['dossiers'] for u in ds['sentences']]
 for ds in d['dossiers']:excluded+=ds.get('quoted_excerpt_units',[])
 dossier_total+=len(d['dossiers'])
 check(entry['path']+' sentence count',len(units)==entry['complete_sentences'])
 for u in units:
  txt=u['exact_text_fr'];a=u['paragraph_anchor'];sp=u['span_codepoints']
  check(u['sentence_id']+' all-set exact span',paras[a][sp['start_inclusive']:sp['end_exclusive']]==txt)
  check(u['sentence_id']+' all-set hash',H(txt)==u['sha256'])
 allunits+=units
 set_results.append({'stage':entry['stage'],'path':entry['path'],'sentence_count':len(units),'dossier_count':len(d['dossiers']),'sha256':H(path.read_bytes())})
dup_hash=[k for k,v in collections.Counter(u['sha256'] for u in allunits).items() if v>1]
dup_ids=[k for k,v in collections.Counter(u['sentence_id'] for u in allunits).items() if v>1]
check('180 selected, 15 dossiers',len(allunits)==S['complete_sentence_count']==180 and dossier_total==S['dossier_count']==15)
check('169 prior plus 11 new',len(allunits)-len(U)==169)
check('sentence hashes unique',not dup_hash,dup_hash);check('sentence IDs unique',not dup_ids,dup_ids)
check('N12 three excluded units',len(excluded)==3)
check('excluded not in complete count',all(x.get('sentence_id') not in {u['sentence_id'] for u in allunits} for x in excluded))

# Baseline blob preservation, including every earlier audit and PDF.
base=J(W/'BASE-MAIN-278.json');check('baseline has 278 files',len(base)==278)
base_results=[]
for row in base:
 p=R/row['path'];exists=p.exists();same=exists and GIT(p.read_bytes())==row['sha']
 base_results.append({'path':row['path'],'unchanged':same,'exists':exists,'baseline_git_blob_sha1':row['sha'],'current_git_blob_sha1':GIT(p.read_bytes()) if exists else None})
 check(row['path']+' present',exists)
protected=[r for r in base_results if '/05-audit/' in r['path'] or r['path'].endswith('.pdf') or ('/sentence-samples/' in r['path'] and r['path'].endswith('units.json')) or r['path'].endswith('/02-annotations/annotations.json')]
check('earlier audit, PDF, samples, claims unchanged',all(r['unchanged'] for r in protected),[r['path'] for r in protected if not r['unchanged']])
A=J(B/'02-annotations/annotations.json');check('30 claims unchanged count',len(A)==30)

# Main graph and module four-format topology/content parity.
main=J(B/'04-visuals/argument-network-complete.json');canvas=J(B/'04-visuals/claim-workbench.canvas')
check('main 52/99',len(main['nodes'])==52 and len(main['edges'])==99)
check('main canvas node parity',{n['id'] for n in main['nodes']}=={n['id'] for n in canvas['nodes']})
check('main canvas edge parity',collections.Counter((e['source'],e['target']) for e in main['edges'])==collections.Counter((e['fromNode'],e['toNode']) for e in canvas['edges']))
m=J(B/'04-visuals/N15-argument-controls.json');c=J(B/'04-visuals/N15-argument-controls.canvas');dt=(B/'04-visuals/N15-argument-controls.dot').read_text()
root=ET.parse(B/'04-visuals/N15-argument-controls.svg').getroot();ns={'s':'http://www.w3.org/2000/svg'}
svg_nodes=[g for g in root.findall('.//s:g',ns) if g.get('class')=='node'];svg_edges=[g for g in root.findall('.//s:g',ns) if g.get('class')=='edge']
N={n['id'] for n in m['nodes']};E={(e['id'],e['source'],e['target']) for e in m['edges']}
check('module 10/11',len(N)==10 and len(E)==11)
check('canvas node parity',N=={n['id'] for n in c['nodes']});check('canvas edge parity',E=={(e['id'],e['fromNode'],e['toNode']) for e in c['edges']})
check('DOT node parity',N==set(re.findall(r'^"([^"]+)" \[label=',dt,re.M)))
check('DOT edge parity',E=={(eid,src,tgt) for src,tgt,eid in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];',dt,re.M)})
check('SVG node parity',N=={g.find('s:title',ns).text for g in svg_nodes})
svgE={(g.find('s:text',ns).text,*g.find('s:title',ns).text.split('->')) for g in svg_edges}
check('SVG edge parity',E==svgE)
for node in m['nodes']:
 cn=next(x for x in c['nodes'] if x['id']==node['id']);sg=next(g for g in svg_nodes if g.find('s:title',ns).text==node['id']);st=' '.join(t.text or '' for t in sg.findall('s:text',ns))
 check(node['id']+' label canvas/SVG',node['label'] in cn['text'] and node['label'] in st)
for item in m['nodes']+m['edges']:
 check(item['id']+' evidence control',bool(item['source_id']) and bool(item['revision_trigger']) and all(a in paras for a in item['anchors']))

# PDF text parity is supplementary to the separately performed full-page visual review.
pdfpath=B/'04-visuals/N15-morality-conditions-reading.pdf';pdf=PdfReader(pdfpath)
check('PDF 13 pages',len(pdf.pages)==13)
norm=lambda t:re.sub(r'\s+','',t)
pdf_checks=[]
for i,u in enumerate(U,1):
 tx=norm(pdf.pages[i].extract_text());fr=norm(u['exact_text_fr']) in tx;zh=all(norm(u[k]) in tx for k in fields)
 check(u['sentence_id']+' PDF text parity',fr and zh and u['sentence_id'] in pdf.pages[i].extract_text())
 pdf_checks.append({'page':i+1,'sentence_id':u['sentence_id'],'exact_french_normalized':fr,'all_seven_fields_normalized':zh})
md=(B/'02-annotations/sentence-samples/N15-morality-conditions-reading.md').read_text()
check('Markdown all sentences fields context',all(u['exact_text_fr'] in md and all(u[k] in md for k in fields) for u in U) and all(p['text'] in md for p in context))
page_records=[]
for i in range(1,14):
 f=W/f'audit-renders/final-page-{i:02d}.png';old=W/f'audit-renders/page-{i:02d}.png'
 check('final page raster '+str(i),f.exists())
 changed=None
 if f.exists() and old.exists():
  a=Image.open(f).convert('RGB');b=Image.open(old).convert('RGB');changed=ImageChops.difference(a,b).getbbox() is not None
 page_records.append({'page':i,'png':str(f.relative_to(W)),'png_sha256':H(f.read_bytes()),'changed_from_first_render':changed})
validators={}
for script in ['validate.py','validate_n15.py']:
 r=subprocess.run(['python',str(B/'tools'/script)],capture_output=True,text=True)
 check(script+' exit success',r.returncode==0,r.stderr)
 validators[script]={'exit_code':r.returncode,'stdout':json.loads(r.stdout) if r.returncode==0 else r.stdout,'stderr':r.stderr}
result={'audit':'N15 independent local checks','utc':datetime.now(timezone.utc).isoformat(),'passed':not fail,'failures':fail,
'source':{'html_sha256':H((P/'primary-fr.html').read_bytes()),'paragraphs_sha256':H((P/'paragraphs.json').read_bytes()),'reconstructed_paragraphs':len(raw)},
'sentences':unit_results,'contexts':context_results,'all_sets':set_results,'dedup':{'selected_complete':len(allunits),'dossiers':dossier_total,'excluded_N12_segments':len(excluded),'duplicate_hashes':dup_hash,'duplicate_ids':dup_ids},
'baseline':{'count':len(base_results),'unchanged':sum(r['unchanged'] for r in base_results),'changed':[r['path'] for r in base_results if not r['unchanged']],'protected_count':len(protected),'all_protected_unchanged':all(r['unchanged'] for r in protected),'entries':base_results},
'graph':{'main_nodes':len(main['nodes']),'main_edges':len(main['edges']),'module_nodes':len(N),'module_edges':len(E),'formats_checked':['JSON','Canvas','DOT','SVG'],'application_import_tested':False},
'pdf':{'sha256':H(pdfpath.read_bytes()),'pages':len(pdf.pages),'text_checks':pdf_checks,'raster_checks':page_records,'visual_review':'See AUDIT.md. Script does not infer visual readability.'},'validators':validators,
'limits':['Local structural and byte-integrity checks only. Content and per-page visual review separately documented in AUDIT.md.','No third-party app compatibility, modern empirical evidence, external peer review or remote PR/CI acceptance asserted.']}
(W/'INDEPENDENT-CHECKS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'passed':not fail,'failures':fail,'selected':len(allunits),'dossiers':dossier_total,'baseline_unchanged':result['baseline']['unchanged'],'protected':len(protected)},ensure_ascii=False))
raise SystemExit(bool(fail))
