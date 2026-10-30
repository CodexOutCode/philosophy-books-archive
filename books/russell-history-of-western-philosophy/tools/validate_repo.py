#!/usr/bin/env python3
"""Read-only repository structure and evidence-control checks; standard library only.

Does not evaluate whether philosophical arguments are true, and never edits audits.
"""
from __future__ import annotations
import json
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
VALID_CASE_STATUSES = {"planned", "in-progress", "blocked", "review", "merged"}
VALID_WITNESS_STATES = {"bibliographic_only", "physical_pages_checked", "collated"}
MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
BANNED_SUFFIX = {".pdf", ".epub", ".mobi", ".djvu", ".azw", ".azw3", ".cbz"}
REQUIRED = [
    "README.md", "BOOTSTRAP.md", "AGENTS.md", "00-control/CHARTER.md",
    "00-control/FLOW.md", "00-control/TODO.md", "00-control/ACCEPTANCE.md",
    "00-control/HANDOFF.md", "01-sources/EDITION-POLICY.md",
    "01-sources/source_cards.json", "01-sources/versions.json",
    "02-annotations/pilot_cases.json", "03-comparisons/METHOD.md",
    "04-visuals/GENERATED-ARTIFACTS.json",
    "03-comparisons/critical-appreciation/APPRAISAL-RUBRIC.md", "05-audit/PR-SAFETY.md",
]


def read_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def normalize_markdown_target(source: Path, target: str) -> Path | None:
    t = target.strip().split(" ", 1)[0].strip("<>\"'").split("#", 1)[0].split("?", 1)[0]
    if not t or t.startswith(("http:", "https:", "mailto:", "tel:", "data:", "#")):
        return None
    return (source.parent / unquote(t)).resolve()


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"Missing required file: {name}")
    if errors:
        return errors
    cards = read_json(root / "01-sources/source_cards.json")["cards"]
    ids = [a.get("id") for a in cards]
    if len(ids) != len(set(ids)) or any(not x for x in ids):
        errors.append("Source cards: missing or duplicate IDs")
    source_ids = set(ids)
    versions = read_json(root / "01-sources/versions.json")["records"]
    witness_ids = {x.get("id") for x in versions}
    if len(witness_ids) != len(versions):
        errors.append("Duplicate witness IDs")
    for v in versions:
        if v.get("status") not in VALID_WITNESS_STATES:
            errors.append(f"Unknown witness state: {v.get('id')}")
        if not set(v.get("source_ids", [])).issubset(source_ids):
            errors.append(f"Missing source card in witness {v.get('id')}")
        if v.get("status") == "bibliographic_only" and v.get("textual_variant_verified"):
            errors.append(f"Bibliographic record falsely verifies text variants: {v.get('id')}")
    cases = read_json(root / "02-annotations/pilot_cases.json")["cases"]
    case_ids = [c.get("id") for c in cases]
    if len(case_ids) != len(set(case_ids)):
        errors.append("Duplicate case IDs")
    for case in cases:
        name = case.get("id")
        if case.get("status") not in VALID_CASE_STATUSES:
            errors.append(f"Invalid case status: {name}")
        if case.get("russell_witness_id") not in witness_ids:
            errors.append(f"Unknown Russell witness in: {name}")
        if not set(case.get("source_ids", [])).issubset(source_ids):
            errors.append(f"Unknown source ID in: {name}")
        if case.get("status") in {"review", "merged"}:
            if not case.get("russell_locator") or not case.get("primary_text_locator"):
                errors.append(f"Unanchored reviewed or merged case: {name}")
        for claim in case.get("verified_claims", []):
            if not all(claim.get(k) for k in ("russell_locator", "evidence_source_id", "judgment", "review_note")):
                errors.append(f"Unverifiable claim in: {name}")
            if claim.get("evidence_source_id") not in source_ids:
                errors.append(f"Unknown evidence source for claim in: {name}")
    dossier_path = root / "02-annotations/R01-method-claims.json"
    if dossier_path.is_file():
        dossier = read_json(dossier_path)
        claim_ids = [x.get("id") for x in dossier.get("claims", [])]
        if not claim_ids or len(claim_ids) != len(set(claim_ids)):
            errors.append("R01 claims missing or duplicate IDs")
        for claim in dossier.get("claims", []):
            if claim.get("status") not in {"provisional", "verified", "blocked"}:
                errors.append(f"R01 claim invalid status: {claim.get('id')}")
            if not set(claim.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R01 claim unknown sources: {claim.get('id')}")
            for field in ("locator", "summary_zh", "strongest_reading", "critical_question", "positive_appraisal", "revision_trigger"):
                if not claim.get(field):
                    errors.append(f"R01 claim missing {field}: {claim.get('id')}")
            if claim.get("status") == "verified":
                errors.append(f"R01 verified claim requires independent print-witness audit: {claim.get('id')}")
    r02_path = root / "02-annotations/R02-plato-claims.json"
    if r02_path.is_file():
        r02 = read_json(r02_path)
        r02_claims = r02.get("claims", [])
        claim_ids = [x.get("id") for x in r02_claims]
        if not claim_ids or len(claim_ids) != len(set(claim_ids)):
            errors.append("R02 claims missing or duplicate IDs")
        for claim in r02_claims:
            claim_id = claim.get("id")
            if not claim_id or not claim_id.startswith("R02-C"):
                errors.append(f"R02 invalid claim identifier: {claim_id}")
            if claim.get("status") not in {"provisional", "blocked", "verified"}:
                errors.append(f"R02 claim invalid status: {claim_id}")
            if claim.get("status") == "verified":
                errors.append(f"R02 verified claim requires independent print/primary-text audit: {claim_id}")
            if not set(claim.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R02 claim unknown sources: {claim_id}")
            for field in ("russell_locator", "primary_text_locator", "speaker",
                          "russell_summary", "primary_findings", "strongest_reading",
                          "logical_pressure", "historical_pressure", "positive_appraisal",
                          "revision_trigger"):
                if not claim.get(field):
                    errors.append(f"R02 claim missing {field}: {claim_id}")
    r03_path = root / "02-annotations/R03-kant-claims.json"
    if r03_path.is_file():
        r03 = read_json(r03_path)
        r03_claims = r03.get("claims", [])
        claim_ids = [x.get("id") for x in r03_claims]
        if not claim_ids or len(claim_ids) != len(set(claim_ids)):
            errors.append("R03 claims missing or duplicate IDs")
        for claim in r03_claims:
            claim_id = claim.get("id")
            if not claim_id or not re.fullmatch(r"R03-C[0-9]{2}", claim_id):
                errors.append(f"R03 invalid claim identifier: {claim_id}")
            if claim.get("status") not in {"provisional", "blocked", "verified"}:
                errors.append(f"R03 invalid claim status: {claim_id}")
            if claim.get("status") == "verified":
                errors.append(f"R03 independent A/B/AA and print-witness review required: {claim_id}")
            if not set(claim.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R03 claim unknown sources: {claim_id}")
            if "S24" not in claim.get("source_ids", []):
                errors.append(f"R03 claim lacks Russell reading witness S24: {claim_id}")
            for field in ("focus", "russell_locator", "primary_text_locator", "primary_work",
                          "citation_system", "russell_summary", "primary_findings",
                          "strongest_reading", "logical_pressure", "historical_pressure",
                          "positive_appraisal", "revision_trigger"):
                if not claim.get(field):
                    errors.append(f"R03 claim missing {field}: {claim_id}")
            expected = {"KrV":"AB", "Groundwork":"AA", "Perpetual_Peace":"AA", "Critique_Practical_Reason":"AA", "multiple_Kant_works":"AB_and_AA"}
            if expected.get(claim.get("primary_work")) != claim.get("citation_system"):
                errors.append(f"R03 work and reference system mismatch: {claim_id}")
            if claim.get("primary_work") == "Groundwork" and re.search(r"\b(?:A|B)[0-9]{1,4}\b", claim.get("primary_text_locator", "")):
                errors.append(f"R03 Groundwork improperly uses Critique A/B location: {claim_id}")
    r03_ledger_path = root / "05-audit/R03-ASSERTION-LEDGER.json"
    if r03_path.is_file() and r03_ledger_path.is_file():
        ledger = read_json(r03_ledger_path)
        entries = ledger.get("items", [])
        ledger_ids = [item.get("claim_id") for item in entries]
        if set(ledger_ids) != set(claim_ids) or len(ledger_ids) != len(set(ledger_ids)):
            errors.append("R03 evidence ledger must map 1:1 to claims")
        for item in entries:
            claim_id = item.get("claim_id", "<missing>")
            if item.get("witness_source_id") != "S24" or item.get("conclusion_state") != "provisional":
                errors.append(f"R03 ledger witness/status mismatch: {claim_id}")
            for name in ("russell_original_first_print_checked", "kant_original_facsimile_collated", "independent_content_review"):
                if item.get(name) is not False:
                    errors.append(f"R03 ledger unverified promotion: {claim_id} {name}")
            pages = item.get("reformatted_pdf_visual_page_indices")
            if not isinstance(pages, list) or len(pages) != len(set(pages)) or any(not isinstance(x, int) or x < 0 for x in pages):
                errors.append(f"R03 ledger invalid PDF visual page indices: {claim_id}")
            if item.get("reformatted_russell_text_read") is not True:
                errors.append(f"R03 ledger unsupported Russell read flag: {claim_id}")
    elif r03_path.is_file():
        errors.append("R03 missing evidence ledger")
    # R04: only textual research draft. Neither source transcriptions nor this script are peer review.
    r04_path = root / "02-annotations/R04-nietzsche-claims.json"
    r04_ledger_path = root / "05-audit/R04-ASSERTION-LEDGER.json"
    if r04_path.is_file():
        r04 = read_json(r04_path)
        entries = r04.get("claims", [])
        r04_ids = [item.get("id") for item in entries]
        if not entries or len(r04_ids) != len(set(r04_ids)):
            errors.append("R04 claims missing or duplicate IDs")
        for item in entries:
            item_id = item.get("id")
            if not isinstance(item_id, str) or not re.fullmatch(r"R04-C[0-9]{2}", item_id):
                errors.append(f"R04 invalid claim id: {item_id}")
            if item.get("status") != "provisional" or item.get("independent_review") is not False:
                errors.append(f"R04 claim requires independent audit before promotion: {item_id}")
            if "S42" not in item.get("source_ids", []):
                errors.append(f"R04 claim missing Russell textual witness S42: {item_id}")
            if not set(item.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R04 unknown source ID: {item_id}")
            for field in ("focus", "russell_locator", "primary_text_locator",
                          "russell_summary", "strongest_reading", "logical_pressure",
                          "positive_appraisal", "revision_trigger"):
                if not item.get(field):
                    errors.append(f"R04 claim missing {field}: {item_id}")
        if not r04_ledger_path.is_file():
            errors.append("R04 missing evidence ledger")
        else:
            ledger = read_json(r04_ledger_path)
            ledger_items = ledger.get("items", [])
            ledger_ids = [item.get("id") for item in ledger_items]
            if set(ledger_ids) != set(r04_ids) or len(ledger_ids) != len(set(ledger_ids)):
                errors.append("R04 evidence ledger must map 1:1 to claims")
            for field in ("russell_first_print_checked", "nietzsche_first_print_checked",
                          "nachlass_fragments_verified", "independent_review"):
                if ledger.get(field) is not False:
                    errors.append(f"R04 ledger unsupported promotion: {field}")
            for item in ledger_items:
                item_id = item.get("id")
                if item.get("status") != "provisional" or item.get("independent_review") is not False or item.get("original_print_collated") is not False:
                    errors.append(f"R04 ledger unsupported claim promotion: {item_id}")
                if not set(item.get("source_ids", [])).issubset(source_ids):
                    errors.append(f"R04 ledger unknown source ID: {item_id}")

    # R05-A limited historical logic dossier: require complete, source-backed, unreviewed research records.
    r05_path = root / "02-annotations/R05-logic-claims.json"
    r05_ledger_path = root / "05-audit/R05-ASSERTION-LEDGER.json"
    if r05_path.is_file():
        r05_data = read_json(r05_path)
        items = r05_data.get("claims", [])
        ids05 = [item.get("id") for item in items]
        if not items or len(ids05) != len(set(ids05)):
            errors.append("R05 claims missing or duplicate IDs")
        for item in items:
            item_id = item.get("id")
            if not isinstance(item_id, str) or not re.fullmatch(r"R05-C[0-9]{2}", item_id):
                errors.append(f"R05 invalid claim id: {item_id}")
            if item.get("status") != "provisional" or item.get("independent_review") is not False:
                errors.append(f"R05 claim requires independent audit before promotion: {item_id}")
            if "S49" not in item.get("source_ids", []):
                errors.append(f"R05 claim missing Russell chapter witness S49: {item_id}")
            if not set(item.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R05 unknown source ID: {item_id}")
            for field in ("focus", "russell_locator", "primary_text_locator",
                          "russell_summary", "strongest_reading", "logical_pressure",
                          "positive_appraisal", "revision_trigger"):
                if not item.get(field):
                    errors.append(f"R05 claim missing {field}: {item_id}")
        if not r05_ledger_path.is_file():
            errors.append("R05 missing evidence ledger")
        else:
            ledger = read_json(r05_ledger_path)
            log_items = ledger.get("items", [])
            log_ids = [item.get("id") for item in log_items]
            if set(ids05) != set(log_ids) or len(log_ids) != len(set(log_ids)):
                errors.append("R05 evidence ledger must map 1:1 to claims")
            for field in ("russell_first_print_checked", "primary_original_facsimile_collated", "independent_review"):
                if ledger.get(field) is not False:
                    errors.append(f"R05 ledger unsupported promotion: {field}")
            for item in log_items:
                item_id = item.get("id")
                if item.get("status") != "provisional" or item.get("independent_review") is not False or item.get("original_print_collated") is not False:
                    errors.append(f"R05 ledger unsupported claim promotion: {item_id}")
                if not set(item.get("source_ids", [])).issubset(source_ids):
                    errors.append(f"R05 ledger unknown source ID: {item_id}")

    # R05-B: Aristotle subset is not the whole history of logic and has no independent audit.
    r05b_path = root / "02-annotations/R05-aristotle-claims.json"
    r05b_audit = root / "05-audit/R05B-ASSERTION-LEDGER.json"
    if r05b_path.is_file():
        r05b = read_json(r05b_path)
        rows = r05b.get("claims", [])
        keys = [x.get("id") for x in rows]
        if not rows or len(keys) != len(set(keys)):
            errors.append("R05B claims missing or duplicate IDs")
        for item in rows:
            key = item.get("id")
            if not isinstance(key, str) or not re.fullmatch(r"R05B-C[0-9]{2}", key):
                errors.append(f"R05B invalid id: {key}")
            if item.get("status") != "provisional" or item.get("independent_review") is not False:
                errors.append(f"R05B unreviewed promotion: {key}")
            if not {"S58", "S59"}.intersection(item.get("source_ids", [])):
                errors.append(f"R05B missing Russell witness: {key}")
            if not set(item.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R05B unknown source ID: {key}")
            for name in ("focus", "russell_locator", "primary_text_locator",
                         "russell_summary", "strongest_reading", "logical_pressure",
                         "positive_appraisal", "revision_trigger"):
                if not item.get(name):
                    errors.append(f"R05B missing {name}: {key}")
        if not r05b_audit.is_file():
            errors.append("R05B missing audit ledger")
        else:
            audit = read_json(r05b_audit)
            audit_rows = audit.get("items", [])
            audit_ids = [x.get("id") for x in audit_rows]
            if set(audit_ids) != set(keys) or len(audit_ids) != len(set(audit_ids)):
                errors.append("R05B ledger must map 1:1 to claims")
            for flag in ("russell_first_print_checked", "aristotle_original_greek_collated", "independent_review"):
                if audit.get(flag) is not False:
                    errors.append(f"R05B unsupported audit flag: {flag}")
            for item in audit_rows:
                if item.get("status") != "provisional" or item.get("original_print_collated") is not False or item.get("independent_review") is not False:
                    errors.append(f"R05B unsupported audit claim: {item.get('id')}")

    # R05-C structural protection: no silent evidence promotion.
    r05c = root / "02-annotations/R05-genealogy-claims.json"
    r05cl = root / "05-audit/R05C-ASSERTION-LEDGER.json"
    if r05c.is_file():
        crows = read_json(r05c).get("claims", [])
        cids = [i.get("id") for i in crows]
        if not crows or len(cids) != len(set(cids)):
            errors.append("R05C duplicate or absent claims")
        for item in crows:
            iid = item.get("id")
            if not isinstance(iid, str) or not re.fullmatch(r"R05C-C[0-9]{2}", iid):
                errors.append(f"R05C invalid id {iid}")
            if item.get("status") != "provisional" or item.get("independent_review") is not False:
                errors.append(f"R05C false verified {iid}")
            if not set(item.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R05C unknown source {iid}")
            if not {"S49", "S58", "S59"}.intersection(item.get("source_ids", [])):
                errors.append(f"R05C missing Russell witness {iid}")
            for name in ("focus","russell_locator","parallel_locator","russell_claim","evidence_correction","evidence_limit","positive_appraisal","revision_trigger"):
                if not item.get(name):
                    errors.append(f"R05C missing {name} for {iid}")
        if not r05cl.is_file():
            errors.append("R05C missing ledger")
        else:
            ledger = read_json(r05cl)
            lid = [i.get("id") for i in ledger.get("items", [])]
            if set(lid) != set(cids) or len(lid) != len(set(lid)):
                errors.append("R05C claims and ledger mismatch")
            for flag in ("russell_first_print_collated","all_primary_original_print_checked","independent_content_review"):
                if ledger.get(flag) is not False:
                    errors.append(f"R05C unsupported audit {flag}")
            for item in ledger.get("items", []):
                if item.get("status") != "provisional" or item.get("original_print_collated") is not False or item.get("independent_review") is not False:
                    errors.append(f"R05C audit item wrongly promoted {item.get('id')}")
        bpath = root / "02-annotations/R05-aristotle-claims.json"
        if bpath.is_file():
            b05 = next((i for i in read_json(bpath).get("claims", []) if i.get("id")=="R05B-C05"), {})
            if "S63" not in b05.get("source_ids", []):
                errors.append("R05C II.19 backlink missing")

    # R06-A: source-status and primary-translation provenance are audited separately.
    r06_path = root / "02-annotations/R06-medieval-claims.json"
    r06_ledger = root / "05-audit/R06-ASSERTION-LEDGER.json"
    if r06_path.is_file():
        r06 = read_json(r06_path)
        entries = r06.get("claims", [])
        ids06 = [x.get("id") for x in entries]
        if not entries or len(ids06) != len(set(ids06)):
            errors.append("R06 claims missing or duplicate IDs")
        for x in entries:
            key = x.get("id")
            if not isinstance(key,str) or not re.fullmatch(r"R06-C[0-9]{2}", key):
                errors.append(f"R06 invalid claim ID: {key}")
            if x.get("status") != "provisional" or x.get("independent_review") is not False:
                errors.append(f"R06 unreviewed promotion: {key}")
            if "S76" not in x.get("source_ids", []):
                errors.append(f"R06 missing Russell chapter witness: {key}")
            if not set(x.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R06 claim unknown source: {key}")
            for f in ("focus","speaker","russell_locator","primary_locator","russell_summary",
                      "strongest_reading","primary_or_scholarly_check","critical_pressure",
                      "positive_appraisal","revision_trigger"):
                if not x.get(f):
                    errors.append(f"R06 claim missing {f}: {key}")
        if not r06_ledger.is_file():
            errors.append("R06 evidence ledger missing")
        else:
            led = read_json(r06_ledger)
            audit_ids = [x.get("id") for x in led.get("items", [])]
            if len(audit_ids) != len(set(audit_ids)) or set(audit_ids) != set(ids06):
                errors.append("R06 ledger must map 1:1 to claims")
            for f in ("russell_original_first_print_collated","all_philosophers_original_language_collated","independent_content_review"):
                if led.get(f) is not False:
                    errors.append(f"R06 fake high evidence level: {f}")
            for x in led.get("items", []):
                key = x.get("id")
                if x.get("status") != "provisional" or x.get("original_first_print_collated") is not False or x.get("independent_review") is not False:
                    errors.append(f"R06 unsupported ledger promotion: {key}")
                if not set(x.get("source_ids", [])).issubset(source_ids):
                    errors.append(f"R06 ledger has unknown source: {key}")
                if x.get("primary_translation_checked") is not (("S81" in x.get("source_ids", [])) or ("S82" in x.get("source_ids", []))):
                    errors.append(f"R06 primary translation witness mismatch: {key}")

    # R06-B translation-level evidence cannot be treated as Arabic facsimile.
    r06b_path = root / "02-annotations/R06-ghazali-claims.json"
    r06b_audit = root / "05-audit/R06B-ASSERTION-LEDGER.json"
    if r06b_path.is_file():
        rec = read_json(r06b_path).get("claims", [])
        rec_ids = [x.get("id") for x in rec]
        if not rec or len(rec_ids) != len(set(rec_ids)):
            errors.append("R06B duplicate claim IDs")
        for x in rec:
            iid = x.get("id")
            if not isinstance(iid, str) or not re.fullmatch(r"R06B-C[0-9]{2}", iid):
                errors.append(f"R06B invalid claim ID: {iid}")
            if not {"S76","S88"}.issubset(x.get("source_ids", [])):
                errors.append(f"R06B missing original witness: {iid}")
            if not set(x.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R06B unknown source: {iid}")
            if x.get("status") != "provisional" or x.get("independent_review") is not False:
                errors.append(f"R06B false verification: {iid}")
            for key in ("focus","russell_locator","primary_locator","russell_summary","strongest_reading",
                        "primary_reading","critical_pressure","positive_appraisal","revision_trigger"):
                if not x.get(key):
                    errors.append(f"R06B missing {key}: {iid}")
        if not r06b_audit.is_file():
            errors.append("R06B missing ledger")
        else:
            ar = read_json(r06b_audit)
            rows = ar.get("items", [])
            if len(rows) != len(set(x.get("id") for x in rows)) or set(x.get("id") for x in rows) != set(rec_ids):
                errors.append("R06B audit 1:1 mapping failed")
            for flag in ("russell_original_print_collated","ghazali_original_arabic_collated","marmura_bilingual_text_read","independent_review"):
                if ar.get(flag) is not False:
                    errors.append(f"R06B forged evidence: {flag}")
            for x in rows:
                if x.get("status") != "provisional" or x.get("old_english_translation_read") is not True or x.get("original_arabic_collated") is not False or x.get("independent_review") is not False:
                    errors.append(f"R06B forged item evidence: {x.get('id')}")

    # R06-C: original-language edited selections are not manuscript witness verification.
    cpath = root / "02-annotations/R06-avicenna-claims.json"
    apath = root / "05-audit/R06C-ASSERTION-LEDGER.json"
    if cpath.is_file():
        crows = read_json(cpath).get("claims", [])
        cids = [x.get("id") for x in crows]
        if not crows or len(cids) != len(set(cids)):
            errors.append("R06C duplicate/empty IDs")
        for x in crows:
            k = x.get("id")
            if not isinstance(k,str) or not re.fullmatch(r"R06C-C[0-9]{2}",k):
                errors.append(f"R06C bad ID: {k}")
            if x.get("status") != "provisional" or x.get("independent_review") is not False:
                errors.append(f"R06C false review flag: {k}")
            if "S76" not in x.get("source_ids", []):
                errors.append(f"R06C lacks Russell source: {k}")
            if not set(x.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R06C lacks source ID: {k}")
            if not {"S91","S92","S93","S94","S95","S96","S98","S99","S100"}.intersection(x.get("source_ids", [])):
                errors.append(f"R06C no Arabic text: {k}")
            for f in ("focus","russell_locator","arabic_locator","russell_reading","argument","critical_pressure","positive_appraisal","revision_trigger"):
                if not x.get(f):
                    errors.append(f"R06C missing {f}: {k}")
        if not apath.is_file():
            errors.append("R06C missing ledger")
        else:
            audit = read_json(apath)
            rows = audit.get("items", [])
            ids = [x.get("id") for x in rows]
            if set(ids) != set(cids) or len(ids) != len(set(ids)):
                errors.append("R06C audit mapping failed")
            for flag in ("russell_first_print_collated","ancient_manuscript_collated","complete_I_5_to_I_7_read","independent_review"):
                if audit.get(flag) is not False:
                    errors.append(f"R06C forged manuscript flag: {flag}")
            for item in rows:
                if item.get("status") != "provisional" or item.get("ancient_manuscript_collated") is not False or item.get("independent_review") is not False:
                    errors.append(f"R06C fake source audit: {item.get('id')}")

    # R07-A: 1947 reviewed text cannot be extrapolated to unread reviews.
    r07p = root / "02-annotations/R07-reception-claims.json"
    r07a = root / "05-audit/R07-ASSERTION-LEDGER.json"
    if r07p.is_file():
        r07 = read_json(r07p).get("claims", [])
        keys = [x.get("id") for x in r07]
        if not r07 or len(keys) != len(set(keys)):
            errors.append("R07 missing/duplicate claims")
        for x in r07:
            k = x.get("id")
            if not isinstance(k,str) or not re.fullmatch(r"R07-C[0-9]{2}",k):
                errors.append(f"R07 bad ID: {k}")
            if x.get("status")!="provisional" or x.get("independent_review") is not False:
                errors.append(f"R07 false review: {k}")
            if not {"S101","S102"}.issubset(x.get("source_ids", [])):
                errors.append(f"R07 Berlin witness missing: {k}")
            if not set(x.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R07 unknown source: {k}")
            for field in ("focus","review_locator","reviewer_claim","strongest_reading","counterpoint","revision_trigger"):
                if not x.get(field):
                    errors.append(f"R07 missing {field}: {k}")
        if not r07a.is_file():
            errors.append("R07 ledger missing")
        else:
            au = read_json(r07a)
            ai = [x.get("id") for x in au.get("items", [])]
            if set(ai)!=set(keys) or len(ai)!=len(set(ai)):
                errors.append("R07 evidence ledger mismatch")
            for f in ("original_Mind_fascicle_checked","other_1946_48_reviews_fulltext_read","independent_review"):
                if au.get(f) is not False:
                    errors.append(f"R07 fake review certification: {f}")
            for x in au.get("items", []):
                if x.get("status")!="provisional" or x.get("original_journal_facsimile_checked") is not False or x.get("independent_review") is not False:
                    errors.append(f"R07 falsely certified claim: {x.get('id')}")

    # R07-B: scanned Broad review, Popper indexed excerpt and later Gottlieb essay are distinct source layers.
    r07b_path = root / "02-annotations/R07-broad-popper-claims.json"
    r07b_ledger = root / "05-audit/R07B-ASSERTION-LEDGER.json"
    if r07b_path.is_file():
        r07b_items = read_json(r07b_path).get("claims", [])
        r07b_ids = [x.get("id") for x in r07b_items]
        if not r07b_items or len(r07b_ids) != len(set(r07b_ids)):
            errors.append("R07B missing or duplicate claim IDs")
        for item in r07b_items:
            cid = item.get("id")
            if not isinstance(cid,str) or not re.fullmatch(r"R07B-C[0-9]{2}",cid):
                errors.append(f"R07B invalid ID: {cid}")
            if item.get("status") != "provisional" or item.get("independent_review") is not False:
                errors.append(f"R07B unsupported status promotion: {cid}")
            if item.get("layer") not in {"scanned_review_text","scanned_review_and_full_modern_essay",
                                          "scanned_review_and_transcript","indexed_contemporary_excerpt",
                                          "full_modern_essay_and_scanned_1947"}:
                errors.append(f"R07B source level invalid: {cid}")
            ids = item.get("sources", [])
            if not set(ids).issubset(source_ids):
                errors.append(f"R07B missing sources: {cid}")
            if item.get("layer") == "indexed_contemporary_excerpt" and not {"S113","S114"}.issubset(ids):
                errors.append(f"R07B Popper excerpt mislabeled: {cid}")
            if item.get("layer") != "indexed_contemporary_excerpt" and "S111" not in ids:
                errors.append(f"R07B Broad review witness missing: {cid}")
            for field in ("focus","anchor","claim","reading","pressure","appraisal","trigger"):
                if not item.get(field):
                    errors.append(f"R07B missing {field}: {cid}")
        if not r07b_ledger.is_file():
            errors.append("R07B missing audit ledger")
        else:
            a = read_json(r07b_ledger)
            items = a.get("items", [])
            keys = [x.get("id") for x in items]
            if len(keys) != len(set(keys)) or set(keys) != set(r07b_ids):
                errors.append("R07B ledger must map 1:1")
            for field in ("broad_page_images_visually_collated","popper_1992_full_translation_read",
                          "all_1946_48_review_full_text_checked","independent_review"):
                if a.get(field) is not False:
                    errors.append(f"R07B forged provenance: {field}")
            by_id = {x.get("id"):x for x in r07b_items}
            for item in items:
                k = item.get("id")
                if item.get("status") != "provisional" or item.get("original_review_page_image_checked") is not False or item.get("independent_review") is not False:
                    errors.append(f"R07B unearned peer review: {k}")
                if by_id.get(k,{}).get("layer") != item.get("evidence_layer") or set(by_id.get(k,{}).get("sources",[])) != set(item.get("source_ids",[])):
                    errors.append(f"R07B evidence ledger drift: {k}")
        kant_file = root / "02-annotations/R03-kant-claims.json"
        if kant_file.is_file():
            kcard = next((x for x in read_json(kant_file).get("claims",[]) if x.get("id")=="R03-C06"),{})
            if not {"S09","S111"}.issubset(kcard.get("source_ids", [])):
                errors.append("R07B Kant 4:422 backlink missing")

    # R01-B: separate written narrative bridge, historical corroboration and logical soundness.
    r01b_path = root / "02-annotations/R01-bridge-claims.json"
    r01b_audit = root / "05-audit/R01B-ASSERTION-LEDGER.json"
    if r01b_path.is_file():
        obj = read_json(r01b_path)
        rows = obj.get("claims", [])
        keys = [x.get("id") for x in rows]
        if not rows or len(keys) != len(set(keys)):
            errors.append("R01B missing/duplicate claims")
        valid_types = set(obj.get("bridge_types", []))
        if obj.get("sample_selection") != "purposive_contrast_cases_not_representative":
            errors.append("R01B sample falsely marked representative")
        for x in rows:
            k = x.get("id")
            if not isinstance(k,str) or not re.fullmatch(r"R01B-C[0-9]{2}", k):
                errors.append(f"R01B invalid ID: {k}")
            if x.get("status") != "provisional" or x.get("independent_review") is not False:
                errors.append(f"R01B unjustified promotion: {k}")
            if x.get("bridge_type") not in valid_types:
                errors.append(f"R01B invalid bridge type: {k}")
            if not set(x.get("source_ids",[])).issubset(source_ids):
                errors.append(f"R01B unknown source: {k}")
            if not {"S119","S120","S121","S122"}.intersection(x.get("source_ids", [])):
                errors.append(f"R01B missing scoped Russell text: {k}")
            for field in ("focus","era","context","target","mechanism","russell_locator","internal_evidence",
                          "strongest_reading","evidence_gap","evaluation","revision_trigger"):
                if not x.get(field):
                    errors.append(f"R01B missing {field}: {k}")
        if not r01b_audit.is_file():
            errors.append("R01B missing evidence ledger")
        else:
            aud = read_json(r01b_audit)
            items = aud.get("items", [])
            item_ids = [x.get("id") for x in items]
            if set(item_ids) != set(keys) or len(item_ids) != len(set(item_ids)):
                errors.append("R01B claim ledger mapping failed")
            for f in ("sample_random","russell_first_print_collated","independent_historical_corroboration_complete",
                      "independent_review"):
                if aud.get(f) is not False:
                    errors.append(f"R01B fake provenance: {f}")
            by_id = {x.get("id"):x for x in rows}
            for item in items:
                k = item.get("id")
                if item.get("status") != "provisional" or item.get("original_print_collated") is not False or item.get("independent_review") is not False:
                    errors.append(f"R01B false audited claim: {k}")
                if item.get("bridge_type") != by_id.get(k,{}).get("bridge_type") or set(item.get("source_ids",[])) != set(by_id.get(k,{}).get("source_ids",[])):
                    errors.append(f"R01B evidence drift: {k}")

    # R01-C: modern chapters are purposive samples; publication date is not drafting date.
    r01c_path = root / "02-annotations/R01-modern-claims.json"
    r01c_audit = root / "05-audit/R01C-ASSERTION-LEDGER.json"
    if r01c_path.is_file():
        cdata = read_json(r01c_path)
        crows = cdata.get("claims", [])
        cids = [x.get("id") for x in crows]
        if not crows or len(cids) != len(set(cids)):
            errors.append("R01C duplicate or absent claims")
        if cdata.get("sample_random") is not False or set(cdata.get("russell_witness_same_source_family", [])) != {"S123","S124","S125"}:
            errors.append("R01C fabricated independence/sample")
        for x in crows:
            key = x.get("id")
            if not isinstance(key, str) or not re.fullmatch(r"R01C-C[0-9]{2}", key):
                errors.append(f"R01C invalid ID: {key}")
            if x.get("status") != "provisional" or x.get("independent_review") is not False:
                errors.append(f"R01C falsely certified: {key}")
            if x.get("chapter") not in {"Descartes","Locke","Marx"}:
                errors.append(f"R01C invalid chapter: {key}")
            if not set(x.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R01C bad source: {key}")
            needs = {"Descartes":"S123","Locke":"S124","Marx":"S125"}
            if needs.get(x.get("chapter")) not in x.get("source_ids", []):
                errors.append(f"R01C missing Russell chapter source: {key}")
            for field in ("subject","russell_locator","historical_context","target","author_text",
                          "bridge_type","bridge_mechanism","best_reading","counterpressure","recheck"):
                if not x.get(field):
                    errors.append(f"R01C missing {field}: {key}")
        if not r01c_audit.is_file():
            errors.append("R01C missing evidence ledger")
        else:
            audit = read_json(r01c_audit)
            audits = audit.get("items", [])
            a_ids = [x.get("id") for x in audits]
            if set(a_ids) != set(cids) or len(a_ids) != len(set(a_ids)):
                errors.append("R01C evidence mapping mismatch")
            if audit.get("russell_1945_first_print_collated") is not False or audit.get("primary_original_first_print_collated") is not False or audit.get("independent_review") is not False:
                errors.append("R01C fake first-print or peer review")
            by_id = {x.get("id"):x for x in crows}
            for a in audits:
                k = a.get("id")
                if a.get("status")!="provisional" or a.get("original_print_collated") is not False or a.get("independent_review") is not False:
                    errors.append(f"R01C false audited promotion: {k}")
                if set(a.get("source_ids",[])) != set(by_id.get(k,{}).get("source_ids", [])) or a.get("bridge_type")!=by_id.get(k,{}).get("bridge_type"):
                    errors.append(f"R01C evidence ledger drift: {k}")
    # R01-D original-language edited texts are not author autograph/first-print witnesses.
    r01d = root / "02-annotations/R01-original-language-claims.json"
    r01da = root / "05-audit/R01D-ASSERTION-LEDGER.json"
    if r01d.is_file():
        drows = read_json(r01d).get("claims", [])
        dkeys = [x.get("id") for x in drows]
        if not drows or len(dkeys) != len(set(dkeys)):
            errors.append("R01D missing or duplicate claims")
        for x in drows:
            k = x.get("id")
            if not isinstance(k,str) or not re.fullmatch(r"R01D-C[0-9]{2}",k):
                errors.append(f"R01D invalid id: {k}")
            if x.get("status") != "provisional" or x.get("independent_review") is not False:
                errors.append(f"R01D unearned verification: {k}")
            if not {"S134","S135"}.intersection(x.get("source_ids", [])):
                errors.append(f"R01D no original language witness: {k}")
            if not set(x.get("source_ids", [])).issubset(source_ids):
                errors.append(f"R01D unknown source: {k}")
            for field in ("focus","russell_locator","original_locator","reading","strength","limit","next"):
                if not x.get(field):
                    errors.append(f"R01D missing {field}: {k}")
        if not r01da.is_file():
            errors.append("R01D missing audit ledger")
        else:
            a = read_json(r01da)
            entries = a.get("items", [])
            ids = [x.get("id") for x in entries]
            if len(ids) != len(set(ids)) or set(ids) != set(dkeys):
                errors.append("R01D evidence ledger mismatch")
            for col in ("first_edition_collated","autograph_collated","independent_review"):
                if a.get(col) is not False:
                    errors.append(f"R01D forged first print: {col}")
            by_id = {x.get("id"):x for x in drows}
            for e in entries:
                k = e.get("id")
                if e.get("status") != "provisional" or e.get("first_print_collated") is not False or e.get("independent_review") is not False:
                    errors.append(f"R01D false audit state: {k}")
                if set(e.get("source_ids",[])) != set(by_id.get(k,{}).get("source_ids",[])):
                    errors.append(f"R01D evidence mapping drift: {k}")

    # R01-E: Locke composition chronology, publication preface and modern abstracts are distinct witness layers.
    r01e_path = root / "02-annotations/R01-locke-chronology-claims.json"
    r01e_ledger = root / "05-audit/R01E-ASSERTION-LEDGER.json"
    if r01e_path.is_file():
        doc = read_json(r01e_path)
        r01e_rows = doc.get("claims", [])
        r01e_ids = [x.get("id") for x in r01e_rows]
        if not r01e_rows or len(r01e_ids) != len(set(r01e_ids)):
            errors.append("R01E missing or duplicate cards")
        if doc.get("new_2026_history_only_abstract") is not True or doc.get("only_original_primary_preface_in_later_edition") is not True or doc.get("conclusions_provisional") is not True:
            errors.append("R01E misreported evidence layer")
        for rec in r01e_rows:
            key = rec.get("id")
            if not isinstance(key,str) or not re.fullmatch(r"R01E-C[0-9]{2}", key):
                errors.append(f"R01E invalid ID: {key}")
            if rec.get("status") != "provisional" or rec.get("independent_review") is not False:
                errors.append(f"R01E false verification: {key}")
            ids = rec.get("source_ids", [])
            if "S136" not in ids or not set(ids).issubset(source_ids):
                errors.append(f"R01E missing Russell/new source: {key}")
            for fld in ("focus","russell_anchor","locke_anchor","historical_claim","positive_reading","correction","limits","revision_trigger"):
                if not rec.get(fld):
                    errors.append(f"R01E missing {fld}: {key}")
        if not r01e_ledger.is_file():
            errors.append("R01E evidence ledger absent")
        else:
            audit = read_json(r01e_ledger)
            entries = audit.get("items", [])
            names = [x.get("id") for x in entries]
            if len(names) != len(set(names)) or set(names) != set(r01e_ids):
                errors.append("R01E 1:1 ledger mismatch")
            for fld in ("russell_first_print_visually_collated","locke_1689_original_titlepage_collated",
                        "goldie_2026_full_chapter_read","tyrrell_2025_full_article_read","independent_review"):
                if audit.get(fld) is not False:
                    errors.append(f"R01E unsupported source promotion: {fld}")
            by_id = {rec.get("id"):rec for rec in r01e_rows}
            for rec in entries:
                k = rec.get("id")
                if rec.get("status") != "provisional" or rec.get("original_print_collated") is not False or rec.get("independent_review") is not False:
                    errors.append(f"R01E unaudited promotion: {k}")
                if set(rec.get("source_ids", [])) != set(by_id.get(k,{}).get("source_ids",[])):
                    errors.append(f"R01E ledger provenance drift: {k}")

    # R01-F: exact Book I §124 vs Book II §124; later edited text is not first print.
    p_f = root / "02-annotations/R01-tyrrell-claims.json"
    a_f = root / "05-audit/R01F-ASSERTION-LEDGER.json"
    if p_f.is_file():
        fdata=read_json(p_f)
        rows=fdata.get("claims",[])
        ids=[x.get("id") for x in rows]
        if not rows or len(ids)!=len(set(ids)):
            errors.append("R01F duplicate or empty")
        if fdata.get("primary_first_print_collated") is not False or fdata.get("accepted_manuscript_full_text_read") is not False:
            errors.append("R01F falsified first print/full article")
        for rec in rows:
            k=rec.get("id")
            if not isinstance(k,str) or not re.fullmatch(r"R01F-C[0-9]{2}",k):
                errors.append(f"R01F bad id {k}")
            if rec.get("status")!="provisional" or rec.get("independent_review") is not False:
                errors.append(f"R01F review flag {k}")
            if "S145" not in rec.get("source_ids",[]) or not set(rec.get("source_ids",[])).issubset(source_ids):
                errors.append(f"R01F missing First Treatise witness {k}")
            for key in ("focus","original_locator","argument","russell_link","best_reading","limits","next"):
                if not rec.get(key):
                    errors.append(f"R01F missing {key} {k}")
        if not a_f.is_file():
            errors.append("R01F ledger absent")
        else:
            aud=read_json(a_f)
            aa=aud.get("items",[])
            aaids=[x.get("id") for x in aa]
            if set(ids)!=set(aaids) or len(aaids)!=len(set(aaids)):
                errors.append("R01F ledger 1:1 mismatch")
            for key in ("primary_first_print_collated","accepted_manuscript_full_text_read","independent_review"):
                if aud.get(key) is not False:
                    errors.append(f"R01F fake audit {key}")
            by_id={x.get("id"):x for x in rows}
            for rec in aa:
                k=rec.get("id")
                if rec.get("status")!="provisional" or rec.get("first_print_collated") is not False or rec.get("independent_review") is not False:
                    errors.append(f"R01F fraudulent item {k}")
                if set(rec.get("source_ids",[]))!=set(by_id.get(k,{}).get("source_ids",[])):
                    errors.append(f"R01F evidence mismatch {k}")
    # R01-G: scholar's PDF text reading is not manuscript or original-print collation.
    p_g = root / "02-annotations/R01-waldmann-claims.json"
    a_g = root / "05-audit/R01G-ASSERTION-LEDGER.json"
    if p_g.is_file():
        g = read_json(p_g)
        gc = g.get("claims",[])
        ids_g = [x.get("id") for x in gc]
        if not gc or len(ids_g) != len(set(ids_g)):
            errors.append("R01G duplicate/absent cards")
        if g.get("independent_original_17th_century_edition_collated") is not False or g.get("independent_review") is not False:
            errors.append("R01G false original collation")
        for x in gc:
            key=x.get("id")
            if not isinstance(key,str) or not re.fullmatch(r"R01G-C[0-9]{2}",key):
                errors.append(f"R01G invalid id: {key}")
            if x.get("status")!="provisional" or x.get("independent_review") is not False:
                errors.append(f"R01G false card verification: {key}")
            if "S149" not in x.get("source_ids",[]) or not set(x.get("source_ids",[])).issubset(source_ids):
                errors.append(f"R01G missing scholarly PDF source: {key}")
            for field in ("focus","locator","historical_analysis","strongest_reading","critical_caveat","revision_trigger"):
                if not x.get(field):
                    errors.append(f"R01G missing {field}: {key}")
        if not a_g.is_file():
            errors.append("R01G audit missing")
        else:
            aud=read_json(a_g)
            items=aud.get("items",[])
            aids=[x.get("id") for x in items]
            if set(aids)!=set(ids_g) or len(aids)!=len(set(aids)):
                errors.append("R01G ledger 1:1 mismatch")
            for flag in ("waldmann_accepted_pdf_page_images_checked","original_Tyrrell_1681_facsimile_checked",
                         "original_Locke_manuscripts_checked","independent_review"):
                if aud.get(flag) is not False:
                    errors.append(f"R01G fake inspection: {flag}")
            look={x.get("id"):x for x in gc}
            for x in items:
                key=x.get("id")
                if x.get("status")!="provisional" or x.get("independent_original_corroboration") is not False or x.get("independent_review") is not False:
                    errors.append(f"R01G unearned verification: {key}")
                if set(x.get("source_ids",[]))!=set(look.get(key,{}).get("source_ids",[])):
                    errors.append(f"R01G provenance mismatch: {key}")

    # R01-H: source-family identity and pagination arithmetic cannot be promoted to visual collation.
    hclaims = root / "02-annotations/R01-first-print-claims.json"
    haudit = root / "05-audit/R01H-ASSERTION-LEDGER.json"
    hpages = root / "03-comparisons/R01H-PAGINATION-LEDGER.json"
    if hclaims.is_file():
        h = read_json(hclaims)
        crows = h.get("claims", [])
        ckeys = [r.get("id") for r in crows]
        if not crows or len(ckeys)!=len(set(ckeys)):
            errors.append("R01H duplicate/empty claim IDs")
        if set(h.get("catalog_biblio_shared_family",[])) != {"S153","S154"} or set(h.get("locke_same_transcription_family",[])) != {"S156","S157"}:
            errors.append("R01H false independence between catalogs/transcripts")
        for flag in ("russell_1945_first_print_collated","original_Tyrrell_1681_facsimile_collated",
                     "original_Locke_1690_images_collated","independent_review"):
            if h.get(flag) is not False:
                errors.append(f"R01H falsely certified: {flag}")
        for row in crows:
            k = row.get("id")
            if not isinstance(k,str) or not re.fullmatch(r"R01H-C[0-9]{2}",k):
                errors.append(f"R01H invalid ID: {k}")
            if row.get("status")!="provisional" or row.get("independent_review") is not False:
                errors.append(f"R01H bad status: {k}")
            if not set(row.get("source_ids",[])).issubset(source_ids):
                errors.append(f"R01H bad source: {k}")
            for field in ("focus","russell_question","primary_locator","argument","best_reading","counterpoint","next"):
                if not row.get(field):
                    errors.append(f"R01H missing {field}: {k}")
        if not haudit.is_file():
            errors.append("R01H evidence ledger missing")
        else:
            audit = read_json(haudit)
            rows = audit.get("items",[])
            ids = [x.get("id") for x in rows]
            if set(ids)!=set(ckeys) or len(ids)!=len(set(ids)):
                errors.append("R01H claim ledger mismatch")
            for flag in ("russell_1945_first_print_checked","tyrrell_1681_original_images_checked",
                         "locke_1690_original_images_checked","independent_review"):
                if audit.get(flag) is not False:
                    errors.append(f"R01H fake audit flag: {flag}")
            mapping = {x.get("id"):x for x in crows}
            for row in rows:
                k = row.get("id")
                if row.get("original_edition_image_checked") is not False or row.get("independent_review") is not False or row.get("status")!="provisional":
                    errors.append(f"R01H fake item verification: {k}")
                if set(row.get("source_ids",[]))!=set(mapping.get(k,{}).get("source_ids",[])):
                    errors.append(f"R01H source drift: {k}")
        if not hpages.is_file():
            errors.append("R01H pagination ledger missing")
        else:
            counts = read_json(hpages).get("counts",{})
            if counts.get("numbered_physical_page_positions") != 252 or counts.get("derived_extent_before_plate") != 264:
                errors.append("R01H pagination arithmetic inconsistent")
            if read_json(hpages).get("page_image_counted_directly") is not False:
                errors.append("R01H false page-image audit")

    for md in root.rglob("*.md"):
        if ".git" in md.parts:
            continue
        content = md.read_text(encoding="utf-8")
        for target in MD_LINK.findall(content):
            resolved = normalize_markdown_target(md, target)
            if resolved is not None and not resolved.is_file() and not resolved.is_dir():
                errors.append(f"Broken local link {md.relative_to(root)} -> {target}")
            if resolved is not None and root != resolved and root not in resolved.parents:
                errors.append(f"Link escapes repository {md.relative_to(root)} -> {target}")
    try:
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True, check=True).stdout.decode().split("\0")
    except (OSError, subprocess.CalledProcessError):
        tracked = []
    if not tracked:
        tracked = [str(x.relative_to(root)) for x in root.rglob("*") if x.is_file() and ".git" not in x.parts and "sources/local" not in str(x.relative_to(root))]
    artifacts = read_json(root / "04-visuals/GENERATED-ARTIFACTS.json")["items"]
    approved_artifacts = {a.get("path"): a for a in artifacts}
    if len(approved_artifacts) != len(artifacts):
        errors.append("Generated artifact paths must be unique")
    for rel, a in approved_artifacts.items():
        if not rel or not rel.startswith("04-visuals/") or not rel.lower().endswith(".pdf"):
            errors.append(f"Invalid generated artifact path: {rel}")
            continue
        target = (root / rel).resolve()
        if root not in target.parents or not target.is_file():
            errors.append(f"Missing or outside-repo generated artifact: {rel}")
        elif hashlib.sha256(target.read_bytes()).hexdigest() != a.get("sha256"):
            errors.append(f"Generated artifact hash mismatch: {rel}")
        if not a.get("rights") or not a.get("description") or not (root / a.get("generated_by", "__missing__")).is_file():
            errors.append(f"Generated artifact needs rights, description and existing generator: {rel}")
    for name in tracked:
        if not name:
            continue
        p = Path(name)
        if p.suffix.lower() in BANNED_SUFFIX and not (p.suffix.lower() == ".pdf" and name in approved_artifacts):
            errors.append(f"Binary book or unregistered PDF forbidden in tracked files: {name}")
        if str(p).startswith("01-sources/local/") and name != "01-sources/local/.gitkeep":
            errors.append(f"Local copyrighted source must not be tracked: {name}")
        if p.name in {".env", "id_rsa", "id_ed25519"}:
            errors.append(f"Credential-like tracked file: {name}")
    return errors


if __name__ == "__main__":
    failures = validate()
    for f in failures:
        print("ERROR:", f, file=sys.stderr)
    if failures:
        print(f"{len(failures)} failure(s)", file=sys.stderr)
        sys.exit(1)
    print("PASS: repository structure, local links, source refs, witness flags, pilot status and prohibited tracks")
    print("LIMIT: this is structural validation, not philosophical peer review, copyright clearance or remote PR verification")
