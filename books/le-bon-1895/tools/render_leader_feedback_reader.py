"""Render N21 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N21-leader-feedback-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('定义排除、领袖反馈与责任分层',h),p('N21 / B3C5-P019四句 + P022三句 / 两处分开的完整段'),p('旧236保持，累计243精选/22组；不声称P019–022四段已全部逐句覆盖。'),p('P018–023完整上下文见正文与JSON。中间跨段引句及匿名殖民政策指责仅作辅助，不虚增完整句数，历史真实性未独核。'),p('取事实拒解释可以合理，但评价标签不能代替机制比较；按定义排除考虑服务，不直接证实服从者全无利益或感谢。'),p('影响来自追随舆论，不自动推出该领袖应获减责。威望作用、影响来源、角色时间和责任不同层次。'),p('与N20专家单向作用对照，先对齐情境而非直接判矛盾；旧LB29已有两锚和反馈提示，本轮不强改旧判定。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in [u for d in D['dossiers'] for u in d['sentences']]:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：不能把分类当机制证据',h),p('采纳观察而拒绝解释原则上合理；我们应审替代解释是否有独立理由，不把选择本身或贬低形容词当完整反驳。作者以考虑服务便不再是群体作界定，不能单凭这种排除证明现实服从排除所有利益和感谢。'),p('作者承认领袖影响很大部分来自追随舆论，并保留罕见/几乎；这不等没有任何领袖引导。接受影响与获得影响是不同过程，可有反馈，不自动构成形式矛盾。'),p('技术专家情境的单向断言，与公共意见/政治领袖的相互作用，需对齐人群、议题、阶段才可比较。条件划分也不能永远事后自救，需要独立标准。'),p('减轻责怪是规范判断；舆论参与原因不自动消除个人选择或责任。匿名殖民成本指责仅为所引未核材料，作者的我们视角不代表全部受影响人。'),p('回看LB29/LB21：旧锚及条件批评已保留，本轮增强定义、机制、因果与责任层级，不新增观点，不修改30旧对象或历史读本。'),p('243精选/22组非全书；两处段落不是四段连续全覆盖。无新历史核证/现代实验/现实操纵攻略，独审非外部专家同行评审。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N21 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N21-leader-feedback-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
