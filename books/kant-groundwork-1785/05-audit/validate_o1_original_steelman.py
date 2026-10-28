#!/usr/bin/env python3
"""Fail closed on evidence status, logical non-entailment and edition tier for
O1 1785/1786 Maxime reconstruction. This is NOT independent ethical proof.
Run: python books/kant-groundwork-1785/05-audit/validate_o1_original_steelman.py --self-test
"""
import copy
import itertools
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "03-comparisons" / "O1-MAXIME-V008-BIONDI-STEELMAN.json"

def implies(a, b):
    return (not a) or b

def assignments(*names):
    for values in itertools.product((False, True), repeat=len(names)):
        yield dict(zip(names, values))

def entails(case):
    if case == "A_does_not_invert":
        return all(not (implies(v["O"], v["U"]) and
                        implies(v["O"], v["E"]) and implies(v["O"], v["S"]) and
                        v["U"] and v["E"] and v["S"]) or v["O"]
                   for v in assignments("O", "U", "E", "S"))
    if case == "B_requires_explicit_G_bridge":
        return all(not (v["U"] and v["E"] and v["S"] and v["G"] and
                        implies(v["U"] and v["E"] and v["S"] and v["G"], v["O"]))
                   or v["O"]
                   for v in assignments("U", "E", "S", "G", "O"))
    if case == "B_without_G_bridge":
        return all(not (v["U"] and v["E"] and v["S"]) or v["O"]
                   for v in assignments("U", "E", "S", "G", "O"))
    if case == "CI_conditional_not_existence":
        return all(not (implies(v["C"], v["S"]) and v["S"]) or v["C"]
                   for v in assignments("C", "S"))
    if case == "O1_form_not_normative":
        return all(not v["F"] or v["O"]
                   for v in assignments("F", "O"))
    raise ValueError("unknown formal test " + case)

EXPECTED = {
    "A_does_not_invert": False,
    "B_requires_explicit_G_bridge": True,
    "B_without_G_bridge": False,
    "CI_conditional_not_existence": False,
    "O1_form_not_normative": False,
}
COUNTERS = {
    "A_does_not_invert": {"O": False, "U": True, "E": True, "S": True},
    "B_without_G_bridge": {"U": True, "E": True, "S": True, "G": False, "O": False},
    "CI_conditional_not_existence": {"C": False, "S": True},
    "O1_form_not_normative": {"F": True, "O": False},
}

def inspect(d):
    errors = []
    if (d.get("schema_version") != "0.1" or d.get("unit_id") != "KG-P002"
            or d.get("obligation_id") != "R-B2" or d.get("status") != "open"
            or d.get("independent_review") != "not_passed"
            or d.get("primary_scope") != "AA 4:393-400"):
        errors.append("scope or independent acceptance upgraded")
    if (d.get("first_edition_1785_printed_page80_image") != "not_checked"
            or d.get("second_edition_1786_printed_page80_image") != "not_checked"):
        errors.append("claimed original page 80 facsimile proof not obtained")
    v = d.get("version_watch", {})
    if (v.get("id") != "V-008"
            or "Maxime" not in v.get("digital_1785", "")
            or "Maxime" not in v.get("digital_1786", "")
            or "Materie" not in v.get("editorial_1786v", "")
            or "Materie" not in v.get("editorial_1903", "")
            or v.get("verification_level") != "D1_transcribed_witnesses_not_two_page_images"
            or v.get("local_quote_affected") is not True
            or v.get("systematic_matter_argument_destroyed") is not False):
        errors.append("original edition/editorial choice or philosophical effect conflated")
    t = d.get("textual_survival", [])
    if (len(t) != 5 or {x.get("id") for x in t} != {f"T{i}" for i in range(1,6)}
            or any(x.get("dependent_on_editorial_Materie") is not False or
                   x.get("status") != "attested_AA_digital" for x in t)):
        errors.append("independent context evidence misrepresented")
    reading = d.get("edition_policy_candidates", [])
    if (len(reading) != 3 or {x.get("id") for x in reading} != {"E0","E1","E2"}
            or any(x.get("claim_of_author_intent") is not False for x in reading)
            or not any(x.get("id") == "E0" and x.get("status") == "default_original_witness"
                       for x in reading)):
        errors.append("editorial speculation silently promoted to original")
    scholar = d.get("scholarly_fairness", {})
    if (scholar.get("pdf_page_images_reviewed") is not False
            or scholar.get("other_books_directly_read") is not False
            or "formula_relation" not in scholar.get("Biondi_2024_claim_scope", "")
            or "already are moral laws" not in scholar.get("explicit_prior_filter", "")
            or "not ordinary logical inference" not in scholar.get("section_4_3", "")):
        errors.append("Biondi thesis or source reading level falsely credited")
    routes = d.get("reconstruction_routes", [])
    if (len(routes) != 3 or {x.get("id") for x in routes} != {"A","B","C"}
            or any(x.get("non_circular_O_proof") is not False or
                   x.get("asserts_O_exists") is not False for x in routes)
            or not any(x.get("id") == "B" and x.get("status") == "missing_independent_G" for x in routes)):
        errors.append("analysis or constitutive reconstruction misreported as normative proof")
    anchors = d.get("Kant_boundary_anchors", [])
    if (len(anchors) != 6 or any(x.get("role") != "context_only" for x in anchors)
            or not {"4:431.29-34","4:432.18-24","4:450.18-29","4:453.03-18",
                    "4:461.07-24","4:461.25-37"}.issubset({x.get("AA") for x in anchors})):
        errors.append("Kant III reply and limits mis-scoped")
    models = d.get("propositional_fixtures", [])
    idx = {x.get("id"): x for x in models}
    if len(models) != 5 or set(idx) != set(EXPECTED):
        errors.append("logic models missing or duplicated")
    else:
        for name, result in EXPECTED.items():
            if (entails(name) is not result or
                    idx[name].get("expected_entails") is not result):
                errors.append("incorrect conditional consequence: " + name)
            if name in COUNTERS and idx[name].get("countervaluation") != COUNTERS[name]:
                errors.append("missing/wrong countervaluation: " + name)
        if ("not evidence G has been grounded" not in
                idx["B_requires_explicit_G_bridge"].get("epistemic_warning", "")):
            errors.append("conditional proof confused with justified bridge")
    bridges = d.get("missing_independent_bridges", [])
    if (len(bridges) != 5 or {x.get("id") for x in bridges} != {f"B{i}" for i in range(1,6)}
            or any(x.get("status") != "open" for x in bridges)):
        errors.append("unjustified closure of philosophical bridge")
    guard = d.get("review_guard", {})
    if (any(guard.get(k) is not True for k in (
            "no_pilot_scope_expansion","no_D3_or_first_edition_upgrade",
            "cannot_autoclose_R_B2","cannot_autoclose_R_B3",
            "original_Materie_quote_not_certified",
            "avoid_mischaracterizing_Biondi",
            "do_not_claim_GIII_fails_to_reply_to_circle",
            "future_image_check_required"))
            or guard.get("independent_philosophy_acceptance") != "not_passed"):
        errors.append("fail-closed research gates weakened")
    return errors

def self_test(d):
    assert not inspect(d), inspect(d)
    attacks = [
        ("promote evidence to D3", lambda x: x["version_watch"].update(
            verification_level="D3_two_edition_facs_image")),
        ("pretend saw first edition", lambda x: x.update(
            first_edition_1785_printed_page80_image="checked")),
        ("pretend saw second edition", lambda x: x.update(
            second_edition_1786_printed_page80_image="checked")),
        ("replace 1785 with edited text", lambda x: x["version_watch"].update(
            digital_1785="eine Materie")),
        ("erase Biondi's prior filter", lambda x: x["scholarly_fairness"].update(
            explicit_prior_filter="all arbitrary maxims")),
        ("pretend constructive proof", lambda x: x["reconstruction_routes"][1].update(
            non_circular_O_proof=True)),
        ("misclassify context as pilot", lambda x: x["Kant_boundary_anchors"][3].update(
            role="pilot")),
        ("invert unproved bridge", lambda x: x["propositional_fixtures"][0].update(
            expected_entails=True)),
        ("erase counterexample", lambda x: x["propositional_fixtures"][2].pop(
            "countervaluation")),
        ("deny Kant's third-section reply", lambda x: x["review_guard"].update(
            do_not_claim_GIII_fails_to_reply_to_circle=False)),
        ("close subbridge", lambda x: x["missing_independent_bridges"][0].update(
            status="accepted")),
        ("invent philosophical review", lambda x: x.update(independent_review="passed")),
    ]
    for label, attack in attacks:
        bad = copy.deepcopy(d)
        attack(bad)
        assert inspect(bad), "false acceptance of negative fixture: " + label
    return len(attacks)

if __name__ == "__main__":
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    errors = inspect(data)
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        raise SystemExit(1)
    print("PASS: O1 5 conditional fixtures / 5 witness-independent text anchors / 5 bridges OPEN")
    if "--self-test" in sys.argv:
        print("PASS: rejected invalid evidence statuses:", self_test(data))
