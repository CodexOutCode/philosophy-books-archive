"""Render N17 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N17-theatre-recognition-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('图像排他性、剧场识别与情绪行动',h),p('N17 / B1C3-P022–P023 / 两段12完整句'),p('旧190保持，累计202精选/17组；N12另3省略片段不计，不是全书覆盖。'),p('P020–021及P024完整邻文见批注与JSON。旧LB14已概括图像问题，本轮不新增观点。'),p('images包含心中唤起的形象，不仅是照片/图片；剧场是混合媒介，不能单凭它隔离图像的唯一作用。'),p('明知虚构、真实情绪和实际行动分别分析，保留有时、倾向、我认为与几乎；不预设全部矛盾或全部自洽。'),p('无名剧院故事仅转述，反复讲述不等多个独立事件；未核不当实验，不扩历史考据或现实说服策略。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：同样感动不等真假不分',h),p('P022两重排他主张：只能通过图像思考、只受图像影响。图像边界须清楚，否则所有有意义内容都改名图像，主张便失区分力。戏剧的叙事/语言/表演混合，不能独自证明图像是唯一原因。'),p('P023承认即使最不自觉的观众仍知道虚构：明知也可哭笑，情绪真实不等误认事实。简单识别未必等于严格反思，因此也不应直接宣布与所有“不推理”措辞矛盾。'),p('有时强烈情绪趋向行动，不能改成每次必然。散场保护演员的故事未核，重复讲述不增加独立样本；保护与愤怒也不直接证明观众真的混淆演员/角色。'),p('作者我认为是迹象之一应保留；相近作用与信念不区分之间还缺桥。若不区分是行为同样反应，可能与知晓虚构并存；若是无法识别，就须解释作者自己给的识别情形。'),p('202精选非全书覆盖；独审非外部专家同行评审。节点边是可修订论证关系，不是实验因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N17 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N17-theatre-recognition-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
