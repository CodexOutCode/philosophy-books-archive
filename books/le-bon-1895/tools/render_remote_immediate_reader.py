"""Render N27 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N27-remote-immediate-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('远因、近因与历史种族优先',h),p('N27 / B2C1-P004–P011 / 连续八段19句'),p('原301保持，累计320精选28组；30观点不变，非全书逐句覆盖。'),p('P003/P012、脚注6(P047)与B3C5-P065完整辅助见正文和JSON。LB16已有段级批评，本轮只补句级精度，不重算发现。'),p('区分背景和触发有解释价值，但可能、绝对不能、必要、充分、先后与一切事件覆盖是不同命题。'),p('race重要性排序并不由两层框架推出；形成后条件、可有重大环境影响、相反才总暂时都须保留。历史概念不直接等当代同名机制。'),p('脚注6指向前书四章，本轮未读，既不说作者全无论证，也不把指引当已完成证成。法国革命仅作者例证，史实未独核。'),p('本批只作历史文本与条件分析，不提供现实定向影响指南。固定N27–32六批的第一批，整合终点不变。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：框架、强命题与证成位置',h),p('背景与触发的区分不能单独证明绝对不能接受、长期准备必需、所有重大事件顺次发生等强判断。某些/有时到一切的范围变化需额外证据。'),p('革命例子说明作者所想的结构，不等全称历史核验；所列思想/侵害/科学也不直接推出race压倒其他因素。'),p('P010明确形成后条件、环境可能重大，以及仅当影响相反才总暂时；应批评真实强命题，不添加永不变化或环境全无效的靶子。'),p('脚注6是实际跨书证成指引，前书四章尚未读，不能把本书未展开改成作者全无论证。文化传播须深变不等不能传播。'),p('国家差异与历史种族因果不是同一层。已有LB16主判断保持，本轮细读不冒充新现代研究。'),p('320精选28组，不等全书逐句。接续N28领袖主体链，固定N32整合关闭本轮；来源争点、全现代实证与技术债继续保留。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N27 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N27-remote-immediate-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
