"""Render N25 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N25-collective-analogy-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('整体新性质、集体心灵与类比边界',h),p('N25 / B1C1-P012–P015 / 连续四段7句'),p('原280保持，累计287精选26组；仍30观点，非全书逐句覆盖。'),p('P011/P016完整辅助见正文与JSON。共有/专属、研究次序/已证重要性、心理群体状态/观察结果分开。'),p('某种集体心灵可为整体变化描述，却又承担使个体改变的解释角色。必须辨认两种用法，不用标签取代机制。'),p('细胞与化学类比能提示非简单相加可能，但不能单独证明心理机制；类比不足也不等现象不存在。'),p('作者明说观察差异较易、发现原因较难，必须保留这个自限。斯宾塞原论点未独核，不将转述当对手原文。'),p('LB07已有整体/类比问题，本轮补连续句精度和原书第一章入口，不虚增观点。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：看见差异，还不等解释了差异',h),p('P012区分共有与集体专属，需具体特征与比较条件。先研究专属特征是篇章安排，不是重要性已被证明，也不必天然构成循环。'),p('P013保人员异质、心理群体转换、某种心灵与每个成员孤立时会如何的比较。状态与结果若同义会有循环风险，但不能只凭术语断必循环。'),p('有些观念产生和转成行动是不同过程；行动条件变化不必等心理能力被彻底替换，集体变化也不直接带好坏评价。'),p('细胞和化学例子可说明整体与单元性质不必相同，不能把两例当已核的心理因果机制。也不把现代涌现理论无标记写进作者原意。'),p('对斯宾塞的归属未独读原作；总和/平均作为解释与统计汇总不同，不以转述给对手定论。P015明言发现原因更为困难，对前文解释力度形成实际限制。'),p('30旧条保持；287精选26组，非全书完成。未做现代实验，独审非外部学术同行评审，箭头为可修订论证关系。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N25 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N25-collective-analogy-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
