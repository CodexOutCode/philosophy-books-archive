#!/usr/bin/env python3
"""Offline structural/evidence-tier check; not a philosophical or facsimile audit."""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1] / '01-sources' / 'variant-register.json'


def validate(data):
    errors = []
    if data.get('schema_version') != '0.2':
        errors.append('unsupported schema_version')
    if data.get('original_facsimiles_inspected') is not False:
        errors.append('global facsimile status must remain false unless individually verified')
    records = data.get('records')
    if not isinstance(records, list) or not records:
        return ['records must be a nonempty list']
    ids = set()
    for i, item in enumerate(records, 1):
        code = item.get('id')
        if not isinstance(code, str) or not code.startswith('V-'):
            errors.append(f'record {i}: invalid ID')
        elif code in ids:
            errors.append(f'duplicate ID: {code}')
        ids.add(code)
        for k in ('location', 'line_1785', 'line_1786', 'reading_1785', 'reading_1786', 'impact', 'priority'):
            if not isinstance(item.get(k), str) or not item[k].strip():
                errors.append(f'{code}: missing {k}')
        v = item.get('verification', {})
        if v.get('digital_transcription') != 'checked':
            errors.append(f'{code}: digital transcription status not verified')
        if v.get('original_facsimile') != 'not_checked':
            errors.append(f'{code}: facsimile state requires human audit before status upgrade')
        if v.get('independent_editor') != 'not_checked':
            errors.append(f'{code}: independent review state requires human audit')
    sources = data.get('sources', {})
    for key in ('ORR_1785', 'ORR_1786', 'ORR_1903', 'ORR_DIFF', 'ORR_NOTES'):
        url = sources.get(key, '')
        if not isinstance(url, str) or urlsplit(url).scheme != 'https':
            errors.append(f'invalid source URL: {key}')
    if 'V-003' not in ids or 'V-004' not in ids or 'V-008' not in ids:
        errors.append('missing critical variants')
    return errors


if __name__ == '__main__':
    try:
        data = json.loads(PATH.read_text(encoding='utf-8'))
        findings = validate(data)
    except (ValueError, OSError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(2)
    if findings:
        for issue in findings:
            print('FAIL:', issue, file=sys.stderr)
        sys.exit(1)
    print(f'PASS: {len(data["records"])} structurally valid variant records; facsimile/independent review remains pending')
