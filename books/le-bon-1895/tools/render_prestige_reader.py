"""Render N09 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N09-prestige-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('威望：定义、预测与解释',h),p('N09 / B2C3-P034–P037 / 连续15完整句'),p('旧LB-23已指出循环风险和失败例外，新精度在于逐句分开定义成分、经验预测、比较主张与两种类型。'),p('旧85句保持，加15共100精选完整句。这是样例数量，不是全书100%或项目终结。'),p('恐惧/赞赏可有可无；敬意不等赞赏。作者的可能、主要和非必要限定都保留。'),p('如果概念有独立指标可解释新结果，循环风险可以降低；未操作化不等全错。'),p('失败几乎总是、死后增长等只作完整邻文，分受众/时间/权威形式，不展开人物史。'),p('配套统一阅读路线将原文问题连起来，控制文档只负责接续，不代替正文。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：批评须留下检验入口',h),p('若威望只由服从/不批判来识别，再用威望解释同一结果，会有循环风险；但头衔、履历等事前线索可让解释更可检验。'),p('作者把赞赏与恐惧区分于威望，并允许两类威望共存、增强或独立，这是应保留的分析贡献。'),p('全部批判瘫痪是强命题，需区分定义和预测、能力与表现，不能以一次不质疑证明能力消失。'),p('无威望不能统治属于必要性；有威望未统治不是它的直接反例。可能独立也不等统计独立。'),p('邻文失败几乎总是容例外，死后增长须分受众/时间；不能只找两句看似相反就判形式矛盾。'),p('统一阅读路线见READING-ROUTE.md；100精选句不是全书100%。独立复核不等外部同行评审。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N09 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N09-prestige-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
