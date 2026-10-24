"""Render N19 selected sentences; leaves prior readers untouched."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];D=json.loads((B/'02-annotations/sentence-samples/N19-parliament-limits-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10,leading=14,wordWrap='CJK',spaceAfter=7,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=7,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=8.5,leading=12)
def p(s,st=b):
 t=html.escape(s)
 if st.fontName!='Latin':t=re.sub(r'[A-Za-zÀ-ÿ0-9·]+(?:[’-][A-Za-zÀ-ÿ0-9·]+)*',lambda m:'<font name="Latin">'+m.group(0)+'</font>',t)
 return Paragraph(t,st)
S=[p('议会影响的界限、意见与投票',h),p('N19 / B3C5-P008–P012 / 五段11完整句'),p('旧213保持，累计224精选/19组；N12三片段不计。原注25作全段辅助解读，不另计新增句数。'),p('本册另附原注25与当前LB29修订页：细句发现返回主观点，不只增加分册。LB14移除无原文人数依据的多数，记录在阶段回顾及前后数据中。'),p('意见、公开立场与表决分开，保留地方/一般议题、先前影响和未有既定意见的条件；未具名议员引语不是已核历史统计。'),p('当前JSON/正文/图谱同步；既有PDF作为历史快照保留字节。其余28观点不改，仍30观点，不是全书覆盖率。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm">S01 / Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('translation_zh','自译'),('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范/修辞'),('context_and_counterevidence_zh','邻文/反例'),('modern_testability_zh','检验边界')]
for u in D['dossiers'][0]['sentences']:
 S+=[p(u['paragraph_anchor']+' / 连续句精读',h),p(u['sentence_id'],sm),p(u['exact_text_fr'],q)]
 for k,label in labels:S.append(p(label+'：'+u[k]))
 S.append(PageBreak())
note=D['footnote_context'];A={x['id']:x for x in json.loads((B/'02-annotations/annotations.json').read_text())};c=A['LB-29']
S += [p('原注25：意见与投票不是同一变量',h),p('B3C5-P073 / 全段辅助解读，不计新增句数'),p(note['text_fr'],q),p(note['translation_zh']),p(note['analysis_zh']),p('脚注没有给出议员姓名或可核文献位置。本项目只确认作者援引了这段话，以及它与正文绝对固定的支持关系；不声称历史真实性已独核。'),p('译词边界：bouilleurs de cru仅据法兰西学院第八版词典核为使用自家收获物蒸馏的人，不给1895或当前税制事实。官方检索条目可读，直接打开本轮缓存失败。'),Paragraph('<link href="https://www.dictionnaire-academie.fr/article/A8B1138">Lexical reference / Academie francaise, 8e edition</link>',q),PageBreak(),p('当前LB29修订页：保留限定，补足变量',h),p(c['title']),p('论证重构：'+c['argument_reconstruction']),p('批注：'+c['critical_annotation']),p('条件：'+c['conditions_and_alternative']),p('判断：'+c['verdict']),p('引语真伪尚待核；前后完整记录：02-annotations/revisions/N19-CLAIM-REVISIONS.json。旧PDF不覆盖，当前JSON/正文/图谱已同步。'),PageBreak(),p('阶段回顾：细句必须返回主观点',h),p('LB29新增脚注25稳定锚，明确意见改变与投票稳定可并存。作者的制度限定与议会优点不撤销；行为不变不能独证心理无理性。N02待合并字段改成清楚的历史状态引用，不伪称本阶段已远端完成。'),p('LB14旧句写多数观众，但原文没有人数比例。本轮改为作者一般叙述中的观众，并保留未立即行动。总体判断不变，完整前后对象已存档。'),p('回看近期相关LB10/14/15/20/24/29：定义与经验、条件与预测、信念与行动这些深化不支持把旧结论一律改得更负面。仅两项有明确文字/证据改进需要才修，其他28条与基线相同。'),p('议会模型的地方/一般、先前/现场、多领袖竞争值得保留；仍须防以结果反定义议题或无先前意见。无名引语、法案例子不升级统计，不扩现实政治策略。'),p('224精选/19组非全书覆盖；独审非外部专家同行评审。可编辑图箭头不是因果估计。')]
def footer(c,d):
 c.setFont('STSong-Light',8);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'N19 / 原句细读 / 非全书覆盖');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(B/'04-visuals/N19-parliament-limits-reading.pdf'),pagesize=A4,leftMargin=40,rightMargin=40,topMargin=36,bottomMargin=38).build(S,onFirstPage=footer,onLaterPages=footer)
