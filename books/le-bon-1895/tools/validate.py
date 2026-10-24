"""Local integrity checks. Does not assert empirical truth, peer review, or GitHub CI success."""
from pathlib import Path
import json,hashlib,argparse
parser=argparse.ArgumentParser();parser.add_argument("--output",help="New report path relative to book root; refuses to replace existing files")
args=parser.parse_args()
B=Path(__file__).resolve().parents[1]
A=json.loads((B/'02-annotations/annotations.json').read_text())
I={p['id']:p for p in json.loads((B/'01-sources/paragraph-index.json').read_text())}
assert len(A)==30 and {a['id'] for a in A}=={f'LB-{i:02d}' for i in range(1,31)}
for c in A:
 assert all(x in I for x in c['anchors']),c['id']
 assert any(c['quote_fr'] in p['text'] for p in c['primary_context']),c['id']
 assert c['revision_trigger'] and c['verdict'] and c['confidence']
 for p in c['primary_context']:
  assert hashlib.sha256(p['text'].encode()).hexdigest()==p['sha256']==I[p['id']]['sha256'],p['id']
G=json.loads((B/'04-visuals/argument-network-complete.json').read_text());N={n['id'] for n in G['nodes']}
assert len(N)==len(G['nodes'])==42
for n in G['nodes']:
 if n['kind']=='annotation':
  c=next(x for x in A if x['id']==n['id']);assert n['verdict']==c['verdict'] and n['label']==c['title'] and n['anchors']==c['anchors']
assert all(e['source'] in N and e['target'] in N and e['type'] for e in G['edges'])
C=json.loads((B/'04-visuals/claim-workbench.canvas').read_text());CN={n['id'] for n in C['nodes']}
assert CN==N
for n in C['nodes']:
 if n['id'].startswith('LB-'):
  c=next(x for x in A if x['id']==n['id']);assert c['title'] in n['text'] and c['verdict'] in n['text']
assert all(e['fromNode'] in CN and e['toNode'] in CN for e in C['edges'])
assert len({e['id'] for e in C['edges']})==len(C['edges'])
assert all(n['width']>0 and n['height']>0 for n in C['nodes'])
assert all(n['type'] in {'text','link'} for n in C['nodes'])
report={'claims':len(A),'all_quotes_exact':True,'all_context_hashes_match_index':True,'all_anchors_resolve':True,'revision_triggers':30,'graph_nodes':len(N),'graph_edges':len(G['edges']),'canvas_structure_checks':True,'pdf_sha256':hashlib.sha256((B/'04-visuals/annotated-reader-30.pdf').read_bytes()).hexdigest(),'limits':'Local integrity only. Canvas not tested inside third-party apps; source truth and visual layout require separate review. No external CI claim.'}
if args.output:
 p=(B/args.output).resolve()
 if not p.is_relative_to((B/'05-audit').resolve()):raise ValueError('Report must be within 05-audit')
 if p.exists():raise FileExistsError('Refusing to overwrite an existing audit report')
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False))
