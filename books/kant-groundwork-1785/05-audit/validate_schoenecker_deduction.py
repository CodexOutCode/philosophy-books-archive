#!/usr/bin/env python3
"""Check typed Schönecker premise register and finite propositional fixtures.
Never treats formal validity as proof of Kant's substantive moral claims.
Usage:
  python books/kant-groundwork-1785/05-audit/validate_schoenecker_deduction.py --self-test
  python books/kant-groundwork-1785/05-audit/validate_schoenecker_deduction.py
"""
import copy
import itertools
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "03-comparisons" / "R-B3-SCHOENECKER-DEDUCTION.json"

EXPECTED_PASSAGES = {
    "S1": "schonecker_P1S_reconstruction",
    "S2": "schonecker_added_classification_premise",
    "SC": "deductive_conclusion",
    "O1": "schonecker_added_law_identification_premise",
    "O2": "schonecker_quantifier_strengthening",
    "OC": "deductive_conclusion",
    "M1": "schonecker_explicit_definition_bridge",
    "M2": "conjunction_of_SC_OC",
    "P3": "Kant_explicit_third_proposition",
}
EXPECTED_STAGES = {
    "subjective": (["S1", "S2"], "SC"),
    "objective": (["O1", "O2"], "OC"),
    "conjunction": (["SC", "OC"], "M2"),
    "definition": (["M1", "M2"], "P3"),
}
EXPECTED_FIXTURE_VALIDITY = {
    "subjective": True, "objective": True, "conjunction": True,
    "independent_definition": False, "definition_with_bridge": True,
    "formal_law_without_bridge": False, "necessary_condition_not_definition": False,
}


def implies(x, y):
    return not x or y


def cases(*names):
    for values in itertools.product((False, True), repeat=len(names)):
        yield dict(zip(names, values))


def fixture_result(name):
    if name == "subjective":
        return all(not (implies(v["A"], v["R"]) and implies(v["D"], v["A"]))
                   or implies(v["D"], v["R"]) for v in cases("D", "A", "R"))
    if name == "objective":
        return all(not (implies(v["F"], v["O"]) and implies(v["D"], v["F"]))
                   or implies(v["D"], v["O"]) for v in cases("D", "F", "O"))
    if name == "conjunction":
        return all(not (implies(v["D"], v["R"]) and implies(v["D"], v["O"]))
                   or implies(v["D"], v["R"] and v["O"]) for v in cases("D", "R", "O"))
    if name == "independent_definition":
        return all(not (v["SC"] and v["OC"]) or v["P3"] for v in cases("SC", "OC", "P3"))
    if name == "definition_with_bridge":
        return all(not (v["SC"] and v["OC"] and implies(v["SC"] and v["OC"], v["P3"]))
                   or v["P3"] for v in cases("SC", "OC", "P3"))
    if name == "formal_law_without_bridge":
        return all(not (implies(v["D"], v["F"]) and v["D"]) or v["O"]
                   for v in cases("D", "F", "O"))
    if name == "necessary_condition_not_definition":
        return all(not implies(v["D"], v["R"] and v["O"])
                   or (v["D"] == (v["R"] and v["O"]))
                   for v in cases("D", "R", "O"))
    raise ValueError("unknown fixture")


def inspect(data):
    errors = []
    if data.get("schema_version") != "0.1" or data.get("unit_id") != "KG-P002" or data.get("obligation_id") != "R-B3":
        errors.append("unexpected dataset/schema")
    if (data.get("status") != "open" or data.get("independent_philosophy_review") != "not_passed"
            or data.get("primary_scope") != "AA 4:393-400" or data.get("primary_1785_facsimile") != "not_checked"):
        errors.append("scope, facsimile or acceptance boundary overstated")
    source = data.get("secondary_source", {})
    if (source.get("year") != 2012 or source.get("doi") != "10.1017/S1369415412000064"
            or not source.get("full_pdf", "").startswith("https://")
            or not {3, 4, 14}.issubset(set(source.get("page_images_checked", [])))
            or "not directly read" not in source.get("scope", "")):
        errors.append("second-hand references or 2012 page evidence not disclosed")
    passages = data.get("passages", [])
    ps = {x.get("id"): x for x in passages}
    if len(passages) != len(EXPECTED_PASSAGES) or set(ps) != set(EXPECTED_PASSAGES):
        errors.append("missing/duplicate typed premises")
    else:
        for key, origin in EXPECTED_PASSAGES.items():
            if ps[key].get("origin") != origin or not ps[key].get("primary_anchor") or not ps[key].get("status"):
                errors.append(f"{key}: provenance misclassified")
    stages = data.get("stages", [])
    ids = {x.get("id") for x in stages}
    if len(stages) != 4 or ids != set(EXPECTED_STAGES):
        errors.append("missing/duplicate syllogistic stages")
    else:
        for st in stages:
            prems, conclusion = EXPECTED_STAGES[st["id"]]
            if (st.get("premises") != prems or st.get("conclusion") != conclusion
                    or st.get("formally_valid_given_premises") is not True
                    or st.get("philosophically_proven") is not False):
                errors.append(f"{st['id']}: validity confused with independent proof")
    f = data.get("truth_fixtures", {})
    if set(f) != set(EXPECTED_FIXTURE_VALIDITY):
        errors.append("missing logical fixtures")
    else:
        for name, valid in EXPECTED_FIXTURE_VALIDITY.items():
            if f[name].get("expected_valid") is not valid or fixture_result(name) is not valid:
                errors.append(f"{name}: invalid stated truth result")
        c = f["independent_definition"].get("countervaluation", {})
        if (c.get("SC"), c.get("OC"), c.get("P3")) != (True, True, False):
            errors.append("definition bridge non-entailment witness invalid")
        c = f["formal_law_without_bridge"].get("countervaluation", {})
        if (c.get("D"), c.get("F"), c.get("O")) != (True, True, False):
            errors.append("formal law identification missing bridge witness invalid")
        c = f["necessary_condition_not_definition"].get("countervaluation", {})
        if (c.get("D"), c.get("R"), c.get("O")) != (False, True, True):
            errors.append("necessary conditions do not entail biconditional definition witness invalid")
    obligations = data.get("proof_obligations", [])
    if (len(obligations) != 5 or len({x.get("id") for x in obligations}) != 5
            or any(x.get("status") != "open" or not x.get("missing") for x in obligations)):
        errors.append("five substantive bridges incorrectly accepted")
    if data.get("scholarly_note27", {}).get("status") != "scope_note_not_independent_proof":
        errors.append("Schönecker note27 incorrectly treated as proof of Kahn's iff")
    bounds = data.get("interpretive_bounds", {})
    if (bounds.get("verdict") != "formal_validity_conditional_philosophical_bridges_open"
            or bounds.get("all_stages_accepted") is not False
            or bounds.get("may_auto_upgrade_R_B3") is not False
            or bounds.get("independent_review") != "not_checked"):
        errors.append("epistemic status improperly upgraded")
    return errors


def self_test(data):
    assert not inspect(data), inspect(data)
    attacks = [
        ("pretend accepted", lambda x: x.update(status="accepted")),
        ("first edition fabricated", lambda x: x.update(primary_1785_facsimile="checked")),
        ("pretend independent proof", lambda x: x["stages"][0].update(philosophically_proven=True)),
        ("scholar premise pretends Kant", lambda x: x["passages"][3].update(origin="Kant_explicit_third_proposition")),
        ("hide M1 definition", lambda x: x["passages"][6].update(origin="Kant_explicit_third_proposition")),
        ("definition witness reversed", lambda x: x["truth_fixtures"]["independent_definition"].update(expected_valid=True)),
        ("omit typing obligation", lambda x: x["proof_obligations"].pop()),
        ("corrupt note 27", lambda x: x["scholarly_note27"].update(status="proof_passed")),
        ("falsify biconditional", lambda x: x["truth_fixtures"]["necessary_condition_not_definition"].update(expected_valid=True)),
    ]
    for name, attack in attacks:
        bad = copy.deepcopy(data)
        attack(bad)
        assert inspect(bad), f"negative fixture wrongly accepted: {name}"
    return len(attacks)


if __name__ == "__main__":
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    faults = inspect(data)
    if faults:
        for fault in faults:
            print("FAIL:", fault, file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 4 stages / 7 logical fixtures / 5 substantive bridges remain OPEN")
    if "--self-test" in sys.argv:
        print("PASS: negative fixtures rejected:", self_test(data))
