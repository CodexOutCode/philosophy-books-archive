"""Render N32 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N32-method-range-units.json').read_text())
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

S=[p('方法自述与心理群体对象范围',h),p('N32 / 序言三个主读段及第一卷四个连续段 / 24句'),p('累计458精选35组29套，仍30观点。历史含两特殊句级单位，并非全书逐句或全现代实证。'),p('PREF004/005/012及B1C1P003–006逐句；完整邻文22段见JSON与正文。罗马页码和M.称谓点不作为断句。'),p('自述科学方法不等已展示方法，无学派不等无偏见。可见事实、隐藏原因、实际后果分层，不以复杂性直接排除行动。'),p('偶然共处非单独充分，亦非总必要；预先情绪条件下相聚即行动是另一个强预测，不能删条件后造矛盾。'),p('先有初始特征还是已达完整组织态，直接决定法则适用范围。定义同向不能再重复当成独立经验发现。'),p('本轮到N32整合关闭。最终30条覆盖与剩余清单见当前整合索引，不将资料争议或技术债勾完。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in [s for d in D['dossiers'] for s in d['sentences']]:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('本轮收尾：批评必须允许修订',h),p('30总观点保持逐条原文、条件、判定和改判条件；29条有主要归属句册，LB04由N31关联句册及实质回修覆盖，不能冒称30条各有独立主句册。'),p('有现代来源引用的9条不等9条已证实，更非所有30条已完成现代证据综述。旧N25图与首轮PDF保留历史身份。'),p('N31因书末明确共同体/暂时态而收窄LB04，说明结论可随证据改变。N32另纠LB05正文多出的错误改判条件，主数据结论不作无根据改写。'),p('方法独立性、对象入组、量词、因果桥、价值层与反证条件构成统一读法；书内限定与高尚行为的承认均保留，不迎合全错结论。'),p('本轮原典论证增强完成后不自动开N34。全书逐句、现代研究深核、版本原页及Guillot出处、中文页码/A111、通用排版与应用导入仍开放。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N32 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N32-method-range-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
