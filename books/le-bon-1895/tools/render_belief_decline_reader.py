"""Render N18 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N18-belief-decline-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('信念衰退、讨论预兆与制度滞后',h),p('N18 / B2C4-P007–P009 / 三段11完整句'),p('旧202保持，累计213精选/18组；N12三省略片段不计，不是全书覆盖。'),p('P005–006/P010完整邻文见批注与JSON。旧LB13/LB24已有层次模型，本轮不新增观点。'),p('描述条件、可观察指标和预测分别分析，不用现代推断替作者规定死亡阈值。'),p('保留通常、几乎、于是、尚未：先衰退再扫残余可以相容，强烈动摇不等完全失力；预示将死不等当天死亡。'),p('价值受到争议不等仅被提及。历史总论未独核，不扩革命史、版本旁支或现实行动策略。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：条件不能由结局倒推',h),p('P007短暂/持久可提供层次，却不按定义决定形成或消除成本。通常需暴力革命与革命只有在信念近乎失力后才奏效，是不同条件；前置衰退不能只由后来的成功倒推。'),p('习俗残留可使内在接受与外在行为不同步，不要删几乎/完全差别制造矛盾，也不能把所有反例移进残余而免于检验。'),p('P008价值开始受争议被当作死亡预兆，不是当天已经死亡。讨论、审查与存续的关系需界定；虚构标签不能自行证明必经不起审查，更不能自动推出禁讨论的正当性。'),p('P009强烈动摇时制度缓退，与完全失力后支撑物快崩，可以按阶段相容；仍须独立识别力量和支撑关系，不以崩塌定义失力。尚未有反例不等未来逻辑不可能，立即被迫改变不等全部改变瞬时完成。'),p('213精选非全书覆盖；独审非外部专家同行评审。节点箭头是论证关系，不是历史因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N18 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N18-belief-decline-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
