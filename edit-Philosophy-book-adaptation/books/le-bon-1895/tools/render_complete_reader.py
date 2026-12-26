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
B=Path(__file__).resolve().parents[1]; V=B/'04-visuals';A=json.loads((B/'02-annotations/annotations.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
body=ParagraphStyle('body',fontName='STSong-Light',fontSize=10.5,leading=16.5,spaceAfter=10,wordWrap='CJK',textColor=colors.HexColor('#243747'))
head=ParagraphStyle('head',parent=body,fontSize=17,leading=24,spaceAfter=18,textColor=colors.HexColor('#0c5267'))
small=ParagraphStyle('small',parent=body,fontSize=9,leading=13,textColor=colors.HexColor('#506172'))
quote=ParagraphStyle('quote',parent=body,fontName='Latin',wordWrap='LTR',fontSize=10,leading=14,backColor=colors.HexColor('#f1f5f8'),borderPadding=10,spaceAfter=14)
para=lambda text,st=body:Paragraph(html.escape(text).replace('Félix Alcan','<font name="Latin">Félix Alcan</font>'),st)
story=[para('乌合之众：先读原句，再判断',head),para('首轮阅读批注 / LB-01 至 LB-30'),para('Gustave Le Bon / Psychologie des foules / 1895'),Spacer(1,20),para('本册区分原句、自译、论证重构与批注。它既不把一部有历史作用的作品当成现代实证教科书，也不把作者没有说过的话作为反驳对象。'),para('如何使用：先看每页顶部原典锚点与法文节引；再检查从前提到结论的跳跃；最后比较限定条件和暂定判断。完整所引段落、哈希及可编辑数据见仓库02-annotations/annotations.json。'),para('重要阅读发现：勒庞明确承认群体可能有德和英勇，并限定本章主要研究“完全组织”状态；因此要批评的是具体断言与机制，而非“他认为所有人群永远邪恶”这一稻草人。'),para('底本：Project Gutenberg #24007（法文标题页1895年Félix Alcan版转录）。锚点为本项目自编HTML段索引，不是原书段号或用户中文第35页。中文释义为项目自译。'),para('本册含首轮30条与N01/N02/N04修订；N04另有22句连续精读册。现代源卡和最小历史语境见01-sources；局部研究不等于全书验证。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm" color="#0c5267">S01: Project Gutenberg #24007</link>',ParagraphStyle('url',parent=small,fontName='Latin',wordWrap='LTR')),para('生成：2026-10-24。查阅来源与审计、Todo及交接记录以仓库对应目录为准。',small),PageBreak()]
for i,c in enumerate(A):
 story += [para(c['id']+'  '+c['title'],ParagraphStyle('smalltitle'+c['id'],parent=head,fontSize=15.5,leading=22) if c['id'] in ['LB-14','LB-23'] else head),para('原典 S01 | '+', '.join(c['anchors']),small),para(c['quote_fr'],quote),para('自译：'+c['translation_zh']),para('论证重构：'+c['argument_reconstruction']),para('批注：'+c['critical_annotation']),para('适用条件与替代解释：'+c['conditions_and_alternative']),para('暂定判断：'+c['verdict']),para('信度：'+c['confidence'],small),para('证据适配：'+c['empirical_scope'],small),para('什么证据会改变判断：'+c['revision_trigger'],small)]
 if i<len(A)-1:story.append(PageBreak())
def footer(c,d):
 c.setFont('STSong-Light',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(42,23,'原典 / 机制 / 条件 / 研究批注而非原著译本');c.drawRightString(A4[0]-42,23,str(d.page))
story.append(PageBreak())
story.append(para('来源查阅与研究边界',head))
for ident,title,url in [('M01', '匿名与局部规范', 'https://doi.org/10.1177/01461672012710001'), ('M02', '爆炸幸存者的互助叙述', 'https://doi.org/10.1177/028072700902700104'), ('M03', '模拟疏散与身份条件', 'https://doi.org/10.3758/BRM.41.3.957'), ('M04', '代表性与魅力评价', 'https://doi.org/10.1348/014466605X41986'), ('M05', '重复与真确评分', 'https://doi.org/10.1037/xge0000098'), ('M06', '准确性焦点的边界', 'https://doi.org/10.1016/j.cognition.2019.104054'), ('M07', '讨论后跨视角信息混入', 'https://doi.org/10.1002/acp.885'), ('M08', '协作访谈与条件性纠错', 'https://doi.org/10.1111/lcrp.12097'), ('M09', '互动解题与名义最佳基线', 'https://doi.org/10.1037/0022-3514.90.4.644'), ('M10', '共享/分散资料下的选择', 'https://doi.org/10.1037/0022-3514.48.6.1467')]:
 story.append(para(ident+' '+title,small))
 story.append(Paragraph('<link href="'+url+'" color="#0c5267">'+url+'</link>',ParagraphStyle('link'+ident,parent=small,fontName='Latin',wordWrap='LTR')))
story.append(para('这些研究的完整书目信息、样本、操作化、排除、结果与局限见仓库源卡。这里未重算原始数据、未作系统综述。观点图的关系是编辑判断，不是模型估计。'))
SimpleDocTemplate(str(V/'annotated-reader-30.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=42).build(story,onFirstPage=footer,onLaterPages=footer)
