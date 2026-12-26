"""Render N11 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N11-responsibility-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('命名、义务感与自动机前提',h),p('N11 / B3C2-P003–P008 / 连续15完整句'),p('内容提示：含必要历史暴力原句，只作学术论证分析，不扩写，不认同伤害。'),p('旧LB-26已有义务、意识与责任区分；本轮逐句分清前提强度、时间和叙述证据层级。'),p('旧113句保留，加15共128精选完整句，不是全书覆盖率。'),p('受暗示、自觉正当、熟练动作、反思和责任归属不能互相替代。'),p('历史故事未独立核实。P010对Taine的说明不能自动覆盖前面引文。'),p('研究作者的心理命名，不提供现代个案法律判断或现实操作。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：解释不等免责',h),p('作者先置自动机状态，再以事后义务信念和故事说明；这是不同证据层，缺少桥梁不能靠宣布清楚补上。'),p('不过，流畅动作和工具调整也不能直接证明完整反思、选择自由或未受暗示。批评须保留这些解释分支。'),p('判断与奖赏是叙述者归给行动者的认知；不是已核当事人报告，更不是控制实验。'),p('沿用犯罪群体用语而拒绝心理分类可是一致的命名策略；可质疑其判准而不必强判形式矛盾。'),p('作者心理分类、当时意识与现代法律/规范责任分别处理，不把理解原因写成赞同或免除责任。'),p('128精选句非全书覆盖；独立复核非外部同行评审。见统一READING-ROUTE。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N11 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N11-responsibility-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
