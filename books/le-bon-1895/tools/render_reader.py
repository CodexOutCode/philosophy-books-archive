from pathlib import Path
import json,html,math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,SimpleDocTemplate,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
B=Path(__file__).resolve().parents[1]; V=B/'04-visuals';A=json.loads((B/'02-annotations/annotations.json').read_text())[:10]
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
body=ParagraphStyle('body',fontName='STSong-Light',fontSize=11,leading=18,spaceAfter=10,wordWrap='CJK',textColor=colors.HexColor('#243747'))
head=ParagraphStyle('head',parent=body,fontSize=19,leading=27,spaceAfter=18,textColor=colors.HexColor('#0c5267'))
small=ParagraphStyle('small',parent=body,fontSize=9,leading=13,textColor=colors.HexColor('#506172'))
quote=ParagraphStyle('quote',parent=body,fontName='Latin',wordWrap='LTR',fontSize=10,leading=14,backColor=colors.HexColor('#f1f5f8'),borderPadding=10,spaceAfter=14)
para=lambda text,st=body:Paragraph(html.escape(text).replace('Félix Alcan','<font name="Latin">Félix Alcan</font>'),st)
story=[para('乌合之众：先读原句，再判断',head),para('首轮阅读批注 / 第一批 LB-01 至 LB-10'),para('Gustave Le Bon / Psychologie des foules / 1895'),Spacer(1,20),para('本册区分原句、自译、论证重构与批注。它既不把一部有历史作用的作品当成现代实证教科书，也不把作者没有说过的话作为反驳对象。'),para('如何使用：先看每页顶部原典锚点与法文节引；再检查从前提到结论的跳跃；最后比较限定条件和暂定判断。完整所引段落、哈希及可编辑数据见仓库02-annotations/annotations.json。'),para('重要阅读发现：勒庞明确承认群体可能有德和英勇，并限定本章主要研究“完全组织”状态；因此要批评的是具体断言与机制，而非“他认为所有人群永远邪恶”这一稻草人。'),para('底本：Project Gutenberg #24007（法文标题页1895年Félix Alcan版转录）。锚点为本项目自编HTML段索引，不是原书段号或用户中文第35页。中文释义为项目自译。'),para('首轮总目标30条。本册仅10条，不代表全部研究完成。现代证据另立源卡，未读论文不伪称已证实或证伪。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm" color="#0c5267">S01: Project Gutenberg #24007</link>',ParagraphStyle('url',parent=small,fontName='Latin',wordWrap='LTR')),para('生成：2026-10-24。查阅来源与审计、Todo及交接记录以仓库对应目录为准。',small),PageBreak()]
for i,c in enumerate(A):
 story += [para(c['id']+'  '+c['title'],head),para('原典 S01 | '+', '.join(c['anchors']),small),para(c['quote_fr'],quote),para('自译：'+c['translation_zh']),para('论证重构：'+c['argument_reconstruction']),para('批注：'+c['critical_annotation']),para('适用条件与替代解释：'+c['conditions_and_alternative']),para('暂定判断：'+c['verdict']),para('信度：'+c['confidence'],small),para('什么证据会改变判断：'+c['revision_trigger'],small)]
 if i<len(A)-1:story.append(PageBreak())
def footer(c,d):
 c.setFont('STSong-Light',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(42,23,'原典 / 机制 / 条件 / 研究批注而非原著译本');c.drawRightString(A4[0]-42,23,str(d.page))
SimpleDocTemplate(str(V/'annotated-reader-first10.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=42).build(story,onFirstPage=footer,onLaterPages=footer)
# Directed, typed reading map: edges are analytical references, not estimated causality.
edges=[('LB-01','LB-06','method-test'),('LB-02','LB-03','scope-revision'),('LB-03','LB-04','scope-tension'),('LB-04','LB-10','textual-qualification'),('LB-05','LB-06','definition-scope'),('LB-06','LB-08','testability'),('LB-07','LB-08','argument-dependency'),('LB-07','LB-09','mechanism-gap'),('LB-09','LB-10','alternative-mechanism'),('LB-08','LB-10','distinct-dimensions')]
nodes=[{'id':c['id'],'label':c['title'],'annotation_path':'../02-annotations/01-foundations.md','anchors':c['anchors']} for c in A]
(V/'argument-network.json').write_text(json.dumps({'note':'Reading/argument relations, not measured causal effects; first 10 claims only.','nodes':nodes,'edges':[{'source':s,'target':t,'type':k} for s,t,k in edges]},ensure_ascii=False,indent=2))

import subprocess
subprocess.run(['dot','-Tsvg',str(V/'argument-network.dot'),'-o',str(V/'argument-network.svg')],check=True)
print('rendered',V)
