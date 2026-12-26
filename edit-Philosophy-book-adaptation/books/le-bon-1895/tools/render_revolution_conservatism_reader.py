"""Render N24 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N24-revolution-conservatism-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿŒœ0-9·]+(?:[’-][A-Za-zÀ-ÿŒœ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('革命行动、保守实质与技术反事实',h),p('N24 / B1C2-P053–P054 / 连续两段13句'),p('旧267保持，累计280精选/25组；30观点不变，非全书逐句覆盖。'),p('辅助P052/P055及B2C1-P016/P018、B2C4-P007全文见正文和JSON；N18已经细读的条件链不再计数。'),p('暴烈行动与长期革新不同，但短暂爆发不独证后果短暂。无意识到世代遗传再到极端保守，需要解释桥梁。'),p('制度名号与实质须事先界定，不能把任何持久改变都事后叫表面。历史等级类比不作为现代样本分类。'),p('技术反事实有两路：不能实现，或只能付出反复革命/屠杀代价。民主权力与群体力量并非无需说明的同一单位。'),p('LB13原已含多尺度与反事实问题，本轮补句级限定而非首次发现；联系N18/N23，不新增观点。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
S += [p('阶段回顾：短时激烈与长期结果不能互换',h),p('革命倾向不占主导不等从无反叛；爆发短暂不等后果短暂。作者较弱限定须保留，同时不能让弱句替后面所有/仅仅的强句免责。'),p('无意识—遗传—保守及疲倦—奴役两条桥梁都需具体机制。历史个案未独核，本轮仅分析叙述如何承担证明，不把它包装为实验。'),p('名号/实质、频繁移动/深层持续可以相容；但事后将每种反例排为表面会妨碍反证。实质指标与回归尺度必须先定。'),p('B2C1承认破旧才进步，B2C4承认衰弱信念可被革命扫除；须对齐对象/时间看张力，不急判形式矛盾或自动和解。'),p('技术反事实保留两个结局，政治单位转换与时序不替代因果证据。文明幸运是依赖该反事实的价值评价，不是另一项独立证据。'),p('旧LB13已有主要边界，30对象不改，原书顺序路线补第一卷此链入口；280精选25组不等全书完成。独审不是外部学术同行评审，图箭头不是经验效应。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N24 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N24-revolution-conservatism-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
