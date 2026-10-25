from pathlib import Path
from xml.sax.saxutils import escape
import json
p=Path(__file__).resolve().parents[1]
data=json.loads((p/'04-visuals/graph.json').read_text())
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1080" viewBox="0 0 1440 1080" role="img" aria-labelledby="title desc">','<title id="title">DUR-01 文明条件的论证与证据图</title><desc id="desc">六个原文命题的层次、候选因果、外证限制与开放问题，不是文明排名。</desc>','<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#65748b"/></marker></defs>','<rect width="1440" height="1080" fill="#f3f5f7"/>']
def txt(x,y,t,size=20,color='#17283c'):
 parts.append(f'<text x="{x}" y="{y}" font-family="Noto Sans CJK SC,sans-serif" font-size="{size}" fill="{color}">{escape(t)}</text>')
txt(50,55,'DUR-01  文明条件：从原命题到可检验问题',30)
txt(50,91,'只覆盖卷一第一章选段；箭头不是全书已证定律。英文版2011，ISBN 9781451646689。',18)
colors={'text':'#e3edf8','evidence':'#dbefe5','open':'#fff0ce','definition':'#eae3f6'}
for e in data['edges']:
 n=next(n for n in data['nodes'] if n['id']==e['from']); m=next(n for n in data['nodes'] if n['id']==e['to'])
 x1=n['x']+n['w']/2; x2=m['x']+m['w']/2
 y1=n['y'] if m['y'] < n['y'] else n['y']+n['h']
 y2=m['y']+m['h'] if m['y'] < n['y'] else m['y']
 parts.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#65748b" stroke-width="2" fill="none" marker-end="url(#a)" '+('stroke-dasharray="7 5"' if e['type']=='candidate' else '')+'/>')
 if e.get('label'):txt((x1+x2)/2+9,(y1+y2)/2-12,e['label'],14)
for n in data['nodes']:
 parts.append(f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["w"]}" height="{n["h"]}" rx="10" fill="{colors[n["kind"]]}" stroke="#96a6b6"/>')
 for i,line in enumerate(n['lines']): txt(n['x']+18,n['y']+30+i*29,line,19 if i==0 else 17)
txt(50,1000,'图例：蓝＝原文主张位置　绿＝实际核读外证　黄＝未解/识别条件　紫＝定义层',19)
txt(50,1035,'实线＝分类/限制关系；虚线＝候选/待验证关系。来源及样本边界详见正文，数据可编辑但未作第三方导入验证。',17)
parts.append('</svg>')
(p/'04-visuals/foundations.svg').write_text('\n'.join(parts))
