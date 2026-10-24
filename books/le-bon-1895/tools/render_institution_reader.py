"""N04 reader; leaves the earlier 11-sentence artifact unchanged."""
from pathlib import Path
import json,html,re
from reportlab.platypus import SimpleDocTemplate,Paragraph,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
B=Path(__file__).resolve().parents[1];R=B/'04-visuals'
D=json.loads((B/'02-annotations/sentence-samples/N04-institution-units.json').read_text())
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'));pdfmetrics.registerFont(TTFont('Latin','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
b=ParagraphStyle('b',fontName='STSong-Light',fontSize=10.5,leading=16,wordWrap='CJK',spaceAfter=8,textColor=colors.HexColor('#263d4a'));h=ParagraphStyle('h',parent=b,fontSize=17,leading=23,spaceAfter=15,textColor=colors.HexColor('#0e7490'));q=ParagraphStyle('q',parent=b,fontName='Latin',fontSize=9.5,leading=13,wordWrap='LTR',backColor=colors.HexColor('#edf5f7'),borderPadding=8,spaceAfter=11);sm=ParagraphStyle('sm',parent=b,fontSize=9,leading=13,textColor=colors.HexColor('#64748b'))
def p(s,st=b):
 text=html.escape(s)
 if st.fontName!='Latin':text=re.sub(r"[A-Za-zÀ-ÿ0-9]+(?:[’-][A-Za-zÀ-ÿ0-9]+)*",lambda m:'<font name="Latin">'+m.group(0)+'</font>',text)
 return Paragraph(text,st)
S=[p('保留制度，不等于撤回批评',h),p('《乌合之众》 N04 / 2组、22个完整句'),p('陪审章P016全部4句；普选章P024–026连续三段18句。P025的精英等级反对意见完整保留，不只摘支持制度的句子。'),p('每句给原文、自译、指代、量词与连接、推理、规范立场、邻文和检验边界。相容不是已证真实，张力也不一定是形式矛盾。'),p('这是新增句册；原3组11句另册原样保留，合计5组33句，不是全书逐句覆盖率。首轮/N01/N02验收与N04分开。'),p('连续句全文按S01转录精确保留，含原页标记。段号/句ID为项目键，不是用户中文第35页。完整相邻原段、边界和哈希见N04-institution-units.json；本册不把邻文简述伪称原典全文。'),p('来源：1895法文公版转录，中文逐句释义为本项目自译。历史司法例证尚未独立案卷核查，不作现代法律事实或法律建议。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm" color="#0e7490">S01: Project Gutenberg #24007</link>',q),PageBreak()]
labels=[('referents_zh','指代'),('quantifiers_connectives_zh','量词与连接'),('inference_and_hidden_bridge_zh','推理桥梁'),('descriptive_to_normative_zh','规范立场'),('context_and_counterevidence_zh','邻文与反证'),('modern_testability_zh','检验边界')]
for d in D['dossiers']:
 for i,s in enumerate(d['sentences']):
  S += [p(d['parent_annotation_id']+' / '+d['title_zh'],h),p(s['sentence_id'],sm)]
  if i==0:S.append(p(d['selection_note_zh'],sm))
  S.extend([p(s['exact_text_fr'],q),p('自译：'+s['translation_zh'])])
  for k,l in labels:S.append(p(l+'：'+s[k]))
  S.extend([p('SHA-256: '+s['sha256'],ParagraphStyle('hash',parent=sm,fontName='Latin',fontSize=7.5,wordWrap='LTR')),PageBreak()])
S.extend([p('语境核查与未完成事项',h),p('本书把castes归为同质群体，并以相同职业及相近教育/环境界定；本段主要指司法等职业集团。陪审与职业法官不能简化成群体与个人之比。'),p('国民议会历史说明确认1848所谓普选为男性选举权，女性投票权扩展至1944；因此1895语境不等于今日不分性别的成年投票权。本页只用这一边界，不推断当年所有资格规则。'),Paragraph('<link href="https://www2.assemblee-nationale.fr/decouvrir-l-assemblee/juniors/histoire/1848-1852-la-iie-republique" color="#0e7490">H01: Assemblee nationale, 1848-1852 La IIe Republique</link>',q),p('完整来源与查阅范围见01-sources/N04-HISTORICAL-CONTEXT.md。选举页原句中的宗教审判是作者假设，不是本项目已核历史个案。文明等级、战争归责、社会主义预言与法官无罪率全称，均不因具有修辞效果就得到验证。'),p('N03仍是独立扫描/转录争议任务；其状态不因N04新增句册而完成。N04只按自己的连续22句、分析、真实视觉、独审和远端验收计分。')])
def footer(c,d):
 c.setFont('STSong-Light',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(40,24,'连续句群 / 制度选择与事实判断分开');c.drawRightString(A4[0]-40,24,str(d.page))
SimpleDocTemplate(str(R/'N04-institution-close-reading.pdf'),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=38,bottomMargin=42).build(S,onFirstPage=footer,onLaterPages=footer)
