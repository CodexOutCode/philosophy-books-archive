"""Render N06 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N06-hierarchy-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9]+(?:[’-][A-Za-zÀ-ÿ0-9]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('从等级类比到举证豁免',h),p('N06 / B1C2-P003–P007 / 连续14完整句'),p('不把有偏见的原句淡化，也不把所有句子都判成同一个错误。'),p('这一组深化旧LB-11，观点名单仍30项。旧33句保留，新增14句后共47句精选，不是全书逐句覆盖率。'),p('阅读路径：篇章承诺→等级类比→推迟证明→大多数限定→生理主导解释→刺激/能力二分→正负行为双向。'),p('每句保留法文、自译、指代、量词、推理桥梁、规范与邻文、检验边界。正文以电子转录暂作底本，不把等待扫描变成整项停工。'),p('配套N06-argument-controls.json/.canvas/.svg为可编辑论证节点，不是实证因果图：节点和边均可追溯原段、可修订；不诊断作者私人动机。'),p('现代M11只校准分类方法，不宣称每项生理/性别/年龄命题都已经由本项目实验推翻。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：批评保持可撤销',h),p('可直接确认：P004的等级排序和免证式受众划分是原句事实。可分析：相似行为不足以证同机制，表现/能力/神经定位不是同一层。仍待实证：具体条件下的抑制能力、刺激反应和群体差异。'),p('限定不能丢：P005大多数，P006几乎/可能、执行可完善，P007随刺激而慷慨或残酷。它们不自动化解强全称，也不能被恶行叙述抹去。'),p('P012只作为章内回指：种族/民族词和女性化排序延续，所列战争/政府轶事未在本轮核史料，不算新增逐句覆盖。'),p('反例控制：先定对象和情境，再查拒绝、协商、纠错或自保是否出现；不能遇反例后才宣布那不是心理群体。一个反例可限制全称，不证明所有群体都理性。'),p('旧批注与审计历史不覆盖；独立复核不等同外部专家同行评审。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N06 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N06-hierarchy-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
