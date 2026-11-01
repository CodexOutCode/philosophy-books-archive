"""G/T02 opt-in, non-destructive preview of the existing 30-claim reading edition.

This is a *new* script derived from render_complete_reader.py. It never writes
the old 04-visuals/annotated-reader-30.pdf. Requires a user-selected CJK font
and an explicit destination outside the book project directory.

Example:
python books/le-bon-1895/tools/g_render_complete_reader_preview.py \\
 --output /tmp/lebon-reader-preview.pdf \\
 --cjk-font /usr/share/fonts/truetype/arphic/uming.ttc --cjk-face 0

Developer note: Do not claim output bytes/pages match the frozen 32-page PDF.
"""
from pathlib import Path
import argparse
import os
import tempfile
import re
import ast
from g_reader_pdf_preflight import inspect_pdf
from g_kinsoku_paragraph import safe_paragraph
import json,html,math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph,SimpleDocTemplate,PageBreak,Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
B=Path(__file__).resolve().parents[1]
V=B/'04-visuals'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',required=True,type=Path,help='New PDF outside books/le-bon-1895/')
parser.add_argument('--cjk-font',required=True,type=Path,help='Legally installed local TrueType CJK .ttf/.ttc file')
parser.add_argument('--cjk-face',type=int,default=0,help='TTC index')
parser.add_argument('--latin-font',type=Path,default=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
parser.add_argument('--annotations',type=Path,default=B/'02-annotations/annotations.json')
parser.add_argument('--smoke-subset',action='store_true',help='Explicitly label non-30-card diagnostic fixture')
parser.add_argument('--allow-layout-failures',action='store_true',help='Diagnostic only: save PDF despite CJK line-break warnings')
args=parser.parse_args()
dest=args.output.expanduser().resolve()
if dest==B or B in dest.parents:
    parser.error('output must be outside the source book tree, to protect N01-N32')
if dest.exists() or not dest.parent.is_dir():
    parser.error('output exists or parent directory does not exist: refuse overwrite')
if args.cjk_face<0:
    parser.error('--cjk-face must be nonnegative')
if not args.cjk_font.is_file() or not args.latin_font.is_file():
    parser.error('font path missing; no implicit substitution')
A=json.loads(args.annotations.read_text(encoding='utf-8'))
if not isinstance(A,list) or not A:
    parser.error('annotations must be a nonempty array')
if not args.smoke_subset and (len(A)!=30 or [c.get('id') for c in A] != ['LB-%02d'%n for n in range(1,31)]):
    parser.error('complete-reader preview requires exact LB-01..LB-30 unless --smoke-subset')
# This script is a preview; do not independently publish if source has changed.
pdfmetrics.registerFont(TTFont('G-CJK-Embedded',str(args.cjk_font.expanduser().resolve()),subfontIndex=args.cjk_face))
pdfmetrics.registerFont(TTFont('Latin',str(args.latin_font.expanduser().resolve())))
# Verify glyphs before rendering: no implicit .notdef for annotated CJK.
used=set()
for card in A:
    for key in ('id','title','anchors','translation_zh','argument_reconstruction',
                'critical_annotation','conditions_and_alternative','verdict',
                'confidence','empirical_scope','revision_trigger'):
        value=card.get(key,'')
        if isinstance(value,list): value=', '.join(str(v) for v in value)
        used.update(str(value))
# Literal CJK strings on pages, including headings and footer, also need coverage.
for node in ast.walk(ast.parse(Path(__file__).read_text(encoding='utf-8'))):
    if isinstance(node,ast.Constant) and isinstance(node.value,str):
        used.update(node.value)
coverage=pdfmetrics.getFont('G-CJK-Embedded').face.charWidths
missing=sorted(x for x in used if ord(x)>127 and ord(x) not in coverage)
if missing:
    parser.error('CJK face lacks required non-ASCII glyphs: '+''.join(missing[:30]))
body=ParagraphStyle('body',fontName='G-CJK-Embedded',fontSize=10.5,leading=16.5,spaceAfter=10,wordWrap='CJK',textColor=colors.HexColor('#243747'))
head=ParagraphStyle('head',parent=body,fontSize=17,leading=24,spaceAfter=18,textColor=colors.HexColor('#0c5267'))
small=ParagraphStyle('small',parent=body,fontSize=9,leading=13,textColor=colors.HexColor('#506172'))
quote=ParagraphStyle('quote',parent=body,fontName='Latin',wordWrap='LTR',fontSize=10,leading=14,backColor=colors.HexColor('#f1f5f8'),borderPadding=10,spaceAfter=14)
def para(text, st=body):
    # Paragraph's built-in CJK wrapping permits forbidden Chinese punctuation
    # at line starts. Our explicit hard breaks avoid changing the source text.
    if st.fontName == 'Latin':
        return Paragraph(html.escape(text), st)
    return safe_paragraph(text, st, max_width=A4[0] - 84 - 12)
story=[para('乌合之众：先读原句，再判断',head),para(('技术烟测（仅 %d 条，非完整读本）' % len(A)) if args.smoke_subset else '首轮阅读批注 / LB-01 至 LB-30'),para('Gustave Le Bon / Psychologie des foules / 1895'),Spacer(1,20),para('本册区分原句、自译、论证重构与批注。它既不把一部有历史作用的作品当成现代实证教科书，也不把作者没有说过的话作为反驳对象。'),para('如何使用：先看每页顶部原典锚点与法文节引；再检查从前提到结论的跳跃；最后比较限定条件和暂定判断。完整所引段落、哈希及可编辑数据见仓库02-annotations/annotations.json。'),para('重要阅读发现：勒庞明确承认群体可能有德和英勇，并限定本章主要研究“完全组织”状态；因此要批评的是具体断言与机制，而非“他认为所有人群永远邪恶”这一稻草人。'),para('底本：Project Gutenberg #24007（法文标题页1895年Félix Alcan版转录）。锚点为本项目自编HTML段索引，不是原书段号或用户中文第35页。中文释义为项目自译。'),para('本册含首轮30条与N01/N02/N04修订；N04另有22句连续精读册。现代源卡和最小历史语境见01-sources；局部研究不等于全书验证。'),Paragraph('<link href="https://www.gutenberg.org/files/24007/24007-h/24007-h.htm" color="#0c5267">S01: Project Gutenberg #24007</link>',ParagraphStyle('url',parent=small,fontName='Latin',wordWrap='LTR')),para('原版读本设计于2026-10-24；本文件由 G/T02 安全预览脚本另行生成，未覆盖旧 PDF。',small),PageBreak()]
for i,c in enumerate(A):
 story += [para(c['id']+'  '+c['title'],ParagraphStyle('smalltitle'+c['id'],parent=head,fontSize=15.5,leading=22) if c['id'] in ['LB-14','LB-23'] else head),para('原典 S01 | '+', '.join(c['anchors']),small),para(c['quote_fr'],quote),para('自译：'+c['translation_zh']),para('论证重构：'+c['argument_reconstruction']),para('批注：'+c['critical_annotation']),para('适用条件与替代解释：'+c['conditions_and_alternative']),para('暂定判断：'+c['verdict']),para('信度：'+c['confidence'],small),para('证据适配：'+c['empirical_scope'],small),para('什么证据会改变判断：'+c['revision_trigger'],small)]
 if i<len(A)-1:story.append(PageBreak())
def footer(c,d):
 c.setFont('G-CJK-Embedded',9);c.setFillColor(colors.HexColor('#64748b'));c.drawString(42,23,'原典 / 机制 / 条件 / 研究批注而非原著译本');c.drawRightString(A4[0]-42,23,str(d.page))
story.append(PageBreak())
story.append(para('来源查阅与研究边界',head))
for ident,title,url in [('M01', '匿名与局部规范', 'https://doi.org/10.1177/01461672012710001'), ('M02', '爆炸幸存者的互助叙述', 'https://doi.org/10.1177/028072700902700104'), ('M03', '模拟疏散与身份条件', 'https://doi.org/10.3758/BRM.41.3.957'), ('M04', '代表性与魅力评价', 'https://doi.org/10.1348/014466605X41986'), ('M05', '重复与真确评分', 'https://doi.org/10.1037/xge0000098'), ('M06', '准确性焦点的边界', 'https://doi.org/10.1016/j.cognition.2019.104054'), ('M07', '讨论后跨视角信息混入', 'https://doi.org/10.1002/acp.885'), ('M08', '协作访谈与条件性纠错', 'https://doi.org/10.1111/lcrp.12097'), ('M09', '互动解题与名义最佳基线', 'https://doi.org/10.1037/0022-3514.90.4.644'), ('M10', '共享/分散资料下的选择', 'https://doi.org/10.1037/0022-3514.48.6.1467')]:
 story.append(para(ident+' '+title,small))
 story.append(Paragraph('<link href="'+url+'" color="#0c5267">'+url+'</link>',ParagraphStyle('link'+ident,parent=small,fontName='Latin',wordWrap='LTR')))
story.append(para('这些研究的完整书目信息、样本、操作化、排除、结果与局限见仓库源卡。这里未重算原始数据、未作系统综述。观点图的关系是编辑判断，不是模型估计。'))
# Atomic publish-without-clobber: render in the requested output directory,
# then create a *new* hard link. Even an intervening file creation is safe.
fd,tmp_name=tempfile.mkstemp(prefix='.g-reader-',suffix='.pdf',dir=dest.parent)
os.close(fd)
tmp=Path(tmp_name)
try:
    SimpleDocTemplate(str(tmp),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=38,bottomMargin=42).build(story,onFirstPage=footer,onLaterPages=footer)
    lint = inspect_pdf(tmp, expected_claims=(0 if args.smoke_subset else 30))
    if lint['status'] != 'PASS':
        print('PDF PREVIEW PRE-PUBLISH LINT FAILED:',json.dumps(lint,ensure_ascii=False,indent=2))
        if not args.allow_layout_failures:
            raise SystemExit('Blocked: CJK punctuation/font/text preflight failed; existing PDFs remain untouched')
        print('WARNING: diagnostic-only PDF with unresolved layout defects')
    os.link(tmp,dest)  # fails with FileExistsError rather than overwriting
    print('G reader preview written:',dest)
finally:
    tmp.unlink(missing_ok=True)
