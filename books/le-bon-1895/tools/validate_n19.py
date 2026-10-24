"""Read-only N19 sentence, graph and reader integrity checks."""
from pathlib import Path
import json,hashlib
from pypdf import PdfReader
B=Path(__file__).resolve().parents[1]
read=lambda p:json.loads((B/p).read_text())
D=read('02-annotations/sentence-samples/N19-parliament-limits-units.json');I={p['id']:p for p in read('01-sources/paragraph-index.json')};T={p['id']:p for p in D['complete_context_paragraphs']};U=D['dossiers'][0]['sentences']
assert len(U)==11
for u in U:
 p=T[u['paragraph_anchor']]['text'];s=u['span_codepoints'];assert p[s['start_inclusive']:s['end_exclusive']]==u['exact_text_fr'];assert hashlib.sha256(u['exact_text_fr'].encode()).hexdigest()==u['sha256'];assert len([k for k in u if k.endswith('_zh') and u[k]])==7
for a in D['dossiers'][0]['paragraph_anchors']:
 assert ' '.join(u['exact_text_fr'] for u in U if u['paragraph_anchor']==a)==' '.join(T[a]['text'].split())
for p in D['complete_context_paragraphs']:assert hashlib.sha256(p['text'].encode()).hexdigest()==p['sha256']==I[p['id']]['sha256']
S=read('02-annotations/sentence-samples/ALL-SAMPLES.json');assert sum(x['complete_sentences'] for x in S['sets'])==S['complete_sentence_count'] and S['complete_sentence_count']>=224
for x in S['sets']:assert hashlib.sha256((B/'02-annotations/sentence-samples'/x['path']).read_bytes()).hexdigest()==x['sha256']
G=read('04-visuals/N19-argument-controls.json');C=read('04-visuals/N19-argument-controls.canvas');N={n['id'] for n in G['nodes']};assert len(N)==10 and len(G['edges'])==11
assert N=={n['id'] for n in C['nodes']};assert {e['id'] for e in G['edges']}=={e['id'] for e in C['edges']}
for x in G['nodes']+G['edges']:assert x['anchors'] and all(a in I for a in x['anchors']) and x['source_id'] and x['revision_trigger']
P=PdfReader(B/'04-visuals/N19-parliament-limits-reading.pdf');assert len(P.pages)==15
for i,u in enumerate(U,1):assert u['sentence_id'] in P.pages[i].extract_text()
print(json.dumps({'new_complete_sentences':11,'stage_selected_total':224,'current_selected_total':S['complete_sentence_count'],'continuous_paragraphs':5,'complete_context_paragraphs':len(D['complete_context_paragraphs']),'new_module_nodes':10,'new_module_edges':11,'pdf_pages':15,'sentence_hash_spans':True,'limits':'Structural checks, not automatic semantic or visual proof.'},ensure_ascii=False))

R=read("02-annotations/revisions/N19-CLAIM-REVISIONS.json");AA={x["id"]:x for x in read("02-annotations/annotations.json")}
assert len(R["changes"])==2 and {x["id"] for x in R["changes"]}=={"LB-14","LB-29"}
for x in R["changes"]: assert AA[x["id"]]==x["after"]
assert D["footnote_context"]["text_fr"]==T["B3C5-P073"]["text"]
