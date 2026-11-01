"""G/T02 isolated PDF regression sample. Writes only to --out-dir, never frozen PDFs.

Use: python tools/g_layout_regression.py --out-dir /tmp/lebon-g-layout
"""
import argparse
import json
import re
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

OPEN = set('（《「『【〈“‘')
CLOSE = set('，。！？；：、）》」』】〉”’％%…')
LATIN = re.compile(r"[A-Za-zÀ-ÿ0-9]+(?:[-’'][A-Za-zÀ-ÿ0-9]+)*")
FONT_SIZE = 12
LEADING = 22
COLUMN = 208
CJK_FONT = 'STSong-Light'  # configurable only for explicit embedded-font PDF proofs

def font_runs(text):
    """Track CJK vs Latin script exactly; no unrecorded font fallback."""
    result = []
    at = 0
    for match in LATIN.finditer(text):
        if match.start() > at:
            result.append((CJK_FONT, text[at:match.start()]))
        result.append(('DejaVuSans-G', match.group()))
        at = match.end()
    if at < len(text):
        result.append((CJK_FONT, text[at:]))
    return result

def width(text):
    return sum(pdfmetrics.stringWidth(segment, font, FONT_SIZE) for font, segment in font_runs(text))

def naive_tokens(text):
    """Baseline: char-wise CJK breaking, retains adjacent Latin words."""
    result = []
    pos = 0
    for match in LATIN.finditer(text):
        result.extend(text[pos:match.start()])
        result.append(match.group())
        pos = match.end()
    result.extend(text[pos:])
    return result

def safe_tokens(text):
    """Bind CJK punctuation without reordering source characters.

    Opening punctuation binds to the next token, closing to the previous one.
    Source-level impossible cases (leading close / trailing open) stay unchanged
    so inspect() can report them instead of silently correcting quotations.
    """
    tokens = []
    for token in naive_tokens(text):
        if tokens and (token in CLOSE or tokens[-1][-1] in OPEN):
            tokens[-1] += token
        else:
            tokens.append(token)
    assert ''.join(tokens) == text, 'Safe tokenization must be lossless'
    return tokens


def make_lines(text, max_width, safe):
    """Break to width while preserving exact source text, including spaces."""
    lines, current = [], ''
    for token in (safe_tokens(text) if safe else naive_tokens(text)):
        if current and width(current + token) > max_width:
            lines.append(current)
            current = token
        else:
            current += token
    if current:
        lines.append(current)
    assert ''.join(lines) == text, 'Line breaks must be lossless'
    return lines


def inspect(lines, max_width):
    violations = []
    for index, line in enumerate(lines):
        if line and line[0] in CLOSE:
            violations.append({'line': index + 1, 'type': 'forbidden_line_start', 'value': line[0]})
        if line and line[-1] in OPEN:
            violations.append({'line': index + 1, 'type': 'forbidden_line_end', 'value': line[-1]})
        if width(line) > max_width + 0.01:
            violations.append({'line': index + 1, 'type': 'right_margin_overflow', 'points': round(width(line) - max_width, 2)})
    return violations

def draw_pdf(path, fixture, safe):
    c = canvas.Canvas(str(path), pagesize=A4)
    c.setTitle('G / T02: ' + ('kinsoku regression' if safe else 'before baseline'))
    y = A4[1] - 58
    x = 64
    c.setFont('STSong-Light', 17)
    c.drawString(x, y, 'T02 中文排版回归：' + ('修复后' if safe else '修复前'))
    y -= 35
    c.setFont('STSong-Light', 12)
    c.drawString(x, y, fixture['title'])
    y -= 35
    all_lines = []
    for paragraph in fixture['paragraphs']:
        lines = make_lines(paragraph, COLUMN, safe)
        all_lines.extend(lines)
        for line in lines:
            if y < 76:
                c.showPage()
                y = A4[1] - 60
            left = x
            for font, segment in font_runs(line):
                c.setFont(font, FONT_SIZE)
                c.drawString(left, y, segment)
                left += pdfmetrics.stringWidth(segment, font, FONT_SIZE)
            y -= LEADING
        y -= 18
    c.setStrokeColorRGB(0.5, 0.5, 0.5)
    c.rect(x-8, 43, COLUMN+16, A4[1]-81, stroke=1, fill=0)
    c.setFont('STSong-Light', 9)
    c.drawString(x, 27, '示例为自编回归句；不覆盖历史 PDF')
    c.save()
    return all_lines

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--fixture', type=Path, default=Path(__file__).with_name('g_layout_fixture.json'))
    parser.add_argument('--out-dir', required=True, type=Path)
    args = parser.parse_args()
    fixture = json.loads(args.fixture.read_text(encoding='utf-8'))
    args.out_dir.mkdir(parents=True, exist_ok=True)
    pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
    font = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    if not font.is_file():
        parser.error('DejaVuSans.ttf not present; set up font before reproducing this sample')
    pdfmetrics.registerFont(TTFont('DejaVuSans-G', str(font)))
    before = draw_pdf(args.out_dir/'G-before.pdf', fixture, False)
    after = draw_pdf(args.out_dir/'G-after.pdf', fixture, True)
    report = {'fixture_id': fixture['id'], 'column_width_pt': COLUMN,
              'before': {'lines': len(before), 'violations': inspect(before, COLUMN)},
              'after': {'lines': len(after), 'violations': inspect(after, COLUMN)},
              'latin_font': str(font), 'cjk_font': 'STSong-Light',
              'source_kind': fixture['source'], 'historical_files_touched': False}
    (args.out_dir/'G-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')
    assert not report['after']['violations'], report
    assert report['before']['violations'], 'Fixture does not reproduce a baseline issue'
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
