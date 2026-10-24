"""Read-only N32 sentence, graph and reader integrity checks."""
from pathlib import Path
import json,hashlib
from pypdf import PdfReader
B=Path(__file__).resolve().parents[1]
read=lambda p:json.loads((B/p).read_text())
D=read('02-annotations/sentence-samples/N32-method-range-units.json');I={p['id']:p for p in read('01-sources/paragraph-index.json')};T={p['id']:p for p in D['complete_context_paragraphs']};U=[s for d in D['dossiers'] for s in d['sentences']]
assert len(U)==24
for u in U:
 p=T[u['paragraph_anchor']]['text'];s=u['span_codepoints'];assert p[s['start_inclusive']:s['end_exclusive']]==u['exact_text_fr'];assert hashlib.sha256(u['exact_text_fr'].encode()).hexdigest()==u['sha256'];assert len([k for k in u if k.endswith('_zh') and u[k]])==7
for a in [a for d in D['dossiers'] for a in d['paragraph_anchors']]:
 assert ' '.join(u['exact_text_fr'] for u in U if u['paragraph_anchor']==a)==' '.join(T[a]['text'].split())
for p in D['complete_context_paragraphs']:assert hashlib.sha256(p['text'].encode()).hexdigest()==p['sha256']==I[p['id']]['sha256']
S=read('02-annotations/sentence-samples/ALL-SAMPLES.json');assert sum(x['complete_sentences'] for x in S['sets'])==S['complete_sentence_count'] and S['complete_sentence_count']>=458
for x in S['sets']:assert hashlib.sha256((B/'02-annotations/sentence-samples'/x['path']).read_bytes()).hexdigest()==x['sha256']
G=read('04-visuals/N32-argument-controls.json');C=read('04-visuals/N32-argument-controls.canvas');N={n['id'] for n in G['nodes']};assert len(N)==9 and len(G['edges'])==8
assert N=={n['id'] for n in C['nodes']};assert {e['id'] for e in G['edges']}=={e['id'] for e in C['edges']}
for x in G['nodes']+G['edges']:assert x['anchors'] and all(a in I for a in x['anchors']) and x['source_id'] and x['revision_trigger']
P=PdfReader(B/'04-visuals/N32-method-range-reading.pdf');assert len(P.pages)==26
for i,u in enumerate(U,1):assert u['sentence_id'] in P.pages[i].extract_text()
print(json.dumps({'new_complete_sentences':24,'stage_selected_total':458,'current_selected_total':S['complete_sentence_count'],'selected_paragraphs':7,'complete_context_paragraphs':len(D['complete_context_paragraphs']),'new_module_nodes':9,'new_module_edges':8,'pdf_pages':26,'sentence_hash_spans':True,'limits':'Structural checks, not automatic semantic or visual proof.'},ensure_ascii=False))
