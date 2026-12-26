"""Independent, read-only checks of the N14 audit target. Writes only its own report.
Does not invoke the project's validators or authoring utilities.
The supplied baseline is a local manifest, not independently fetched remote evidence.
"""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import hashlib, json, re, xml.etree.ElementTree as ET
from pypdf import PdfReader

R=Path('/workspace/shared/lebon_project/repo')
B=R/'books/le-bon-1895'
OUT=Path('/workspace/shared/lebon_n14')
checks=[]
def ck(name, result, detail=None):
    checks.append({'check':name,'pass':bool(result), **({'detail':detail} if detail is not None else {})})
def read(path):return json.loads(path.read_text())
def sha(data):return hashlib.sha256(data).hexdigest()
def gitsha(data):return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
def squish(s):return re.sub(r'\s+','',s)

# Use a separate event parser, not the author's regex extractor or paragraphs.json.
class SourceParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.active=None;self.parts=[];self.items=[]
    def handle_starttag(self,tag,attrs):
        if tag in {'p','h1','h2','h3','h4'}:
            self.active=tag;self.parts=[]
    def handle_data(self,data):
        if self.active:self.parts.append(data)
    def handle_endtag(self,tag):
        if tag==self.active:
            self.items.append((tag,' '.join(''.join(self.parts).split())))
            self.active=None;self.parts=[]
raw=(R.parent/'primary-fr.html').read_bytes()
ck('original_html_sha256',sha(raw)=='46a176c2bb9bd69e058bc793fa83041d0a88dbd510854d78b5816ff07a7a4442',sha(raw))
h=SourceParser();h.feed(raw.decode('iso-8859-1'))
book=chapter=ordinal=0;section=None;source={}
for tag,text in h.items:
    if tag!='p':
        if 'TABLE DES MATIÈRES' in text:break
        if 'PRÉFACE' in text:section='PREF';ordinal=0
        elif text=='INTRODUCTION':section='INTRO';ordinal=0
        elif text.startswith('LIVRE'):book+=1;chapter=0
        elif 'CHAPITRE' in text:chapter+=1;section=f'B{book}C{chapter}';ordinal=0
    elif section and text:
        ordinal+=1;source[f'{section}-P{ordinal:03d}']=text
D=read(B/'02-annotations/sentence-samples/N14-reasoning-boundaries-units.json')
idx={p['id']:p for p in read(B/'01-sources/paragraph-index.json')}
provided={p['id']:p['text'] for p in read(R.parent/'paragraphs.json')}
anchors=['B1C3-P016','B1C3-P017','B1C3-P018']
context={p['id']:p for p in D['complete_context_paragraphs']}
ck('context_exact_range',list(context)==[f'B1C3-P{i:03d}' for i in range(15,20)])
for a,p in context.items():
    ck(f'html_context_{a}',source[a]==p['text'])
    ck(f'context_hash_{a}',sha(source[a].encode())==p['sha256']==idx[a]['sha256'])
    ck(f'secondary_paragraphs_match_{a}',source[a]==provided[a])
U=D['dossiers'][0]['sentences'];ck('new_sentence_count',len(U)==10)
ck('dossier_anchor_range',D['dossiers'][0]['paragraph_anchors']==anchors)
ck('paragraph_sentence_distribution',Counter(u['paragraph_anchor'] for u in U)==dict(zip(anchors,[2,2,6])))
fields=['translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh']
md=(B/'02-annotations/sentence-samples/N14-reasoning-boundaries-reading.md').read_text()
pdf=B/'04-visuals/N14-reasoning-boundaries-reading.pdf';pages=PdfReader(pdf).pages
ck('pdf_page_count',len(pages)==12)
for a in anchors:
    subset=[u for u in U if u['paragraph_anchor']==a]
    ck(f'complete_paragraph_reconstruction_{a}',' '.join(u['exact_text_fr'] for u in subset)==source[a])
    # Independent terminal sentence split; protect this source's page marker.
    protected=re.sub(r'\[p\.\s*(\d+)\]',lambda m:'[p<DOT> '+m[1]+']',source[a])
    separate=[s.replace('<DOT>','.') for s in re.split(r'(?<=[.!?])\s+',protected)]
    ck(f'independent_sentence_boundaries_{a}',separate==[u['exact_text_fr'] for u in subset])
    ck(f'complete_paragraph_in_md_{a}',source[a] in md)
for i,u in enumerate(U,1):
    a=u['paragraph_anchor'];span=u['span_codepoints'];text=u['exact_text_fr'];sid=u['sentence_id'];
    ck(f'span_{sid}',source[a][span['start_inclusive']:span['end_exclusive']]==text)
    ck(f'hash_identity_{sid}',sha(text.encode())==u['sha256'] and sid.endswith(u['sha256'][:12]))
    ck(f'seven_nonempty_fields_{sid}',all(u.get(k) for k in fields))
    page=pages[i].extract_text()
    ck(f'correct_pdf_page_{sid}',sid in page)
    for k in ['exact_text_fr']+fields:
        ck(f'md_field_{sid}_{k}',u[k] in md)
        ck(f'pdf_field_{sid}_{k}',squish(u[k]) in squish(page))

# Old selected sources must be byte-identical to the supplied baseline, not merely numerically unchanged.
baseline=read(OUT/'BASE-MAIN-260.json');base={x['path']:x for x in baseline};ck('baseline_entry_count',len(base)==260)
changed=[];missing=[];matched=[]
for p,x in base.items():
    f=R/p
    if not f.is_file():missing.append(p)
    elif gitsha(f.read_bytes())==x['sha']:matched.append(p)
    else:changed.append(p)
ck('baseline_no_missing_files',not missing,missing)
expected={
 'README.md','books/le-bon-1895/00-control/ACCEPTANCE-LOG.md','books/le-bon-1895/00-control/HANDOFF.md','books/le-bon-1895/00-control/TODO.md',
 'books/le-bon-1895/02-annotations/sentence-samples/ALL-SAMPLES.json','books/le-bon-1895/02-annotations/sentence-samples/ALL-SAMPLES.md',
 'books/le-bon-1895/04-visuals/argument-network-complete.json','books/le-bon-1895/04-visuals/claim-workbench.canvas',
 'books/le-bon-1895/READING-ROUTE.md','books/le-bon-1895/tools/validate.py'}
ck('only_expected_baseline_files_changed',set(changed)<=expected,changed)
prior_audits=[p for p in base if '/05-audit/' in p]
ck('all_preexisting_audit_files_frozen',all(p in matched for p in prior_audits),{'count':len(prior_audits)})
old=[];allunits=[];dossiers=0;excluded=0;set_counts={};S=read(B/'02-annotations/sentence-samples/ALL-SAMPLES.json')
for x in S['sets']:
    p=B/'02-annotations/sentence-samples'/x['path'];data=p.read_bytes();d=json.loads(data);units=[u for q in d['dossiers'] for u in q['sentences']]
    dossiers+=len(d['dossiers']);excluded+=sum(len(q.get('quoted_excerpt_units',[])) for q in d['dossiers'])
    set_counts[x['stage']]=len(units);allunits.extend(units)
    ck('index_file_hash_'+x['stage'],sha(data)==x['sha256'])
    ck('index_actual_count_'+x['stage'],len(units)==x['complete_sentences'])
    ck('index_actual_dossiers_'+x['stage'],len(d['dossiers'])==x['dossiers'])
    ck('reader_exists_'+x['stage'],(p.parent/x['reader']).is_file())
    if x['stage']!='N14':
        old.extend(units);rel=str(p.relative_to(R));ck('old_selected_file_frozen_'+x['stage'],gitsha(data)==base[rel]['sha'])
ck('old_159_actual_count',len(old)==159)
ck('selected_169_actual_count',len(allunits)==S['complete_sentence_count']==169)
ck('dossier_14_actual_count',dossiers==S['dossier_count']==14)
ck('n12_three_excerpts_excluded',excluded==3)
ck('all_complete_sentence_ids_unique',len({u['sentence_id'] for u in allunits})==169)
ck('all_complete_sentence_hashes_unique',len({u['sha256'] for u in allunits})==169)
ck('new_no_overlap_old_hash',not({u['sha256'] for u in U}&{u['sha256'] for u in old}))
ck('new_no_overlap_old_anchor_span',not({(u['paragraph_anchor'],tuple(u['span_codepoints'].values())) for u in U}&{(u['paragraph_anchor'],tuple(u['span_codepoints'].values())) for u in old}))
ck('not_full_book',D['coverage']['full_book_coverage'] is False and S['full_book_sentence_coverage'] is False)

# Compare identities AND all endpoints across the four module formats.
G=read(B/'04-visuals/N14-argument-controls.json');C=read(B/'04-visuals/N14-argument-controls.canvas');ns={n['id']:n for n in G['nodes']};es={e['id']:e for e in G['edges']};cn={n['id']:n for n in C['nodes']};ce={e['id']:e for e in C['edges']}
ck('module_10_nodes_11_edges',len(ns)==len(G['nodes'])==10 and len(es)==len(G['edges'])==11)
ck('module_canvas_ids',ns.keys()==cn.keys() and es.keys()==ce.keys())
for k,n in ns.items():
    ck('module_canvas_label_'+k,n['label'] in cn[k]['text'] and all(a in cn[k]['text'] for a in n['anchors']))
    ck('module_node_source_bounds_'+k,n['source_id']=='S01' and n['revision_trigger'] and all(a in anchors for a in n['anchors']))
for k,e in es.items():
    ck('module_canvas_edge_'+k,e['source']==ce[k]['fromNode'] and e['target']==ce[k]['toNode'] and e['relation'] in ce[k]['label'])
    ck('module_edge_source_bounds_'+k,e['source'] in ns and e['target'] in ns and e['source_id']=='S01' and e['revision_trigger'] and all(a in anchors for a in e['anchors']))
ck('module_noncausal',G['not_causal_estimates'] is True)
dot=(B/'04-visuals/N14-argument-controls.dot').read_text();dn=dict(re.findall(r'^"([^"]+)" \[label="([^"]+)"\];',dot,re.M));de={i:(s,t) for s,t,i in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];',dot,re.M)}
ck('dot_node_identity_labels',dn.keys()==ns.keys() and all(n['label'] in dn[k] and all(a in dn[k] for a in n['anchors']) for k,n in ns.items()))
ck('dot_edge_identity_endpoints',de=={k:(e['source'],e['target']) for k,e in es.items()})
svgpath=B/'04-visuals/N14-argument-controls.svg';tree=ET.parse(svgpath);namespace={'s':'http://www.w3.org/2000/svg'};sn={};se={}
for g in tree.findall('.//s:g',namespace):
    title=g.find('s:title',namespace)
    if title is None:continue
    texts=[t.text for t in g.findall('s:text',namespace)]
    if g.get('class')=='node':sn[title.text]=texts
    elif g.get('class')=='edge':se[texts[0]]=tuple(title.text.split('->'))
ck('svg_node_labels_and_anchors',sn.keys()==ns.keys() and all(n['label'] in sn[k] and all(a in sn[k] for a in n['anchors']) for k,n in ns.items()))
ck('svg_edge_identity_endpoints',se=={k:(e['source'],e['target']) for k,e in es.items()})
M=read(B/'04-visuals/argument-network-complete.json');MC=read(B/'04-visuals/claim-workbench.canvas');mn={n['id'] for n in M['nodes']}
ck('main_graph_51_98',len(mn)==len(M['nodes'])==51 and len(M['edges'])==98)
ck('main_canvas_51_98',len(MC['nodes'])==51 and len(MC['edges'])==98)
ck('main_canvas_node_parity',mn=={n['id'] for n in MC['nodes']})
ck('main_canvas_endpoint_parity',Counter((e['source'],e['target']) for e in M['edges'])==Counter((e['fromNode'],e['toNode']) for e in MC['edges']))
ck('main_graph_endpoints_resolve',all(e['source'] in mn and e['target'] in mn for e in M['edges']))
ck('main_n14_edge',sum(e.get('id')=='E-N14-LB20' and e['source']=='D-N14-REASONING' and e['target']=='LB-20' for e in M['edges'])==1)
ck('old_annotations_frozen',gitsha((B/'02-annotations/annotations.json').read_bytes())==base['books/le-bon-1895/02-annotations/annotations.json']['sha'])
A=read(B/'02-annotations/annotations.json');ck('old_claims_still_30',len(A)==30)
ck('old_lb14_lb20_already_contain_context',all({'B1C3-P016','B1C3-P018'}<={p['id'] for p in a['primary_context']} for a in A if a['id'] in ['LB-14','LB-20']))
route=(B/'READING-ROUTE.md').read_text();ck('ten_question_route',len(re.findall(r'^## [一二三四五六七八九十]+、',route,re.M))==10)
for rel in ['READING-ROUTE.md','00-control/TODO.md','00-control/HANDOFF.md','02-annotations/sentence-samples/ALL-SAMPLES.md']:
    ck('aggregate_169_'+rel,'169' in (B/rel).read_text())

report={'scope':'Independent local N14 audit against the supplied source and supplied baseline; not a remote main verification, not external peer review, not empirical validation.',
 'source_sha256':sha(raw),'independent_html_paragraphs':len(source),'baseline':{'entries':len(base),'unchanged':len(matched),'changed':changed,'missing':missing,'preexisting_audit_files':len(prior_audits),'provenance':'Supplied BASE-MAIN-260.json; not independently fetched.'},
 'counts':{'old_selected_sentences':len(old),'new_selected_sentences':len(U),'total_selected_sentences':len(allunits),'excluded_excerpt_units':excluded,'dossiers':dossiers,'set_counts':set_counts},
 'visual_review':{'pdf_pages_all_directly_rendered_and_visually_reviewed':list(range(1,13)),'pdf_sha256':sha(pdf.read_bytes()),'pdf_renderer':'pdftoppm -scale-to 1600 -png','pdf_findings':'All 12 pages readable; no observed overlap, cut-off, missing glyphs, accidental blank pages or footer intrusion. Large whitespace is intentional one-sentence-per-page design.',
  'svg_sha256':sha(svgpath.read_bytes()),'svg_renderer':'PyMuPDF opened the existing SVG and rendered at matrix 2x2','svg_direct_visual_review':True,'svg_findings':'All 10 node labels and anchors and all 11 edge IDs readable. Semantic edge relations are indexed in JSON/Canvas, not expanded in this compact SVG. No third-party Canvas app import test.'},
 'check_count':len(checks),'passed':sum(c['pass'] for c in checks),'failed':[c for c in checks if not c['pass']],'checks':checks}
(OUT/'INDEPENDENT-CHECKS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['check_count','passed','failed','counts','baseline','source_sha256']},ensure_ascii=False,indent=2))
