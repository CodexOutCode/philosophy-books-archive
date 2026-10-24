"""Read-only N10 sentence, graph and reader integrity checks."""
from pathlib import Path
import json,hashlib
from pypdf import PdfReader
B=Path(__file__).resolve().parents[1]
read=lambda p:json.loads((B/p).read_text())
D=read('02-annotations/sentence-samples/N10-classification-units.json');I={p['id']:p for p in read('01-sources/paragraph-index.json')};T={p['id']:p for p in D['complete_context_paragraphs']};U=D['dossiers'][0]['sentences']
assert len(U)==13
for u in U:
 p=T[u['paragraph_anchor']]['text'];s=u['span_codepoints'];assert p[s['start_inclusive']:s['end_exclusive']]==u['exact_text_fr'];assert hashlib.sha256(u['exact_text_fr'].encode()).hexdigest()==u['sha256'];assert len([k for k in u if k.endswith('_zh') and u[k]])==7
for a in D['dossiers'][0]['paragraph_anchors']:
 assert ' '.join(u['exact_text_fr'] for u in U if u['paragraph_anchor']==a)==' '.join(T[a]['text'].split())
for p in D['complete_context_paragraphs']:assert hashlib.sha256(p['text'].encode()).hexdigest()==p['sha256']==I[p['id']]['sha256']
S=read('02-annotations/sentence-samples/ALL-SAMPLES.json');assert sum(x['complete_sentences'] for x in S['sets'])==S['complete_sentence_count'] and S['complete_sentence_count']>=113
for x in S['sets']:assert hashlib.sha256((B/'02-annotations/sentence-samples'/x['path']).read_bytes()).hexdigest()==x['sha256']
G=read('04-visuals/N10-argument-controls.json');C=read('04-visuals/N10-argument-controls.canvas');N={n['id'] for n in G['nodes']};assert len(N)==12 and len(G['edges'])==12
assert N=={n['id'] for n in C['nodes']};assert {e['id'] for e in G['edges']}=={e['id'] for e in C['edges']}
for x in G['nodes']+G['edges']:assert x['anchors'] and all(a in I or a=='B3C1-T01' for a in x['anchors']) and x['source_id'] and x['revision_trigger']
P=PdfReader(B/'04-visuals/N10-classification-reading.pdf');assert len(P.pages)==16
for i,u in enumerate(U,1):assert u['sentence_id'] in P.pages[i].extract_text()
print(json.dumps({'new_complete_sentences':13,'stage_selected_total':113,'current_selected_total':S['complete_sentence_count'],'continuous_paragraphs':6,'complete_context_paragraphs':len(D['complete_context_paragraphs']),'new_module_nodes':12,'new_module_edges':12,'pdf_pages':16,'sentence_hash_spans':True,'limits':'Structural checks, not automatic semantic or visual proof.'},ensure_ascii=False))

T=read('01-sources/N10-CLASSIFICATION-TABLE.json');assert T['between']==['B3C1-P007','B3C1-P008'] and len(T['rows'])==5;assert hashlib.sha256(T['raw_html'].encode()).hexdigest()==T['raw_html_utf8_sha256'];assert 'B3C1-T01' in P.pages[14].extract_text()

old=read('01-sources/classification-table.json');assert T['id']==old['id'];assert [[' '.join(c.split()) for c in r] for r in old['rows']]==[r['cells_exact_whitespace_normalized'] for r in T['rows']];assert hashlib.sha256((B/'01-sources/classification-table.json').read_bytes()).hexdigest()==T['existing_file_sha256']
