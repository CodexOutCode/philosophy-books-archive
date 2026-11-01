"""G/T02: read actual annotation JSON and render isolated CJK regression PDFs.

Run: python tools/g_corpus_regression.py --annotations 02-annotations/annotations.json --out-dir /tmp/lebon-g-corpus
Requires existing g_layout_regression.py and ReportLab. Never overwrites frozen PDFs.
"""
import argparse
import json
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from g_layout_regression import make_lines, inspect, font_runs, FONT_SIZE

FIELDS = ('title', 'translation_zh', 'critical_annotation', 'conditions_and_alternative', 'verdict')

def analyse(items, column):
    rows = []
    for card in items:
        for field in FIELDS:
            if not isinstance(card.get(field), str) or not card[field]:
                continue
            text = card[field]
            lines = make_lines(text, column, True)
            preserved = ''.join(lines) == text
            rows.append({'id': card['id'], 'field': field, 'lines': len(lines),
                         'exact_character_content_preserved': preserved,
                         'violations': inspect(lines, column), '_lines': lines})
    return rows

def draw_pdf(path, items, rows, column):
    """Write a proof PDF with two-line continuation guard.

    A PDF may pass character/width tests yet leave a single body line on a
    nearly empty final page. Split each field into bounded chunks with a
    minimum two-line continuation whenever its length permits.
    """
    c = canvas.Canvas(str(path), pagesize=A4)
    c.setTitle('G / T02 actual annotation layout regression')
    x, y, pages, drawn = 48, A4[1] - 46, 1, 0

    def new_page():
        nonlocal y, pages
        c.showPage()
        pages += 1
        y = A4[1] - 48

    c.setFont('STSong-Light', 12)
    c.drawString(x, y, f'G / T02 实际批注检查，栏宽 {column} pt')
    y -= 34
    for item in items:
        for row in (r for r in rows if r['id'] == item['id']):
            if y < 18 + 75 + 21:
                new_page()
            c.setFont('STSong-Light', 9)
            c.drawString(x, y, item['id'] + ' / ' + row['field'])
            y -= 18
            all_lines = row['_lines']
            i = 0
            while i < len(all_lines):
                capacity = max(0, int((y - 75) // 21) + 1)
                remaining = len(all_lines) - i
                if capacity < 2 and remaining >= 2:
                    new_page()
                    c.setFont('STSong-Light', 9)
                    c.drawString(x, y, item['id'] + ' / ' + row['field'] + ' (续)')
                    y -= 18
                    continue
                if capacity == 0:
                    new_page()
                    continue
                amount = min(remaining, capacity)
                if remaining > amount and remaining - amount == 1 and amount >= 2:
                    amount -= 1
                for line in all_lines[i:i + amount]:
                    px = x
                    for font, segment in font_runs(line):
                        c.setFont(font, FONT_SIZE)
                        c.drawString(px, y, segment)
                        px += pdfmetrics.stringWidth(segment, font, FONT_SIZE)
                    drawn += 1
                    y -= 21
                i += amount
                if i < len(all_lines):
                    new_page()
                    c.setFont('STSong-Light', 9)
                    c.drawString(x, y, item['id'] + ' / ' + row['field'] + ' (续)')
                    y -= 18
            y -= 15
    c.save()
    return pages, drawn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--annotations', type=Path, required=True)
    ap.add_argument('--out-dir', type=Path, required=True)
    ap.add_argument('--widths', default='208,300,460')
    args = ap.parse_args()
    items = json.loads(args.annotations.read_text(encoding='utf-8'))
    if not isinstance(items, list) or not all(isinstance(x, dict) and isinstance(x.get('id'), str) for x in items):
        ap.error('Need an annotations.json array with string IDs')
    widths = [int(t.strip()) for t in args.widths.split(',')]
    if not widths or any(not 80 <= w <= 480 for w in widths):
        ap.error('Column widths must be between 80 and 480 PDF points')
    out = args.out_dir.resolve()
    if out.exists() and any(out.iterdir()):
        ap.error('Output directory must be empty to preserve earlier evidence')
    out.mkdir(parents=True, exist_ok=True)
    pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
    font = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
    if not font.is_file():
        ap.error('DejaVuSans.ttf missing; no guessed font fallback')
    pdfmetrics.registerFont(TTFont('DejaVuSans-G', str(font)))
    reports = []
    for column in widths:
        rows = analyse(items, column)
        violations = [{'id': r['id'], 'field': r['field'], 'issue': v}
                      for r in rows for v in r['violations']]
        content_losses = [r['id'] + ':' + r['field'] for r in rows if not r['exact_character_content_preserved']]
        pages, drawn = draw_pdf(out / f'G-annotations-{column}pt.pdf', items, rows, column)
        reports.append({'column_width_pt': column, 'fields_tested': len(rows),
                        'text_lines': drawn, 'pages': pages,
                        'violations': violations, 'content_losses': content_losses})
    final = {'source': str(args.annotations.resolve()), 'annotation_count': len(items),
             'tested_ids': [x['id'] for x in items], 'fields': list(FIELDS),
             'results': reports, 'historical_pdf_modified': False,
             'scope': 'Layout/text checks, not complete content or visual audit'}
    (out / 'G-corpus-report.json').write_text(json.dumps(final, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(final, ensure_ascii=False, indent=2))
    if any(r['violations'] or r['content_losses'] for r in reports):
        raise SystemExit(1)

if __name__ == '__main__':
    main()
