"""Render N23 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N23-institution-origins-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('制度的生成、作用与情境价值',h),p('N23 / B2C1-P024–P025 / 连续两段12句'),p('旧255保持，累计267精选/24组；30观点不变，非全书逐句覆盖。'),p('P023/P026–027完整辅助邻文见正文与JSON。三个被批主张需分开：制度补救、进步归因和法令改变，不把弱主张悄悄加强。'),p('来自观念习俗不排除形成后的反馈；不随心选择不等完全不能改变。世纪尺度须先说明改变的是规则、执行还是习惯。'),p('vertu intrinsèque的效力/优点意涵与具体情境的好坏分层，不把无普遍最佳直接变为完全无作用再批驳。'),p('来源不排反馈早见LB02与原句样例，本轮细化第二卷另一段，不宣首次发现。联系LB17，旧判断无必要不改；阅读路线补原书顺序入口。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：没有普遍最佳，不等没有制度作用',h),p('P024把三个主张打包，反驳一纸法令万能不自动反驳制度任何补救能力。公众没有被说服与论证未成功不能互换，权威名单仍需实际理由。'),p('P025从制度源于观念习俗转向时代产物而非创造者，来源不排后续作用是旧LB02已提出的批评；本轮把各个推论桥、时间和行为层次精读，而不是新增观点。'),p('眼睛/头发颜色类比不能独证制度选择限制；race的生物、文化与历史用法不能互相借用来免于检验。不能任意选择与完全无力不同，长期形成也不单独推出应等待。'),p('制度无固有优劣与另一民族可能不同的评价可相容。未操作化或语义不够明确不等全错；要将情境评价与零因果贡献分开，不加强作者弱句。'),p('LB17原已保情境/零作用区别，30对象不改。统一阅读路线增加原书顺序入口，把序言/三卷章目、旧条目和句册连起；不是以阶段编号替代原书阅读。'),p('267精选/24组非全书，历史总论/引用未新核，独审非外部专家同行评审，图箭头不是实证因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N23 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N23-institution-origins-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
