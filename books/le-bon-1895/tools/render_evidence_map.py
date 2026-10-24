"""Render current typed evidence edges; lines are editorial links, not causal estimates."""
from pathlib import Path
import json,subprocess
B=Path(__file__).resolve().parents[1];V=B/'04-visuals';G=json.loads((V/'argument-network-complete.json').read_text())
labels={'scope-limitation':'限制强命题','mechanism-refinement':'机制细化','compatible-with-qualification':'与让步相容','alternative-mechanism':'替代机制','limited-analogy':'有限类比','relational-refinement':'关系性细化','narrow-support':'支持窄命题','boundary-condition':'边界条件','source-dependence':'来源依赖/非整体记忆退化','error-correction-condition':'条件性纠错/非普遍可靠','conditional-task-comparison':'任务限定的最佳基线比较','information-distribution':'信息配置的条件差异','limited-method-reference':'有限方法参照/非议会验证'}
lines=['digraph evidence {','graph [rankdir=LR,bgcolor="#f8fafc",pad=0.4,nodesep=0.5,ranksep=1.1,fontsize=22,fontname="Noto Sans CJK SC",label="现代证据适配：不是全书证伪/证实",labelloc=t];','node [shape=box,style="rounded,filled",fillcolor="white",fontname="Noto Sans CJK SC",fontsize=14];','edge [fontname="Noto Sans CJK SC",fontsize=12,color="#64748b"];']
E=[e for e in G['edges'] if e['source'].startswith('M')];ids={e['source'] for e in E}|{e['target'] for e in E}
for n in G['nodes']:
 if n['id'] in ids:lines.append(json.dumps(n['id'])+' [label='+json.dumps(n['id']+'\n'+n['label'],ensure_ascii=False)+',color="'+('#7c3aed' if n['kind']=='modern-evidence' else '#0e7490')+'"];')
for e in E:lines.append(json.dumps(e['source'])+' -> '+json.dumps(e['target'])+' [label='+json.dumps(labels[e['type']],ensure_ascii=False)+'];')
lines.append('}');p=V/'evidence-map.dot';p.write_text('\n'.join(lines));subprocess.run(['dot','-Tsvg',str(p),'-o',str(V/'evidence-map.svg')],check=True)
