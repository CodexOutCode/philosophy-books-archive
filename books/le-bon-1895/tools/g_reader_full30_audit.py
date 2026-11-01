"""G/T02: independent audit of the actual full 30-card PDF.

Manual invocation:
  python tools/g_reader_full30_audit.py --annotations 02-annotations/annotations.json \
      --pdf /tmp/lebon-full30-reader-new.pdf --report /tmp/lebon-full30-audit.json

Requires PyMuPDF. A report path must NOT exist. No CI, no old PDF writes.
Checks font resources, geometry, CJK punctuation and all field text,
but does not replace an independent academic/publication visual audit.
"""
import argparse
import hashlib
import json
from pathlib import Path
from g_reader_pdf_preflight import inspect_pdf

FIELDS = ('title', 'quote_fr', 'translation_zh', 'argument_reconstruction',
          'critical_annotation', 'conditions_and_alternative', 'verdict',
          'confidence', 'empirical_scope', 'revision_trigger')


def audit(pdf, annotations):
    import fitz
    cards = json.loads(annotations.read_text(encoding='utf-8'))
    if not isinstance(cards, list) or len(cards) != 30:
        raise ValueError('Full30 audit requires 30 annotation objects')
    if [c.get('id') for c in cards] != ['LB-%02d' % i for i in range(1, 31)]:
        raise ValueError('Claim IDs or order differ from LB-01..LB-30')
    mismatches, missing_anchors = [], []
    with fitz.open(pdf) as doc:
        pages = len(doc)
        for i, card in enumerate(cards):
            if i + 1 >= pages:
                mismatches.append((card['id'], 'page-missing'))
                continue
            page_text = ''.join(doc[i + 1].get_text().split())
            if card['id'] not in page_text:
                mismatches.append((card['id'], 'id'))
            for field in FIELDS:
                value = card.get(field)
                if not isinstance(value, str) or not value.strip():
                    mismatches.append((card['id'], field + ':empty-source'))
                elif ''.join(value.split()) not in page_text:
                    mismatches.append((card['id'], field))
            for anchor in card['anchors']:
                if anchor not in page_text:
                    missing_anchors.append((card['id'], anchor))
        links = sum(len(p.get_links()) for p in doc)
    preflight = inspect_pdf(pdf, expected_claims=30)
    result = {
        'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
        'source_annotation_count': 30,
        'source_text_fields_expected': len(cards) * len(FIELDS),
        'recovered_text_fields': len(cards) * len(FIELDS) -
                                 len([v for v in mismatches if v[1] in FIELDS]),
        'anchors_expected': sum(len(c['anchors']) for c in cards),
        'anchors_recovered': sum(len(c['anchors']) for c in cards) - len(missing_anchors),
        'pdf_pages': pages,
        'external_links': links,
        'text_mismatches': mismatches,
        'missing_anchors': missing_anchors,
        'pdf_preflight_status': preflight['status'],
        'pdf_preflight': preflight,
        'status': 'PASS' if not (mismatches or missing_anchors) and pages == 32
                  and links == 11 and preflight['status'] == 'PASS' else 'FAIL',
        'scope': 'Full30 original-source text / PDF structural regression only, not publication-quality certification',
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--annotations', type=Path, required=True)
    parser.add_argument('--pdf', type=Path, required=True)
    parser.add_argument('--report', type=Path, help='Write a NEW JSON report; no overwrite')
    args = parser.parse_args()
    result = audit(args.pdf, args.annotations)
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.report:
        with args.report.open('x', encoding='utf-8') as stream:
            stream.write(serialized)
    print(serialized)
    if result['status'] != 'PASS':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
