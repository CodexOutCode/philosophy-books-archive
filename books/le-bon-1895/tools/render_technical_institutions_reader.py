"""Render N20 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N20-technical-institutions-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('技术法律、心理群体与制度比较',h),p('N20 / B3C5-P048–P049 / 连续两段12句'),p('旧224保持，累计236精选/20组；不是全书逐句覆盖。'),p('人员集合、心理状态、机构程序必须分开；同一议会时而不属心理群体并非形式矛盾，但须独立识别适用状态。'),p('一人起草、集体审议、最终采纳和质量评价不等同。只有坏修订才灾难的必要条件，不能直接改写成凡协作必坏。'),p('专家是暂时领袖不独证心理机制，单向作用不能只由起草来源推出。作者支持议会防个人专制，与技术任务的判断表现是不同层次。'),p('旧LB29已保这些主要边界，本轮细化不新增观点、不修改既有判定；原句页标记后专家句单独计数。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：条件限定不能免除比较举证',h),p('人员仍组成议会，不代表时时进入作者所谓心理群体。适用时间有限，可以与适用后强普遍比较共存；后者仍须可反证，不能成功便改名非群体。'),p('一人起草不能独证程序没有反馈；多人采纳也不能独证协作改善。需在内容来源、审查、选择与实际质量之间保留证据步骤。'),p('只有坏修订使其集体化才灾难，说的是必要条件，不能替作者加强成所有协作必灾难；但随后的处处时时较差确实更强，不应替它消除举证负担。'),p('作者赞许议会抵抗个人专制，最后至少对文明顶端者理想的视角亦应保留。不同任务尺度与制度标准不混用，阶层用语标作者立场而非研究认同。'),p('回看LB29与LB06：既有批注已记情境限定、归功个体和比较问题，本轮深化不要求翻转结论；30旧对象与基线相同。N19两项修订及旧快照全部保留。'),p('236精选/20组非全书覆盖；没有新实验或历史核证；独审非外部专家同行评审，节点箭头不是因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N20 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N20-technical-institutions-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
