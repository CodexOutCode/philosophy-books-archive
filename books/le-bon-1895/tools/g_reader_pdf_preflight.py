"""Pre-publication PDF lint for the separate G full-reader candidate.

Checks visible PDF text for forbidden CJK start/end punctuation, page bounds,
replacement glyphs, missing claim labels, and embedding of fonts actually used.
This is only a technical gate; it cannot certify source accuracy or typography.
Requires PyMuPDF, runs locally, never touches GitHub CI.

python tools/g_reader_pdf_preflight.py /tmp/new-reader.pdf --expected-claims 30
"""
import argparse
import json
import re
import sys
from pathlib import Path

CANNOT_START = set('，。！？；：、）》」』】〉”’％%…')
CANNOT_END = set('（《「『【〈“‘')


def inspect_pdf(path, expected_claims=0):
    import fitz
    report = {'file': str(path), 'pages': 0, 'line_start_violations': [],
              'line_end_violations': [], 'text_off_page': [],
              'replacement_glyph_count': 0, 'unembedded_used_fonts': [],
              'found_claim_ids': [], 'missing_claim_ids': [],
              'scope': 'PDF-geometry, font and line punctuation; no semantic source audit'}
    with fitz.open(path) as doc:
        report['pages'] = len(doc)
        used = set()
        embedded = {}
        found = set()
        for pi, page in enumerate(doc):
            for font_entry in page.get_fonts(full=True):
                xref = font_entry[0]
                resource_name = font_entry[3]
                short_name = resource_name.split('+', 1)[-1]
                byte_count = len(doc.extract_font(xref)[3])
                embedded.setdefault(short_name, []).append(byte_count)
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines', []):
                    spans = line.get('spans', [])
                    text = ''.join(span.get('text', '') for span in spans)
                    if not text.strip():
                        continue
                    text = text.strip()
                    for m in re.finditer(r'LB-\d{2}', text):
                        if text.startswith(m.group()):
                            found.add(m.group())
                    if text[0] in CANNOT_START:
                        report['line_start_violations'].append({'page': pi+1, 'prefix': text[:30]})
                    if text[-1] in CANNOT_END:
                        report['line_end_violations'].append({'page': pi+1, 'suffix': text[-30:]})
                    for span in spans:
                        used.add(span['font'].split('+', 1)[-1])
                        report['replacement_glyph_count'] += span.get('text', '').count('\ufffd')
                        x0, y0, x1, y1 = span['bbox']
                        if x0 < -0.5 or y0 < -0.5 or x1 > page.rect.width+0.5 or y1 > page.rect.height+0.5:
                            report['text_off_page'].append({'page': pi+1, 'text': span.get('text','')[:25]})
        for name in sorted(used):
            matching = [counts for resource, counts in embedded.items()
                        if name == resource or resource.endswith(name) or name.endswith(resource)]
            if not matching or any(v <= 0 for values in matching for v in values):
                report['unembedded_used_fonts'].append(name)
        report['found_claim_ids'] = sorted(found)
        if expected_claims:
            report['missing_claim_ids'] = [
                'LB-%02d' % i for i in range(1, expected_claims+1)
                if 'LB-%02d' % i not in found]
    failure_keys = ('line_start_violations', 'line_end_violations',
                    'text_off_page', 'unembedded_used_fonts', 'missing_claim_ids')
    report['status'] = 'FAIL' if (any(report[k] for k in failure_keys)
                                  or report['replacement_glyph_count']) else 'PASS'
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--expected-claims', type=int, default=30)
    parser.add_argument('--report', type=Path, help='New JSON path, must not exist')
    args = parser.parse_args()
    if args.expected_claims < 0:
        parser.error('--expected-claims must be nonnegative')
    result = inspect_pdf(args.pdf, args.expected_claims)
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.report:
        with args.report.open('x', encoding='utf-8') as handle:
            handle.write(serialized)
    print(serialized)
    if result['status'] != 'PASS':
        sys.exit(1)

if __name__ == '__main__':
    main()
