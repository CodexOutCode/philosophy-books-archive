"""Read-only N12 sentence/excerpt, source, graph, and reader checks."""
from pathlib import Path
import json,hashlib
from pypdf import PdfReader
B=Path(__file__).resolve().parents[1];read=lambda p:json.loads((B/p).read_text())
D=read('02-annotations/sentence-samples/N12-jury-evidence-units.json');d=D['dossiers'][0];U=d['sentences'];Q=d['quoted_excerpt_units'];M={u['sentence_id']:u for u in U+Q};T={p['id']:p for p in D['complete_context_paragraphs']};I={p['id']:p for p in read('01-sources/paragraph-index.json')}
assert len(U)==16 and len(Q)==3 and len(M)==19 and len(d['reading_order'])==19
assert all(u['unit_type']=='complete_sentence' for u in U) and all(u['unit_type']=='quoted_excerpt_segment' for u in Q)
for u in U+Q:
 p=T[u['paragraph_anchor']]['text'];s=u['span_codepoints'];assert p[s['start_inclusive']:s['end_exclusive']]==u['exact_text_fr'];assert hashlib.sha256(u['exact_text_fr'].encode()).hexdigest()==u['sha256'];assert len([k for k in u if k.endswith('_zh') and u[k]])==7
for a in d['paragraph_anchors']:assert ' '.join(M[k]['exact_text_fr'] for k in d['reading_order'] if M[k]['paragraph_anchor']==a)==' '.join(T[a]['text'].split())
assert sum(u['exact_text_fr'].count('...') for u in Q)==2
for p in D['complete_context_paragraphs']:assert hashlib.sha256(p['text'].encode()).hexdigest()==p['sha256']==I[p['id']]['sha256']
S=read('02-annotations/sentence-samples/ALL-SAMPLES.json');assert sum(x['complete_sentences'] for x in S['sets'])==S['complete_sentence_count'] and S['complete_sentence_count']>=144
for x in S['sets']:assert hashlib.sha256((B/'02-annotations/sentence-samples'/x['path']).read_bytes()).hexdigest()==x['sha256']
G=read('04-visuals/N12-argument-controls.json');C=read('04-visuals/N12-argument-controls.canvas');N={n['id'] for n in G['nodes']};assert len(N)==12 and len(G['edges'])==12
assert N=={n['id'] for n in C['nodes']};assert {e['id'] for e in G['edges']}=={e['id'] for e in C['edges']}
for x in G['nodes']+G['edges']:assert x['anchors'] and all(a in I for a in x['anchors']) and x['source_id'] and x['revision_trigger']
P=PdfReader(B/'04-visuals/N12-jury-evidence-reading.pdf');assert len(P.pages)==21,len(P.pages)
for i,k in enumerate(d['reading_order'],1):assert k in P.pages[i].extract_text()
print(json.dumps({'new_complete_sentences':16,'excerpt_segments_not_counted':3,'stage_selected_total':144,'current_selected_total':S['complete_sentence_count'],'continuous_paragraphs':4,'complete_context_paragraphs':len(T),'new_module_nodes':12,'new_module_edges':12,'pdf_pages':21,'sentence_hash_spans':True,'limits':'Structural checks, not automatic semantic or visual proof; excerpts retain source ellipses.'},ensure_ascii=False))
