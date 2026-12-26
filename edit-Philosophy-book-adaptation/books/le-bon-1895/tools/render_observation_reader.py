"""Render N07 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N07-observation-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('从观察故事到机制确证',h),p('N07 / B1C2-P018–P024 / 连续20完整句'),p('故事里的纠错不是本轮新发现；新增价值在于逐句追踪举证、选例、来源依赖、时间和人员边界。'),p('旧47句保持，新增20后合计67精选完整句，仍30观点，不是全书逐句覆盖。'),p('书中故事未独立核证，不作为实验。P019没有永久字眼，不能替作者加强命题再反驳。'),p('图中箭头为可撤销编辑分析关系，不是因果估计；先区分文本事实、转述事件与作者机制归因。'),p('电子转录暂用底本，局部扫描疑点不阻主体阅读；现代N01实验不重复算新增成果。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：把证据层级分开',h),p('可以确认文本怎样叙述和归因，不能据此宣称船史已经核实。原书加再刊可能仍是一条来源链；典型例也不等于随机总体样本。'),p('学者也会错足以反驳学识免疫，不足以证明学识与准确性始终无关；一次误认不等于没有能力。'),p('船员全体、救援艇子集、到达后观察者不能自动当作同一个配对样本。故事承认纠错，但时间、距离与群体状态变化未被分解。'),p('P019只有处于群体的条件，未写永久；纠错只限制较强解释，或揭示定义和时间窗不足，不是已证形式矛盾。'),p('N01旧实验与LB-12判断保留，本轮不重复计新发现；后续只在有具体证据时修订机制边，不无限追故事真伪。'),p('独立复核不等同外部专家同行评审。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N07 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N07-observation-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
