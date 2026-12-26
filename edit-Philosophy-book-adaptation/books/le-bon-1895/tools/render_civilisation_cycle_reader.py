"""Render N31 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N31-civilisation-cycle-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 if st.fontName=='Latin': t=html.escape(s)
 else:
  chunks=[];at=0
  for m in re.finditer(r"[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*",s):
   chunks.append(html.escape(s[at:m.start()]));chunks.append('<font name="Latin">'+html.escape(m.group(0))+'</font>');at=m.end()
  chunks.append(html.escape(s[at:]));t=''.join(chunks)
 return Paragraph(t,st)

S=[p('文明循环、理想与群体命名',h),p('N31 / B3C5-P060–P072 / 连续十三段37单位'),p('累计434精选32组，仍30观点，非全书逐句。36完整句加P064-S01名词性陈述，明确unit_type与旧统计键口径。'),p('P059及导论P013–015/P017、序言P010完整辅助见正文与JSON，旧观点或辅助出现不重算。'),p('似乎、若干、截至目前均保留，再审经常到必然、停长到衰败、理想到全员统一的桥。'),p('P065/P067明确共同体和暂时群体态，已促LB04实质修订；但未自动消除导论破坏全称与语言创造范围疑点。'),p('个人智力可增和协作可弱并非矛盾；也不能强加前者导致后者的因果。等级称谓及宗教例子均归作者。'),p('历史周期未作通史实证。固定下一N32方法范围和全轮整合关闭，不无限增号。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：修订不是替作者解围',h),p('书末P065把群体改称民族，P067又明确共同体在某些时刻成为群体。LB04此前仅称善意解释不够，应承认这种书内分层证据；但政治支配/文化创造的全部范围并未随之明确。'),p('LB04修订留before/after及图册投影，旧29观点不动，首轮PDF为历史快照，不静默重写。'),p('理想对脱离野蛮的必要性和对同思同感的充分性属于不同结果，不能说成同一命题逆推。个人智力与协作的并存也不能被改造成作者明说因果。'),p('衰老、停止增长、理想减弱和分类回到群体要有独立指标，不能按结局回填。人工维持也属于制度作用，不因标签就等于无效。'),p('导论对当前文明结局仍说未知，结尾却有强周期措辞；保两者而不强造完全自洽或形式矛盾。历史例子只核作者文本层。'),p('434精选32组非全文；下一固定N32必要方法/范围及全30入口、图谱、证据和未完清单整合后关闭本轮。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N31 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N31-civilisation-cycle-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
