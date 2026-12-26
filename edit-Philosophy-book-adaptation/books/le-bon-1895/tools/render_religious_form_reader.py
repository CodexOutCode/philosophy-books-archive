"""Render N16 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N16-religious-form-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('宗教形式的定义、必要性与同源解释',h),p('N16 / B1C4-P004–P007 / 四段10完整句'),p('旧180保持，累计190精选/16组；N12另3省略片段不计，不是全书覆盖。'),p('P003与P008完整邻文见批注与JSON。旧LB15已有定义/循环问题，本轮不新增观点。'),p('作者扩展定义不等日常宗教的唯一概念，也不是关于现实宗教人群的普遍负面事实。'),p('按特征作跨对象比较可以有启发；分类内必有、实际经验必要性、同等程度与共同原因却是不同主张。'),p('历史案例未独核，没有新增现代实验；不引入现代敏感人物或现实操纵策略。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：标签不是共同原因',h),p('P004从观察到命名，命名可帮助比较但不能反向证明观察全称。P005按特征跨神祇、英雄和政治观念分类，必须保留只要满足前述条件，不能说凡政治意见都宗教化。'),p('定义内包含盲从/狂热时，必要伴随可能只是类别规则；P007扩至相信拥有幸福秘密者、所有被信念激起的组群者，则需经验举证和例外检验。'),p('同等程度是额外比较；内心全部投入不由外表热烈自动识别。群体与对象间可能反馈，不等无意识机制已经测出。'),p('两个历史案例归同类不独证来自同一原因；不扩革命/宗教裁判史。作者的特设宽义标签不能自然化为现实宗教群体固有负面属性。'),p('190精选非全书覆盖；独审是另一非作者代理复核，非外部专家同行评审。可编辑图箭头是论证关系，不是因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N16 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N16-religious-form-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
