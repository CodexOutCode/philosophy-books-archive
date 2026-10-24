"""Refresh derivative claim payloads without changing curated edge semantics."""
from pathlib import Path
import json
B=Path(__file__).resolve().parents[1];V=B/'04-visuals'
A={c['id']:c for c in json.loads((B/'02-annotations/annotations.json').read_text())}
p=V/'argument-network-complete.json';G=json.loads(p.read_text())
for n in G['nodes']:
 if n['id'] in A:
  c=A[n['id']];n.update(label=c['title'],anchors=c['anchors'],verdict=c['verdict'])
p.write_text(json.dumps(G,ensure_ascii=False,indent=2))
p=V/'claim-workbench.canvas';C=json.loads(p.read_text())
for n in C['nodes']:
 if n['id'] in A:
  c=A[n['id']];n['text']=f"{c['id']} {c['title']}\n\n{c['verdict']}\n\n原典：{', '.join(c['anchors'])}\n\n详情：books/le-bon-1895/02-annotations/annotations.json"
p.write_text(json.dumps(C,ensure_ascii=False,indent=2))
