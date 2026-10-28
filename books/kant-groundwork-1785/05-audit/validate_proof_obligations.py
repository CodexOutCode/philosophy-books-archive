#!/usr/bin/env python3
"""Structural & logical-fixture validation, NOT a proof of Kant or a scholarly consensus."""
import json
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "03-comparisons" / "FIRST-PROPOSITION-PROOF-OBLIGATIONS.json"
EXPECTED = {"P1-R", "P1-G"}


def inspect(data):
    errors = []
    if data.get("schema_version") != "0.1" or data.get("unit_id") != "KG-P002":
        errors.append("unexpected model schema/unit")
    if data.get("first_edition_facsimile_checked") is not False:
        errors.append("first-edition image must remain unverified")
    if data.get("verification", {}).get("independent_philosophy_review") != "not_checked":
        errors.append("independent review has not been carried out")
    hypotheses = data.get("hypotheses", [])
    if {h.get("id") for h in hypotheses} != EXPECTED or len(hypotheses) != 2:
        errors.append("missing or duplicate reconstruction hypothesis")
    for hypothesis in hypotheses:
        if not hypothesis.get("source_id") and not hypothesis.get("source_ids"):
            errors.append("hypothesis missing source")
        checks = hypothesis.get("proof_obligations", [])
        if not checks or len({x.get("id") for x in checks}) != len(checks):
            errors.append("missing or duplicate proof obligations")
        for check in checks:
            if check.get("status") != "open" or not check.get("question"):
                errors.append("an unproved premise is marked as complete")
    # The real scholarly register must preserve all seven unresolved first-pass checks.
    if data.get("cross_scope_evidence"):
        proofs = [item for h in hypotheses for item in h.get("proof_obligations", [])]
        if len(proofs) != 7:
            errors.append("full evidence register must contain exactly seven obligations")
        for proof in proofs:
            first = proof.get("first_pass", {})
            if first.get("finding") != "textual_anchor_located_not_proof" or not first.get("anchors") or not first.get("unresolved_bridge"):
                errors.append(f"evidence bridge incomplete or prematurely accepted: {proof.get('id')}")
        for item in data.get("cross_scope_evidence", []):
            if item.get("facsimile_1785") != "not_checked" or not item.get("AA_url"):
                errors.append("AA4:390 first-edition evidence overstated or unsourced")
        vocab = data.get("logical_vocabulary", {})
        if not all(vocab.get(k) for k in ("B", "D", "L", "C", "W")) or not data.get("semantic_warning"):
            errors.append("subjective and objective motive meanings conflated")
    # A second-pass analysis never licenses upgrading a still-open proof obligation.
    second_passes = [(p.get("id"), p.get("second_pass"))
                     for h in hypotheses for p in h.get("proof_obligations", [])
                     if "second_pass" in p]
    if second_passes:
        if len(second_passes) != 1 or second_passes[0][0] != "R-B2":
            errors.append("unexpected/duplicate second-pass proof claim")
        for proof_id, details in second_passes:
            if (not isinstance(details, dict) or details.get("status") != "open"
                or details.get("philosophy_acceptance") != "not_passed"
                or not details.get("audit_ref")
                or len(details.get("missing_bridges", [])) < 3):
                errors.append(f"{proof_id}: second-pass lacks explicit unproved bridges")
    premise = data.get("kahn_2026_necessary_condition", {})
    if premise.get("formula") != "W -> (C and D)" or premise.get("status") != "scholar_interpretation_not_accepted_theorem":
        errors.append("scholar's necessary condition has been misrepresented")
    witnesses = {x.get("role"): x for x in data.get("countermodels", [])}
    mistaken = witnesses.get("refutes_D_implies_C", {})
    suff = witnesses.get("refutes_C_and_D_suffices_for_W", {})
    if not (mistaken.get("D") is True and mistaken.get("C") is False and mistaken.get("W") is False):
        errors.append("CM1 is not a countermodel for D implies C")
    if not (suff.get("C") is True and suff.get("D") is True and suff.get("W") is False):
        errors.append("CM2 is not a countermodel for sufficient-condition inference")
    for case in data.get("illustrative_cases", []) + data.get("countermodels", []):
        if any(type(case.get(k)) is not bool for k in ("C", "D", "W")):
            errors.append(f"{case.get('id')}: non-Boolean logical variables")
        elif case["W"] and not (case["C"] and case["D"]):
            errors.append(f"{case.get('id')}: contradicts assumed Kahn necessary-condition model")
    return errors


def self_test():
    example = {
        "schema_version": "0.1", "unit_id": "KG-P002",
        "first_edition_facsimile_checked": False,
        "verification": {"independent_philosophy_review": "not_checked"},
        "hypotheses": [
            {"id": "P1-R", "source_id": "S1", "proof_obligations": [{"id": "R1", "question": "?", "status": "open"}]},
            {"id": "P1-G", "source_ids": ["S2"], "proof_obligations": [{"id": "G1", "question": "?", "status": "open"}]}
        ],
        "kahn_2026_necessary_condition": {"formula": "W -> (C and D)", "status": "scholar_interpretation_not_accepted_theorem"},
        "countermodels": [
            {"id": "CM1", "role": "refutes_D_implies_C", "C": False, "D": True, "W": False},
            {"id": "CM2", "role": "refutes_C_and_D_suffices_for_W", "C": True, "D": True, "W": False}
        ],
        "illustrative_cases": []
    }
    assert inspect(example) == []
    bad = json.loads(json.dumps(example))
    bad["countermodels"][0]["C"] = True
    assert inspect(bad)
    bad = json.loads(json.dumps(example))
    bad["hypotheses"][0]["proof_obligations"][0]["status"] = "accepted"
    assert inspect(bad)
    bad = json.loads(json.dumps(example))
    bad["cross_scope_evidence"] = [{"AA_url": "https://example.org", "facsimile_1785": "not_checked"}]
    assert inspect(bad), "evidence-backed model without seven source checks must fail"
    bad = json.loads(json.dumps(example))
    bad["hypotheses"][0]["proof_obligations"][0]["second_pass"] = {
        "status": "accepted", "philosophy_acceptance": "passed",
        "audit_ref": "imagined.md", "missing_bridges": []}
    assert inspect(bad), "premature second-pass acceptance must fail"
    print("PASS: valid fixture + four deliberate logical/evidence failures rejected")


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
        return 0
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        problems = inspect(data)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2
    if problems:
        for problem in problems:
            print("FAIL:", problem, file=sys.stderr)
        return 1
    print("PASS: hypotheses, open proof obligations and countermodel structure (not philosophy)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
