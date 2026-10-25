from pathlib import Path
import json, html
root=Path(__file__).resolve().parents[1]
g=json.loads((root/'04-visuals/SAP-01.json').read_text())
colors={'事实':'#d7ecff','解释':'#e5def7','价值':'#ffe1d0','假设':'#fff0b9','证据':'#d6f0dc','条件':'#ededed'}
labels={'事实':'fact','解释':'interpretation','价值':'value','假设':'hypothesis','证据':'evidence','条件':'condition'}
nodes={n['id']:n for n in g['nodes']}
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="910" viewBox="0 0 1140 910"><title>Sapiens SAP-01 argument map</title><desc>Original analysis. Evidence limits specific inference bridges, not every claim. No contradiction edges established.</desc><defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#536171"/></marker></defs><rect width="1140" height="910" fill="#fafbfc"/><g font-family="DejaVu Sans,sans-serif"><text x="40" y="38" font-size="25">Sapiens SAP-01: where the inference needs a bridge</text><text x="40" y="70" font-size="15">A. Birth mechanisms: observations do not identify one historical cause</text><text x="40" y="465" font-size="15">B. Narratives and institutions: causal reach is separate from moral legitimacy</text>']
for e in g['edges']:
 s,t=nodes[e['source']],nodes[e['target']]
 if s['y']==t['y']:
  x1,y1=s['x']+(280 if t['x']>s['x'] else 0),s['y']+55;x2,y2=t['x']+(0 if t['x']>s['x'] else 280),t['y']+55
 else:
  x1,y1=s['x']+140,s['y'];x2,y2=t['x']+140,t['y']+110
 path=f'M{x1},{y1} L{x2},{y2}'
 if e['source']=='C1':
  x1,y1=s['x']+140,s['y']+110;x2,y2=t['x']+140,t['y']+110
  path=f'M{x1},{y1} L{x1},425 L{x2},425 L{x2},{y2}'
 a.append(f'<path d="{path}" stroke="#536171" fill="none" stroke-width="2" marker-end="url(#arrow)"/>')
 # Edge numbers map to explicit legend instead of overcrowding arrows.
 mx,my=(x1+x2)/2,(y1+y2)/2
 if e['source']=='C1': my=425
 a.append(f'<rect x="{mx-10}" y="{my-10}" width="20" height="20" fill="white"/><text x="{mx}" y="{my+5}" text-anchor="middle" font-size="13">{g["edges"].index(e)+1}</text>')
for n in g['nodes']:
 x,y=n['x'],n['y']
 a.append(f'<rect x="{x}" y="{y}" width="280" height="110" rx="8" fill="{colors[n["type"]]}" stroke="#637082"/><text x="{x+13}" y="{y+22}" font-size="12">{labels[n["type"]]} | {n["ref"]}</text><text x="{x+13}" y="{y+52}" font-size="18">{html.escape(n["label"])}</text><text x="{x+13}" y="{y+80}" font-size="12">{html.escape(n["detail"])}</text>')
a += ['<text x="40" y="835" font-size="13">1-2 explanation (hypothesized); 3 limitation; 4 alternative; 5 scope limitation.</text><text x="40" y="859" font-size="13">6 candidate explanation; 7 conditions; 8 does not entail. Bonobo evidence is separate.</text><text x="40" y="885" font-size="13">No true contradiction asserted. Read SAP-01 for qualifications and source limits.</text></g></svg>']
(root/'04-visuals/SAP-01.svg').write_text(''.join(a))
