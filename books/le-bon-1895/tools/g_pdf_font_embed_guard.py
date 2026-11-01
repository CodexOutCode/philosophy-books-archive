"""Independent G/T02 PDF font embedding and visual-text bounds preflight.

Requires PyMuPDF; optional pdffonts for human inspection. Does not write PDFs.
Usage: python tools/g_pdf_font_embed_guard.py /path/to/G-annotations-208pt.pdf [...]
"""
import argparse
import json
from pathlib import Path

def inspect(path):
    import fitz
    doc = fitz.open(path)
    used_fonts = set()
    font_refs = {}
    out_of_bounds = []
    replacement_characters = 0
    for page_index, page in enumerate(doc):
        for ref in page.get_fonts(full=True):
            xref, _, _, basefont = ref[:4]
            cleaned = basefont.split('+', 1)[-1]
            font_refs.setdefault(cleaned, set()).add(xref)
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line.get('spans', []):
                    if not span['text'].strip():
                        continue
                    used_fonts.add(span['font'])
                    replacement_characters += span['text'].count('\ufffd')
                    x0, y0, x1, y1 = span['bbox']
                    if x0 < -0.5 or y0 < -0.5 or x1 > page.rect.width + 0.5 or y1 > page.rect.height + 0.5:
                        out_of_bounds.append({'page': page_index + 1, 'font': span['font']})
    unembedded = []
    resources = {}
    for name in sorted(used_fonts):
        refs = font_refs.get(name, set())
        sizes = [len(doc.extract_font(xref)[3]) for xref in refs]
        resources[name] = {'resources': len(refs), 'embedded_bytes': sizes}
        if not refs or not sizes or any(size <= 0 for size in sizes):
            unembedded.append(name)
    result = {'file': str(path), 'pages': len(doc), 'used_font_resources': resources,
              'unembedded_used_fonts': unembedded, 'replacement_characters': replacement_characters,
              'out_of_page_text_spans': out_of_bounds,
              'status': 'PASS' if not (unembedded or replacement_characters or out_of_bounds) else 'FAIL'}
    doc.close()
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdfs', nargs='+', type=Path)
    args = parser.parse_args()
    failed = False
    for p in args.pdfs:
        result = inspect(p)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        failed |= result['status'] != 'PASS'
    if failed:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
