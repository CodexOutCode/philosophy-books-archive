"""Render N12 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N12-jury-evidence-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('陪审构成、裁决稳定与解释竞争',h),p('N12 / B3C3-P003–P006 / 连续四段'),p('16完整句，加3省略引文单元；片段不计完整句。旧128句保持，累计144精选，不是全书覆盖率。'),p('旧LB27已有总体批评，本轮新增来源声音、代理指标、比较条件与解释桥梁的精度。'),p('职业/阶层不等已测能力；裁决相同未明确指标；不变与不更好/更坏也不能自动互换。'),p('采纳观察结果而拒绝机制解释可能合理，关键是分别交代证据；不同意作者不自动等于无知。'),p('历史统计和引者回忆录未独立核原，不扩溯源支线，不作现代个案法律意见。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
M={u['sentence_id']:u for u in D['dossiers'][0]['sentences']+D['dossiers'][0]['quoted_excerpt_units']}
for uid in D['dossiers'][0]['reading_order']:
 u=M[uid]
 S+=[p(u['paragraph_anchor']+(' / 省略引文单元' if u['unit_type']=='quoted_excerpt_segment' else ' / 连续句精读'),h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：输出稳定并未穷尽解释',h),p('作者以职业构成变化叙述能力差异，再以决定相同论构成影响小/零；代理指标、可比性与结果定义是不同桥梁。'),p('相同个案判断、总体分布相近、正确性/公正评价相同不能直接互换；同判决率只是可能指标，原句未定义。'),p('引文提出角色趋同、初任热忱和善意。作者可以采结论拒解释，但需区分性证据，而非仅以不懂其理论宣布解释弱。'),p('巴黎至少这一地的放弃策略与裁决不变，不等所有地方/所有回避制度无效。'),p('3引文单元保留省略号，没补删文，不计完整句；144精选句不是全书覆盖率。'),p('独立复核非外部同行评审；历史统计仍未独核。统一阅读路线优先于控制目录。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N12 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N12-jury-evidence-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
