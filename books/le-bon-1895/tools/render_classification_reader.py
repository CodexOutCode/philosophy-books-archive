"""Render N10 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N10-classification-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('分类、责任感与本书范围',h),p('N10 / B3C1-P015–P020 / 连续13完整句'),p('匿名责任不是新发现；旧LB-25与原11句已有讨论。本轮逐句区分心理责任感、制度条件、类型与组织程度。'),p('沿用P007–P008间既有表键B3C1-T01，核原HTML及行锚，不重排旧段号；独立表早已入库，不称补漏。'),p('旧100句保持，加13为113精选完整句；五行表不计句数。原p索引不等完整原书覆盖或全书句数分母。'),p('同质依共同联结维度，不必所有背景一致；caste按本章职业/角色解释，不机械译印度种姓。'),p('本书只研究异质群体的范围限制与另卷预留均保留，未核续卷出版；不据此免除超范围断言的举证。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
T=json.loads((B/'01-sources/N10-CLASSIFICATION-TABLE.json').read_text())
S += [p('原分类表：B3C1-T01',h),p('原位置B3C1-P007后、P008前；公版电子转录，非初版页影。')]
rows=[[p('原左列'),p('原右列')]]+[[p(c,q) for c in r['cells_exact_whitespace_normalized']] for r in T['rows']]
table=Table(rows,colWidths=[155,360],hAlign='LEFT');table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#b6c8ce')),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dbecef')),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]));S += [table,Spacer(1,16),p('左列空白保持原排版；其归属由同组版面承接，不补成原文字。原行键R01–R05、完整HTML及指纹在源JSON。'),p('表中castes ouvrières未在P018两例重复，并非正文否定该例；Classe/paysans与正文classe agricole保留措辞差别，不擅统一范围。'),p('表行不计完整句；原段索引只含p元素，不能据它声明全书所有文字/句数已收。'),PageBreak()]
S += [p('阶段回顾：类别不自动成为解释',h),p('责任感是心理状态，不是法律责任是否存在；有处罚不能直接反驳零感受，匿名也不证明没有自我约束。'),p('职业共同与教育环境大体相似之间是经验桥梁，不是同义；作者保留大体，不能改成完全再反驳。'),p('信念、职业、利益习惯提供比较维度，现实可交叉；最高组织程度仍需量尺。'),p('原书范围限定为异质群体，后续选典型不等总体随机代表。既有分类表提供完整语境，不重排历史段锚。'),p('统一路线与当前Todo只作入口；原文及批注是主参考。独立复核不等外部专家同行评审。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N10 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N10-classification-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
