"""G: check a live annotation file against a historical five-field snapshot.

python books/le-bon-1895/tools/g_full30_fidelity.py \\
    --source books/le-bon-1895/02-annotations/annotations.json \\
    --baseline books/le-bon-1895/05-audit/G-FULL30-FINGERPRINTS.json

Read only. A mismatch means the source changed or data was corrupted; update
the snapshot only after an explicit content review.
"""
import argparse
import json
from pathlib import Path

FIELDS = ('title', 'translation_zh', 'critical_annotation',
          'conditions_and_alternative', 'verdict')


def hash_fields(row):
    text = chr(31).join(row[k] for k in FIELDS)
    raw = text.encode('utf-16-le')
    digest = 0x811c9dc5
    for i in range(0, len(raw), 2):
        unit = raw[i] | (raw[i + 1] << 8)
        digest = ((digest ^ unit) * 16777619) & 0xffffffff
    return '%08x' % digest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', required=True, type=Path)
    ap.add_argument('--baseline', required=True, type=Path)
    args = ap.parse_args()
    rows = json.loads(args.source.read_text(encoding='utf-8'))
    baseline = json.loads(args.baseline.read_text(encoding='utf-8'))
    if len(rows) != 30 or len(baseline['rows']) != 30:
        raise SystemExit('Expected 30 claims in source and snapshot')
    if tuple(baseline['fields']) != FIELDS:
        raise SystemExit('Unexpected snapshot field definition')
    for row, recorded in zip(rows, baseline['rows']):
        if row['id'] != recorded['id'] or hash_fields(row) != recorded['fnv1a32_utf16_fields']:
            raise SystemExit('Content or order mismatch: ' + row['id'])
    print('PASS: 30 claims / 150 fields match snapshot fingerprints')


if __name__ == '__main__':
    main()
