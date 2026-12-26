"""Render N26 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N26-unconscious-heredity-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('无意识、遗传与共同品质的原因链',h),p('N26 / B1C1-P016–P018 / 连续三段14句'),p('原287保持，累计301精选27组；30观点不变，非全书逐句覆盖。'),p('P015/P019/P020完整辅助见正文与JSON。N02已分析P017019及M09/M10方法，本轮只补句级精度，不重算发现或现代证据。'),p('一般无意识活动重要，不自动成为群体与孤立差异的原因；活动比例、自知局限、遗传来源与祖先残余不是同一个判断。'),p('未承认的动机与自己不知道的动机不同，不预设撒谎或不愿承认。历史无意识/遗传/race不直接等现代同名机制。'),p('保主要/多数/大致/罕见/可能等限定，同时不让它们替后面能力消退的强句免责。能力与个体性之间是推论，不是同义词。'),p('P020作者自认普通品质共同化只能平均，尚不足解释新特征，必须保留。本轮增强预计N32收尾，范围与未完项见统一覆盖图。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：共同背景不等差异原因',h),p('P016从无意识的重要性转入来源和自知局限。自省不全不能直接计量总比例，未承认与本人不知也不能合成同一种隐秘或恶意。'),p('历史遗传解释需区分社会传承、习惯与作者所称遗传传承；不拿现代同名机制替作者背书，也不把逻辑缺桥写成现代实验已经推翻一切。'),p('P017用共同遗传解释相似、例外遗传与教育解释差异，不天然矛盾，但必须有独立划分标准。专业能力与情感、性格比较有不同尺度。'),p('P018多数/近似共有不独证成员只能使用共有品质，能力消退到个体性消退是待证推论。主导与消失的不同强度都保留。'),p('N02已有共享/互补和基线研究，本轮不冒充新发现。P020承认平均不足解释新特征，不能把作者整个机制简写成平均化。'),p('旧30对象保持；301精选27组非全书完成。当前增强轮预计N32收尾，余核心批次有限，来源争点/全现代实证/技术债保留后续，不默认N34。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N26 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N26-unconscious-heredity-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
