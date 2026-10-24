"""Render N15 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N15-morality-conditions-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('道德定义、短暂德行与文明反事实',h),p('N15 / B1C2-P055、P060–P061 / 11完整句'),p('两组连续句群而非单组无缝摘录；中间P056–P059完整原文见同目录批注和JSON，不计新精读句。'),p('旧169保持，累计180精选；N12另3省略片段不计，不是全书覆盖率。'),p('旧LB10已记录作者承认高尚行为，本轮不新增观点。持续品格与瞬时品质按不同定义可能相容，不制造同义矛盾。'),p('牺牲程度不能直接证明目标正当，也不能证明目标不当；定义条件、频率比较与伦理判断分别审查。'),p('历史故事未独核，人物贬称归作者；没有新增现代实验结论。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：承认德行，不取消评价条件',h),p('P055两种明示定义，持续守则与瞬时品质，能使相反评价相容；但作者称经常、高于个人、只有集体，仍须各自举证。中间P058的强比较保留在完整邻文，不能被选句中的谨慎词遮蔽。'),p('P060明确非恒常。剧场的拘谨表态不是实际无私行为，也不是持久品格；保持测量层级，不以历史阶层贬称推断真实人群。'),p('P061以若这些是美德设伦理前提；献身程度与目标正当性不互相替代。无意识也许不消除某些益处，不等理解、自主和后果一概无关。'),p('不必过分抱怨不是完全禁批评；文明反事实有也许，却仍需机制与替代路径。推理能否支持长远合作不能被短期自利的设定预先排除。'),p('180精选句非全书覆盖；独立复核非外部专家同行评审。可编辑图箭头是论证关系，不是因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N15 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N15-morality-conditions-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
