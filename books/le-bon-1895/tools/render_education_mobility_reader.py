"""Render N22 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N22-education-mobility-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('教育用途、背诵机制与社会地位评价',h),p('N22 / B2C1-P032–P034 / 连续三段12句'),p('旧243保持，累计255精选/23组，仍30观点，非全书逐句覆盖。'),p('P030/031/035完整邻文见正文与JSON。P031统计的局部异文/算术/源链问题继续保留，不重搜扫描，不阻主体阅读。'),p('作者承认正确引导教育的职业用途；可能有益不等必然，反机械教学不等所有教育无用，也不等背诵绝无价值。'),p('政治不满、道德、智力、职业能力和社会流动不是同一结果；出生地位不满被称危险，是需要审视的价值转向。'),p('Jules Simon整段引文计一完整句，M.缩写不切句；原引语未独核，不把权威名单和阶层群像当现代实验。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：不要把流动愿望当教育失败',h),p('P032的双重否定明确承认良好教育能有职业收益；至少不是必然，也不把sinon加强成道德改善绝对不可能。作者对当前体系的批评与这一承认可共存，但多数造敌人的因果仍待证。'),p('背诵、知识基础、智力迁移、判断练习与服从权威应分开。反机械教学可有实质问题，不能从局部教学法扩大到所有阶段从未锻炼判断，更不能凭官员引语视为实测效果。'),p('P034从课程无用转更严重危险，后者竟是离开出生地位的愿望。社会流动、不满、求官职与伤害别人不同；作者的秩序目标不能隐作中性结果指标。'),p('工人、农民、公职和资产者都是泛称，不能仅凭群像推出学校制造所有依赖与反抗。怀疑与轻信可以针对不同对象，不靠形容词并列就判形式矛盾。'),p('LB18旧批注已经承认职业用途、分教育类型并指出社会流动价值判断；本轮增强句级精度，30旧对象不改。N03/N05仅限制数字依赖断言，不重复旁生统计检索。'),p('255精选/23组非全书覆盖；没有新增历史/教育实验核证，独审非外部专家同行评审，图箭头不是经验因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N22 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N22-education-mobility-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
