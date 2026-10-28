#!/usr/bin/env python3
"""Offline schema/evidence-state checks; no claim to verify Kant text or facsimile content."""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1] / '01-sources' / 'variant-register.json'
SINGLE_SECTION_PDF = 'https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf'


def validate(data):
    errors = []
    if data.get('schema_version') != '0.3':
        errors.append('unsupported schema_version')
    if data.get('two_edition_facsimile_collation_completed') is not False:
        errors.append('bilateral facsimile collation may not be declared complete without independent audit')
    if data.get('facsimile_1785_inspected') is not False:
        errors.append('1785 original images have not been verified in this scope')
    records = data.get('records')
    if not isinstance(records, list) or not records:
        return ['records must be a nonempty list']
    ids = set()
    confirmed = set()
    for i, item in enumerate(records, 1):
        code = item.get('id')
        if not isinstance(code, str) or not code.startswith('V-'):
            errors.append(f'record {i}: invalid ID')
        elif code in ids:
            errors.append(f'duplicate ID: {code}')
        ids.add(code)
        for key in ('location', 'line_1785', 'line_1786', 'reading_1785', 'reading_1786', 'impact', 'priority'):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f'{code}: missing {key}')
        v = item.get('verification', {})
        if v.get('digital_transcription') != 'checked':
            errors.append(f'{code}: digital transcription status not checked')
        if v.get('facsimile_1785') != 'not_checked':
            errors.append(f'{code}: 1785 image status upgraded without independent evidence')
        if v.get('independent_editor') != 'not_checked':
            errors.append(f'{code}: independent review requires separate audit')
        side = v.get('facsimile_1786')
        if side == 'checked':
            confirmed.add(code)
            ev = item.get('facsimile_1786_evidence', {})
            if code not in ('V-003', 'V-004', 'V-005', 'V-009'):
                errors.append(f'{code}: unexpected 1786 image verification')
            if ev.get('url') != SINGLE_SECTION_PDF:
                errors.append(f'{code}: exact source PDF not registered')
            if ev.get('pdf_page_index') != ev.get('printed_page') or ev.get('printed_page') not in (13, 14, 15, 17):
                errors.append(f'{code}: unverified page index or printed page')
            if not ev.get('confirmed_short_reading') or not ev.get('date_checked'):
                errors.append(f'{code}: incomplete image audit evidence')
        elif side != 'not_checked':
            errors.append(f'{code}: invalid 1786 image status')
    if confirmed != {'V-003', 'V-004', 'V-005', 'V-009'}:
        errors.append('the four visually checked 1786 records are not synchronized')
    sources = data.get('sources', {})
    for key in ('ORR_1785', 'ORR_1786', 'ORR_1903', 'ORR_DIFF', 'ORR_NOTES'):
        url = sources.get(key, '')
        if not isinstance(url, str) or urlsplit(url).scheme != 'https':
            errors.append(f'invalid source URL: {key}')
    if sources.get('PADERBORN_1786_SECTION1_PDF') != SINGLE_SECTION_PDF:
        errors.append('section PDF source missing')
    if 'V-008' not in ids:
        errors.append('missing critical later variant V-008')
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
    print(f'PASS: {len(data["records"])} records; 1786 pages 13/14/15/17 checked, 1785/bilateral/independent review pending')
