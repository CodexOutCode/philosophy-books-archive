"""Render N14 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N14-reasoning-boundaries-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('推理的名称、加工与影响能力',h),p('N14 / B1C3-P016–P018 / 三段10完整句'),p('旧159保持，累计169精选；N12另3省略片段不计，不是全书覆盖率。'),p('旧LB14/LB20已有强弱措辞张力，本轮细分规范命名、心理加工、受论证影响三层，不重复宣称新发现。'),p('原文含历史族群贬称和未核故事，仅为审论证保留，不当相关人群的实际能力记录。'),p('允许一种术语上一致解释，不等已证明经验上的完全无理解能力。'),p('现场奏效、论证真确与手段正当不是同一尺度；不把演说段变现实操纵指南。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：命名不能替能力举证',h),p('P016拒绝绝对不推理，随后以严格逻辑标准收窄名称；这种概念区分可以合理，但不能凭命名就证明P018的完全不能理解。'),p('联想作为共同基础，不足以判有效性。三个故事可用于分析形式错误，却未证发生于所称族群、具有代表性或专属群体状态。'),p('单个雇主推所有雇主的证据不足，不等所有关于制度性剥削的论断都假；不能替任何一方补造未给资料。'),p('总采用某方式与唯有某方式有效，是不同强断言；策略选择不能识别能力上限。'),p('作者保留若成功的条件；达到影响目的不等理由真、手段善或唯一机制已知。'),p('169精选句非全书覆盖，独立复核非外部同行评审。完整邻文与编辑图保留可修订边界。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N14 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N14-reasoning-boundaries-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
