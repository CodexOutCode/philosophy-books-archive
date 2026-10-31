#!/usr/bin/env python3
"""Offline evidence-state validation only. Never invokes GitHub Actions/CI or downloads sources.

Original-print authenticity is established separately by direct manual page inspection.
This checker only prevents unsupported evidence upgrades and data drift.
"""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1] / "01-sources" / "variant-register.json"
SINGLE_SECTION_PDF = "https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf"

# Individually viewed 1786 SECOND EDITION pages, NOT 1785 first-edition images.
# Includes four new print-page checks made on 2026-10-31.
EXPECTED_1786_PRINT_PAGES = {
    "V-001": 2,
    "V-002": 11,
    "V-003": 13,
    "V-004": 14,
    "V-005": 17,
    "V-006": 7,
    "V-007": 6,
    "V-009": 15,
}


def validate(data):
    errors = []
    if data.get("schema_version") != "0.4":
        errors.append("unsupported schema_version (expect 0.4)")
    if data.get("two_edition_facsimile_collation_completed") is not False:
        errors.append("bilateral facsimile collation may not be declared complete")
    if data.get("facsimile_1785_inspected") is not False:
        errors.append("1785 original images have not been verified in this scope")

    records = data.get("records")
    if not isinstance(records, list) or not records:
        return ["records must be a nonempty list"]

    ids = set()
    confirmed = set()
    for i, item in enumerate(records, 1):
        code = item.get("id")
        if not isinstance(code, str) or not code.startswith("V-"):
            errors.append(f"record {i}: invalid ID")
            continue
        if code in ids:
            errors.append(f"duplicate ID: {code}")
        ids.add(code)
        for key in ("location", "line_1785", "line_1786", "reading_1785", "reading_1786", "impact", "priority"):
            if not isinstance(item.get(key), str) or not item[key].strip():
                errors.append(f"{code}: missing {key}")

        v = item.get("verification", {})
        if v.get("digital_transcription") != "checked":
            errors.append(f"{code}: digital transcription status not checked")
        if v.get("facsimile_1785") != "not_checked":
            errors.append(f"{code}: 1785 image status upgraded without original image check")
        if v.get("independent_editor") != "not_checked":
            errors.append(f"{code}: independent reviewer status upgraded without separate audit")

        side = v.get("facsimile_1786")
        if side == "checked":
            confirmed.add(code)
            ev = item.get("facsimile_1786_evidence", {})
            expected_page = EXPECTED_1786_PRINT_PAGES.get(code)
            if expected_page is None:
                errors.append(f"{code}: unapproved 1786 facsimile status")
            if ev.get("url") != SINGLE_SECTION_PDF:
                errors.append(f"{code}: exact original-edition PDF missing")
            if expected_page is not None and (
                ev.get("pdf_page_index") != expected_page or ev.get("printed_page") != expected_page
            ):
                errors.append(f"{code}: incorrect verified print/page index; expected {expected_page}")
            if not ev.get("confirmed_short_reading") or not ev.get("date_checked"):
                errors.append(f"{code}: incomplete page-level evidence record")
            if not ev.get("scope") or "1786" not in ev["scope"]:
                errors.append(f"{code}: single-edition evidence boundary missing")
        elif side != "not_checked":
            errors.append(f"{code}: invalid 1786 image status")

    if confirmed != set(EXPECTED_1786_PRINT_PAGES):
        errors.append("actual 1786 verified records differ from the eight individually inspected page images")
    if len(records) != 9 or ids != {f"V-{n:03d}" for n in range(1, 10)}:
        errors.append("expected nine unique V-001 through V-009 research records")

    sources = data.get("sources", {})
    for key in ("ORR_1785", "ORR_1786", "ORR_1903", "ORR_DIFF", "ORR_NOTES"):
        url = sources.get(key, "")
        if not isinstance(url, str) or urlsplit(url).scheme != "https":
            errors.append(f"invalid source URL: {key}")
    if sources.get("PADERBORN_1786_SECTION1_PDF") != SINGLE_SECTION_PDF:
        errors.append("section PDF source missing")
    return errors


if __name__ == "__main__":
    try:
        data = json.loads(PATH.read_text(encoding="utf-8"))
        findings = validate(data)
    except (ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(2)

    if findings:
        for issue in findings:
            print("FAIL:", issue, file=sys.stderr)
        sys.exit(1)
    print(
        "PASS: 9 variant records; 1786 original print images verified for V-001/002/003/004/005/006/007/009 "
        "(8/9); V-008 and all 1785, bilateral, independent checks pending."
    )
