"""Render N13 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N13-word-meaning-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('词义、图像唤起与失效条件',h),p('N13 / B2C2-P006–P009 / 四段15完整句'),p('旧144句保持，加15共159精选句；N12另3省略引文片段不计，均非全书覆盖率。'),p('旧LB19已有意义张力，本轮精度在有时/某些、部分否定、暂时/耗损、修辞和使用者/听者转换。'),p('真实意义可能指固定规定意义，也可能被理解为全部语义；须先澄清，不能先制造矛盾。'),p('图像关联不等必要充分条件；被词语打动不等词语真确或正当。'),p('神秘、魔法、按钮是作者修辞，不是现代因果证据，更不是本项目提供的操作指南。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：先保留作者自己的限制',h),p('有时模糊词作用大，不是越模糊总越有效；某些词抗衡理性，不是所有人永久失去推理。'),p('P009明示并非所有词能唤起图像，且曾有效者可能耗损。这些限制就在原文，不应删掉再用无效词反驳万能理论。'),p('意义定义与传播效果需分层；变化的语境意义可能解释图像变化，不自动证明与所有意义全然独立。'),p('可见敬意不等内在能力消失；神祇和按钮类比能塑造感受，不能替代机制证据。'),p('耗损若仅以失效识别再解释失效，有循环风险；同样，使用熟语不自动证明没有思考。'),p('159精选句非全书覆盖，独立复核非外部同行评审；统一阅读路线将原文问题连起来。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N13 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N13-word-meaning-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
