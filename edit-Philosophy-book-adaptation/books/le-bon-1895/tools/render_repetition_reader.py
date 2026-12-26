"""Render N08 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N08-repetition-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('断言与重复：效果、证成和例外',h),p('N08 / B2C3-P021–P024 / 连续18完整句'),p('旧LB-22已讨论熟悉非证明与反向意见，本轮只新增逐句条件，不重复算新发现。旧67句保持，总85精选，仍30观点。'),p('区分主要/只有、必要/充分、被当作证明/真正证明、确信/试用意向。je crois来源保留不能删。'),p('多源错觉等是编辑分析名称，不是作者原词；原机制描述不是现代已验证定律。'),p('原书商品与人物占位示例不是营销建议、治疗建议或现实定向操纵指南。'),p('图中箭头仅为可撤销论证关系；完整邻文及源锚见JSON/正文，局部扫描缺口不阻阅读。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：影响不是理由',h),p('作者描述一种主张如何被相信，不意味着主张已被证明；我们也不能把古典机制命名当现代实验结论。'),p('最高级比较与必要条件需要不同证据。无证外观、简短、来源信誉和接触条件不能混成单一原因。'),p('来源遗忘、误认多处听闻、确信、试用意向是不同层次；图把它们分开，不以箭头代替中介证据。'),p('反向报刊是作者明确例外，不保证更准确，也不证明只有重复才可抵抗重复。'),p('引语归属原有je crois，保留其不确定性；现代分析名称标编辑用途，不回写为作者原词。'),p('独立复核不等同外部专家同行评审；本阶段只深化旧LB-22，不研究实施现实操纵。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N08 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N08-repetition-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
