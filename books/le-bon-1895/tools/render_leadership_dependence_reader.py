"""Render N28 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N28-leadership-dependence-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('信念、组织依赖与求奴役推论',h),p('N28 / B2C3-P008–P013 / 连续六段26句'),p('原320保持，累计346精选29组；旧30观点不变，非全书逐句。'),p('P004–007/P014和B3C5-P022完整辅助见正文及JSON；LB21已有段级批评，N21反馈旧句不重计。'),p('远非所有领袖都深信。信念真诚、影响强度、持续时间和目标正当是不同判断；移山和十倍不直接当经验效应量。'),p('专长例外、报刊勉强替代、消失且未马上替换才解体，均是作者实际限定；不偷换成任何一个具体领袖绝不能被替代。'),p('组织中断与服从行为不独证内心求奴役。马车罢工逮捕同时改变协调和风险，非干净实验；历史人物与事件未独核。'),p('不提供现实操纵/镇压策略，病理与阶层词只作历史引述。固定N32整合终点不变。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：功能、偏好与规范不能互替',h),p('作者不把所有领袖都说成真信者，也承认私利型影响可能很强；然而总短暂仍是需要可反证时间窗的强判断。伟大领袖罕见又构成连续谱，不能代表全部人物。'),p('创造信念、力量增强、统治规模与价值正当不同。十倍未有计量，移山是典故，不能冒作实验。自己的梦想与外在主人的依附对象也不同。'),p('非独处到被统领、专长外观念不足到无法自行处事、权威与专制之间都有待证桥。报刊替代和可换领袖限制个人绝不可缺，却不自动推翻更宽角色依赖论。'),p('逮捕案例不能隔离协调缺席、威慑和资源变化；服从或停工不直接揭示求奴役偏好。dominance不等自由愿望全无，但toujours的强全称仍需保留并检验。'),p('LB21旧判断及M04测魅力评价的边界保持，N21领袖反馈仅交叉。346精选29组非全文完成；下一固定N29选举承诺/监督，N32整合关闭当前轮。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N28 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N28-leadership-dependence-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
