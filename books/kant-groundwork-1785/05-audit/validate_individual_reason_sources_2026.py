#!/usr/bin/env python3
"""Offline test of Kant individual reasons: role != contract != practical duty != moral worth.
Stdlib only. This evaluates formulas and recorded evidence limits, not a proof of Kant.
Usage: python books/kant-groundwork-1785/05-audit/validate_individual_reason_sources_2026.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / "03-comparisons" / "INDIVIDUAL-REASONS-CONTRACT-VIRTUE-MORAL-WORTH-2026.json"
spec = importlib.util.spec_from_file_location("ful_reason_parser", HERE / "validate_ful_joint_willing.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
VALID = {"IR15", "IR16", "IR17"}
IDS = {f"IR{i}" for i in range(1, 21)}
SOURCES = {"KANT_AA4_393","KANT_AA4_398","KANT_AA4_400","KANT_AA6_220",
           "KANT_AA6_448","KANT_AA6_454","KANT_AA6_401",
           "KAHN_2026","MULLER_2022","MELLOR_2025"}
GUARDS = {"no_CI_or_GitHub_Actions","no_fifth_round","no_primary_pilot_expansion",
"no_1785_first_edition_or_V008_D3_upgrade","no_1797_as_1785_source",
"no_contract_by_role_alone","no_promise_by_group_ought_alone",
"no_group_transmission_by_definition","no_beneficiary_claim_from_virtue_alone",
"no_coercion_from_beneficiary_need","no_moral_worth_by_good_outcome",
"no_subjective_duty_judgment_as_guarantee",
"no_Kahn_first_proposition_as_author_numbered_text",
"no_full_pdf_claim_for_scholars","no_G2_independent_philosophy_acceptance"}

def free(ast):
    if ast[0] == "var": return {ast[1]}
    if ast[0] == "not": return free(ast[1])
    return free(ast[1]) | free(ast[2])

def logic_errors(f):
    errors = []
    try:
        ps = [engine.parse(s) for s in f["premises"]]
        q = engine.parse(f["conclusion"])
        keys = sorted(set().union(*(free(a) for a in ps + [q])))
        bad = []
        for bits in itertools.product((False, True), repeat=len(keys)):
            v = dict(zip(keys, bits))
            if all(engine.evaluate(x, v) for x in ps) and not engine.evaluate(q, v):
                bad.append(v)
        valid = not bad
        if f.get("expected_entails") is not valid:
            errors.append("expected validity differs from actual truth table")
        if bad:
            w = f.get("countervaluation")
            if not isinstance(w, dict) or set(w) != set(keys):
                errors.append("witness absent or not exact-variable set")
            elif not all(engine.evaluate(x, w) for x in ps) or engine.evaluate(q, w):
                errors.append("witness does not refute conclusion with premises true")
        elif f.get("warning") != "formal conditional ONLY; Kahn, promise, and individual ethics bridges not independently established":
            errors.append("formal conditional disguised as proved moral authority")
    except (TypeError, ValueError, KeyError, IndexError) as e:
        errors.append("invalid formal expression: " + str(e))
    return errors

def inspect(d):
    bad = []
    if (d.get("schema_version") != "0.1"
        or d.get("unit_id") != "KG-P002"
        or d.get("status") != "OPEN_method_and_coverage_not_independently_accepted"
        or d.get("primary_scope") != "AA 4:393-400"):
        bad.append("original pilot, philosophical acceptance or schema changed")
    h = d.get("historical_scope", {})
    if (h.get("first_Kant_year") != 1785 or h.get("later_Kant_year") != 1797
        or h.get("original_1785_image_verified") is not False
        or h.get("V008_1785_1786_print80_D3_verified") is not False
        or h.get("AA4_pilot_expanded") is not False
        or h.get("fifth_pass") is not False):
        bad.append("original source edition, V008 or new review pass falsely claimed")
    sources = d.get("sources", [])
    refs = {x.get("id"): x for x in sources}
    if len(sources) != 10 or set(refs) != SOURCES:
        bad.append("ten source identifiers missing or duplicate")
    else:
        for id in ["KANT_AA4_393","KANT_AA4_398","KANT_AA4_400"]:
            if refs[id].get("year") != 1785 or "not_1785_facsimile" not in refs[id].get("tier", ""):
                bad.append("AA4 original imaging incorrectly upgraded")
        for id in ["KANT_AA6_220","KANT_AA6_448","KANT_AA6_454","KANT_AA6_401"]:
            if refs[id].get("year") != 1797 or "1797" not in refs[id].get("tier", ""):
                bad.append("1797 late Kant text passed off as original GMS")
        if (refs["KAHN_2026"].get("year") != 2026
            or refs["KAHN_2026"].get("doi") != "10.1111/phin.70036"
            or refs["KAHN_2026"].get("tier") != "Wiley_open_publisher_full_HTML_sections_1_3_not_PDF"
            or refs["MULLER_2022"].get("tier") != "Springer_Palgrave_open_full_HTML_chapter_2_1_to_2_5_not_PDF"
            or refs["MELLOR_2025"].get("tier") != "Wiley_open_full_HTML_key_sections_1_5_7_not_PDF"):
            bad.append("real full HTML vs PDF evidence tier misrepresented")
    t = d.get("typed_terms", {})
    expected = {"GROUP","ROLE","CONTRACT","ASSURANCE","PROMISE_NORM","RELIABLE",
        "BENEFICENCE","IND_NORM","IND_DUTY","ACT","FROM_DUTY","BELIEVE_DUTY",
        "TRUE_DUTY","GOOD_OUTCOME","WORTH","VALUE_BRIDGE","GOOD_WILL",
        "G2_AUTHORITY","DIRECTED_CLAIM","LEGAL_COERCION","HARM"}
    if set(t) != expected:
        bad.append("law, role, virtue, judgment or worth type collapsed")
    cases = d.get("stress_cases", [])
    if (len(cases) != 5 or len({x.get("id") for x in cases}) != 5
        or any(x.get("kind") != "constructed_not_historical_verdict" for x in cases)):
        bad.append("five research scenarios missing or mislabeled as established rulings")
    cases_by_id = {x["id"]: x for x in cases}
    if len(cases) == 5:
        if (cases_by_id["UNCONSENTED_TASK"].get("contract") is not False
            or cases_by_id["CONFIRMED_FUNDING_PLUS_MEDIC"].get("other_reliable") is not True
            or cases_by_id["UNRELIABLE_MEDIC"].get("other_reliable") is not False):
            bad.append("role assignment, good coordination or unreliable partner distorted")
    fixtures = d.get("logic_fixtures", [])
    by = {x.get("id"): x for x in fixtures}
    if len(fixtures) != 20 or set(by) != IDS:
        bad.append("20 formula tests incomplete/duplicated")
    else:
        for k,f in by.items():
            if f.get("expected_entails") is not (k in VALID):
                bad.append(k + " original proof flag altered")
            bad.extend(k + ": " + x for x in logic_errors(f))
    bridges = d.get("unresolved_bridges", [])
    if (len(bridges) != 8 or len({x.get("id") for x in bridges}) != 8
        or any(x.get("status") != "OPEN" for x in bridges)):
        bad.append("philosophical judgment/motivation gap incorrectly closed")
    conscience = d.get("conscience_subreview_2024", {})
    cases = conscience.get("case_matrix", [])
    combos = {(x.get("objective_duty_conformity"),
               x.get("genuine_duty_motive"),
               x.get("genuine_conscientious_diligence")) for x in cases}
    if (conscience.get("status") != "OPEN_context_only"
        or len(cases) != 8 or len(combos) != 8
        or len({x.get("id") for x in cases}) != 8
        or not all(x.get("Kahn_2026_special_worth_if_accept_biconditional")
                   is (x.get("objective_duty_conformity") is True and x.get("genuine_duty_motive") is True)
                   and x.get("claim_of_blame_automatically_fixed_from_these_facts") is False
                   and x.get("ethical_interpretation_level") == "model_of_scholars_explicit_biconditional_not_independently_Kant_proven"
                   for x in cases)
        or "endnote 3" not in conscience.get("Kahn_2026", "")
        or "Cambridge full open HTML" not in conscience.get("Di_Giulio_2024", "")
        or "1793" not in conscience.get("context_texts", "")
        or "1797" not in conscience.get("context_texts", "")
        or conscience.get("guard_no_subjective_certainty_implies_objective_conformity") is not True
        or conscience.get("guard_no_blamelessness_implies_special_moral_worth") is not True
        or conscience.get("guard_no_lack_of_blame_implies_absence_of_harm") is not True
        or conscience.get("guard_not_all_duty_motives_morally_worthy_if_objectively_impermissible_under_Kahn") is not True
        or conscience.get("guard_no_Kahn_biconditional_as_independent_Kant_certainty") is not True
        or conscience.get("guard_no_Kant_1793_or_1797_as_1785_facsimile") is not True
        or conscience.get("guard_no_CI_Actions") is not True
        or conscience.get("independent_philosophy_acceptance") is not False):
        bad.append("conscience subreview missing or overstated: objective error, blame, or worth wrongly equated")
    guards = d.get("guards", {})
    if set(guards) != GUARDS or any(guards[g] is not True for g in GUARDS):
        bad.append("no CI/edition/stronger claim guard bypassed")
    return bad

def bad_mutations(original):
    assert not inspect(original), inspect(original)
    tests = [
        ("G2 falsely accepted", lambda a:a.update(status="accepted")),
        ("new fifth pass", lambda a:a["historical_scope"].update(fifth_pass=True)),
        ("fake V008", lambda a:a["historical_scope"].update(V008_1785_1786_print80_D3_verified=True)),
        ("1797 as 1785", lambda a:a["sources"][3].update(year=1785)),
        ("Kahn printed PDF invented", lambda a:a["sources"][7].update(tier="typeset_PDF")),
        ("Muller PDF invented", lambda a:a["sources"][8].update(tier="PDF_full")),
        ("group role falsely contract", lambda a:a["stress_cases"][1].update(contract=True)),
        ("reliable partner altered", lambda a:a["stress_cases"][2].update(other_reliable=False)),
        ("false validity", lambda a:a["logic_fixtures"][0].update(expected_entails=True)),
        ("countervaluation erased", lambda a:a["logic_fixtures"][1].pop("countervaluation")),
        ("countervaluation no longer works", lambda a:a["logic_fixtures"][2].update(countervaluation={"CONTRACT":True,"FROM_DUTY":True})),
        ("normativity warning missing", lambda a:a["logic_fixtures"][14].pop("warning")),
        ("close belief-duty error bridge", lambda a:a["unresolved_bridges"][5].update(status="accepted")),
        ("collapse worth and effect", lambda a:a["typed_terms"].pop("WORTH")),
        ("CI allowed", lambda a:a["guards"].update(no_CI_or_GitHub_Actions=False)),
        ("role-only waiver removed", lambda a:a["guards"].update(no_contract_by_role_alone=False)),
        ("delete 1785 Kant original source", lambda a:a["sources"].pop(0)),
        ("turn scenario into observed", lambda a:a["stress_cases"][0].update(kind="historical_fact")),
        ("erase conscience study", lambda a:a.pop("conscience_subreview_2024")),
        ("conscience says all motives valuable", lambda a:a["conscience_subreview_2024"]["case_matrix"][2].update(Kahn_2026_special_worth_if_accept_biconditional=True)),
        ("force guilt verdict from 3 variables", lambda a:a["conscience_subreview_2024"]["case_matrix"][0].update(claim_of_blame_automatically_fixed_from_these_facts=True)),
    ]
    for name, mutate in tests:
        d = copy.deepcopy(original); mutate(d)
        assert inspect(d), "invalid state escaped: " + name
    return len(tests)

if __name__ == "__main__":
    d = json.loads(MODEL.read_text(encoding="utf-8"))
    errs = inspect(d)
    if errs:
        for e in errs: print("FAIL:", e, file=sys.stderr)
        sys.exit(1)
    print("PASS: 20 Boolean fixtures, 17 countermodels, 10 source records, 8 open normative bridges; no CI")
    if "--self-test" in sys.argv:
        print("PASS: negative mutations rejected:", bad_mutations(d))
