#!/usr/bin/env python3
"""Structural and truth-fixture guard for O1; not a proof of Kant's moral law."""
import copy
import itertools
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "03-comparisons" / "O1-FORM-OBJECTIVITY-EDITION-PRESSURE.json"

def imp(p, q):
    return (not p) or q

def assignments(*names):
    for booleans in itertools.product((False, True), repeat=len(names)):
        yield dict(zip(names, booleans))

def model_valid(model_id):
    if model_id == "M1":
        return all(not imp(v["O"], v["U"]) or imp(v["O"], v["U"]) for v in assignments("O", "U"))
    if model_id == "M2":
        return all(not (imp(v["O"], v["U"]) and v["U"]) or v["O"] for v in assignments("O", "U"))
    if model_id == "M3":
        return all(not (imp(v["A"], v["F"]) and v["A"]) or v["F"] for v in assignments("A", "F"))
    if model_id == "M4":
        return all(not (imp(v["A"], v["F"]) and v["A"]) or v["O"] for v in assignments("A", "F", "O"))
    if model_id == "M5":
        return all(not (imp(v["C"], v["Q"]) and v["C"]) or v["Q"] for v in assignments("C", "Q"))
    if model_id == "M6":
        return all(not (imp(v["C"], v["Q"]) and v["Q"]) or v["J"] for v in assignments("C", "Q", "J"))
    if model_id == "M7":
        return all(not v["H"] or v["C"] for v in assignments("H", "C"))
    raise ValueError(f"unknown model {model_id}")

EXPECTED = {"M1": True, "M2": False, "M3": True, "M4": False, "M5": True, "M6": False, "M7": False}
COUNTERVALUATIONS = {
    "M2": {"O": False, "U": True},
    "M4": {"A": True, "F": True, "O": False},
    "M6": {"C": False, "Q": True, "J": False},
    "M7": {"H": True, "C": False},
}

def inspect(data):
    faults = []
    if (data.get("schema_version") != "0.1" or data.get("unit_id") != "KG-P002"
            or data.get("status") != "open_not_independently_accepted"
            or data.get("primary_scope") != "AA 4:393-400"):
        faults.append("schema, scope, or acceptance incorrectly upgraded")
    if data.get("first_edition_facsimile_checked") is not False or data.get("second_edition_page80_facsimile_checked") is not False:
        faults.append("unverified edition images marked checked")
    variant = data.get("variants", {})
    if (variant.get("id") != "V-008" or "Maxime" not in variant.get("first_1785", "")
            or "Maxime" not in variant.get("second_1786", "")
            or "Materie" not in variant.get("akademie_1903", "")
            or "Materie" not in variant.get("edited_1786v", "")
            or variant.get("verified_level") != "D1_transcriptions_and_AA_digitized_text_only"
            or variant.get("original_1785_scan") != "not_checked"
            or variant.get("original_1786_scan") != "not_checked"
            or variant.get("no_authorship_or_author_intent_inference") is not True):
        faults.append("V-008 original-vs-editorial distinction misreported")
    scholar = data.get("scholarship", {})
    if (scholar.get("doi") != "10.1017/S1369415424000414"
            or "no_pdf_image_review" not in scholar.get("reading_level", "")
            or len(scholar.get("not_read", [])) < 2
            or len(scholar.get("positions", [])) < 3):
        faults.append("Biondi evidence tier or competing interpretation overstated")
    sources = data.get("primary_sources", [])
    if len(sources) != 8 or len({x.get("id") for x in sources}) != 8:
        faults.append("missing/duplicated Kant AA anchor")
    else:
        if sum(x.get("scope") == "pilot" for x in sources) != 1:
            faults.append("cross-scope AA pages improperly counted in pilot")
    models = {m.get("id"): m for m in data.get("conditional_models", [])}
    if len(data.get("conditional_models", [])) != 7 or set(models) != set(EXPECTED):
        faults.append("missing/duplicate logical fixture")
    else:
        for name, result in EXPECTED.items():
            if models[name].get("expect_valid") is not result or model_valid(name) is not result:
                faults.append(f"{name}: invalid expected entailment state")
        for name, witness in COUNTERVALUATIONS.items():
            if models[name].get("witness") != witness:
                faults.append(f"{name}: missing non-entailment valuation")
    bridges = data.get("philosophy_bridges", [])
    if len(bridges) != 5 or len({x.get("id") for x in bridges}) != 5 or any(x.get("status") != "open" for x in bridges):
        faults.append("philosophical gaps prematurely closed")
    bounds = data.get("interpretation_constraints", {})
    if any(bounds.get(k) is not True for k in (
            "no_pilot_scope_expansion", "no_new_main_graph_entails_arrows",
            "no_original_edition_scan_upgrade", "author_side_logical_fixture_only",
            "no_historical_Kant_counterexample_claim", "no_philosophical_proof_acceptance")):
        faults.append("research boundaries missing")
    if bounds.get("review_status") != "not_checked":
        faults.append("independent review invented")
    return faults

def self_test(data):
    assert not inspect(data), inspect(data)
    attacks = [
        ("false acceptance", lambda x: x.update(status="independently_accepted")),
        ("false first image", lambda x: x.update(first_edition_facsimile_checked=True)),
        ("false second image", lambda x: x.update(second_edition_page80_facsimile_checked=True)),
        ("modern word as original", lambda x: x["variants"].update(first_1785="eine Materie")),
        ("invented publisher PDF review", lambda x: x["scholarship"].update(reading_level="full_pdf_image_review")),
        ("wrong reversal", lambda x: x["conditional_models"][1].update(expect_valid=True)),
        ("missing witness", lambda x: x["conditional_models"][3].pop("witness")),
        ("closed proof", lambda x: x["philosophy_bridges"][0].update(status="accepted")),
        ("count cross scope", lambda x: x["primary_sources"][1].update(scope="pilot")),
        ("invented independent review", lambda x: x["interpretation_constraints"].update(review_status="passed")),
    ]
    for name, attack in attacks:
        damaged = copy.deepcopy(data)
        attack(damaged)
        assert inspect(damaged), f"negative example falsely accepted: {name}"
    return len(attacks)

if __name__ == "__main__":
    content = json.loads(SOURCE.read_text(encoding="utf-8"))
    faults = inspect(content)
    if faults:
        for fault in faults:
            print("FAIL:", fault, file=sys.stderr)
        raise SystemExit(1)
    print("PASS: O1 7 logical fixtures, 5 open bridges, V-008 edition restrictions")
    if "--self-test" in sys.argv:
        print("PASS: intentional-invalid cases rejected:", self_test(content))
