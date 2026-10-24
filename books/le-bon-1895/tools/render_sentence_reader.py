from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1]
R=B/'04-visuals'
D=json.loads((B/'02-annotations/sentence-samples/sentence-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10.5,leading=17,wordWrap='CJK',spaceAfter=9,textColor=colors.HexColor('#263d4a'))
h=ParagraphStyle('h',parent=b,fontSize=19,leading=27,spaceAfter=20,textColor=colors.HexColor('#0e7490'))
q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9.5,leading=14,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=8,spaceAfter=12)
sm=ParagraphStyle('sm',parent=b,fontSize=9,leading=14,textColor=colors.HexColor('#64748b'))
def p(s,st=b):
 text=html.escape(s)
 if st.fontName!='Latin':
  text=re.sub(r"[A-Za-zÀ-ÿ0-9]+(?:[’-][A-Za-zÀ-ÿ0-9]+)*",lambda m:'<font name="Latin">'+m.group(0)+'</font>',text)
 return Paragraph(text,st)
S=[p('把观点细读落实到句',h),p('《乌合之众》 / 3组、11个完整句'),p(D['scope_zh']),p(D['boundary_policy_zh']),p(D['sentence_identity_policy_zh']),p('阅读办法：先看完整原句，再分别检查指代、量词和连接词、隐含推理、规范跃迁、邻文限制、现代检验边界。没有跳跃的句子明确写“无”，不是每句都必须找错。'),p('段内编号依S01转录句末标点；此册精读覆盖11句，不能折算为全书句级覆盖百分比。首轮30观点交付验收保持独立。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm" color="#0e7490">S01: Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范跃迁'),('context_and_counterevidence_zh','邻文与反证'),('modern_testability_zh','检验边界')]
for di,d in enumerate(D['dossiers']):
 for i,s in enumerate(d['sentences']):
  S += [p(d['parent_annotation_id']+' / '+d['title_zh'],h),p(s['sentence_id'],sm)]
  if i==0:
   S.append(p(d['selection_note_zh'],sm))
   if d.get('preceding_context'):S.extend([p('指代背景（不计精读单元）：',sm),p(d['preceding_context']['exact_text_fr'],q)])
  S.append(p(s['exact_text_fr'],q))
  for k,l in labels:S.append(p(l+'：'+s[k]))
  S.append(p('SHA-256: '+s['sha256'],ParagraphStyle('hash',parent=sm,fontName='Latin',fontSize=7.5,wordWrap='LTR')))
  if not(di==len(D['dossiers'])-1 and i==len(d['sentences'])-1):S.append(PageBreak())
def footer(c,d):
 c.setFont('STSong-Light',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'句级精度样例 / 非全书逐句覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(R/'sentence-close-reading.pdf'),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=40,bottomMargin=42).build(S,onFirstPage=footer,onLaterPages=footer)
