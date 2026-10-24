"""Render N30 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N30-fiscal-administration-units.json').read_text())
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

S=[p('财政互惠、行政扩张与自由损耗',h),p('N30 / B3C5-P050–P059 / 连续十段30句单位'),p('原367保持，累计397精选31组；仍30观点，非全书逐句。'),p('29个句号终结句加1个冒号完整引入句。P054-S03明确建型，P055末句保闭引号。P049/P060–061与脚注26完整辅助见正文和JSON，不重计。'),p('明知成本仍支持可以涉及激励，不等没有推理能力；地方受益与公共浪费需要分别判断。'),p('Spencer仅本书转引，原著完整论证未独核。法律数量、官员人数、权力、影响与问责不能同名替换。'),p('接受限制到寻求枷锁、再到能力全无是不同推论。全能神比喻也须分职责范围与实际强度。'),p('历史成本与报刊估计只在文本层，不转现代财政政策或投资建议。固定N31衰亡和N32整合后关闭本轮。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：四种桥接不能省略',h),p('第一，支出金额、地方受益和浪费不是同一事实。作者的短期代表压力/远期公共成本机制值得分开读，但不是所有政策必然浪费的证据。'),p('第二，最佳案例也失败不证明普遍不可避免。Spencer转引保说话者、未知起点和自由定义，不冒称独核原著。'),p('第三，规则数量到人数/权力/影响、留任到不负责任，都是不同环节。程序负担到全部意志归零也须说明条件，不以鲜明比喻补足证据。'),p('第四，外部补偿不只政府一条渠道。政府职责全包与实际能力脆弱可以在不同层相容；若把全能当实能，则保原文张力，不预设必矛盾或必自洽。'),p('P049制度比较和P060某些/似乎/截至目前均保辅助。脚注26历史数额未独核，不再扩旁支。旧30判断保持，本轮无新增现代实证。'),p('397精选31组非全文；下一N31衰亡循环，再N32必要方法与整合关闭。版本、接受史与技术缺口仍开放。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N30 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N30-fiscal-administration-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
