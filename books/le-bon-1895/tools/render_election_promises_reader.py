"""Render N29 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N29-election-promises-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('选举承诺、无证指控与监督全称',h),p('N29 / B3C4-P003–P008 / 连续六段21句'),p('原346保持，累计367精选30组；仍30观点，非全书逐句。'),p('P009及N04既读P024–026完整辅助见正文/JSON，不重计。LB28旧段级分析、N08/N09机制判断保留。'),p('单一任务/部分特征、由成功手法倒推心理、威望优先/必要但不足，分别读其条件，不强造简单矛盾。'),p('P007/P008存在工具性建议，不一概洗成中性描述；但文本建议也不证明作者实际实施或私人动机。自译注明作者归属，勿视为本项目倡议。'),p('无证指控、口头书面承诺、即时效果与未来约束、从不关心兑现是不同层。效果不能代替真实性或正当性。'),p('仅历史文本批评，不提供现实候选话术、定向攻击或规避问责方案。N32整合终点不变。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：效果、事实和应当分开',h),p('P003只允许观察部分群体特征，不能把选民集合直接当所有心理属性齐备。由最成功手法倒推心理还须失败样本、独立指标与其他原因。'),p('威望必要/优先与威望不足逻辑上可相容；但阶层投票现象到零威望和幻觉动机的归因另需证据。'),p('无证犯罪指控和夸大许诺是作者明确工具性建议的一部分，不应藏成中性规律。也不能由此无证推作者亲自实施或其他私人恶意。'),p('书面可追索不证明口头免问责；当下有效不证明未来无约束；没有成功制裁不证明从未关心。选民监督只是未来责任的一部分。'),p('N04后文保留普选是制度取舍，不自动证实前面的心理全称，也不必构成形式矛盾。旧LB28主判断和30对象未改。本轮没有新增现代实证。'),p('367精选30组非全文；下一固定N30财政/行政链，后N31衰亡与N32整合关闭。来源与技术缺口仍开放。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N29 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N29-election-promises-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
