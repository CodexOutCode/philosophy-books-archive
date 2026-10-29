#!/usr/bin/env python3
"""Offline, stdlib-only guard for rescue duty classification and 2026 sources.
This validates data claims and propositional entailments, NOT Kant's arguments.
It does not call GitHub Actions, CI, or remote services.
Run in repository checkout: python books/kant-groundwork-1785/05-audit/validate_rescue_structural_2026.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
INPUT=HERE.parent/"03-comparisons"/"RESCUE-STRUCTURAL-DUTY-CLASSIFICATION-2026.json"
spec=importlib.util.spec_from_file_location("ful_struct_parser", HERE/"validate_ful_joint_willing.py")
parser=importlib.util.module_from_spec(spec)
spec.loader.exec_module(parser)
EXPECTED={f"NS{i}":(i in {2,4,10}) for i in range(1,19)}
SOURCES={"NEFSKY_TENENBAUM_2026","HOPE_2026","WALLA_2015","DUINDAM_2025",
         "JOHNSON_2010","KANT_AA4","KANT_AA6_230","KANT_AA6_239","KANT_AA6_395"}
GUARDS={"no_GitHub_Actions_or_CI","no_Fifth_pass_or_pilot_denominator_change",
"no_1785_or_1786_V008_image_fiction","no_Kant_1797_as_1785_original",
"no_Nefsky_general_theory_as_Kant_literal","no_Hope_final_publisher_PDF_read_claim",
"no_Walla_fulltext_claim","no_Duindam_fulltext_claim","no_Johnson_fulltext_claim",
"no_equating_structural_and_Kant_perfect","no_automatic_claim_from_token",
"no_automatic_coercion_from_claim","no_outcome_as_moral_worth",
"no_independent_philosophy_success"}

def free_names(ast):
    if ast[0]=="var":return {ast[1]}
    if ast[0]=="not":return free_names(ast[1])
    return free_names(ast[1])|free_names(ast[2])

def test_fixture(item):
    try:
        premises=[parser.parse(s) for s in item["premises"]]
        result=parser.parse(item["conclusion"])
        variables=sorted(set().union(*(free_names(p) for p in premises+[result])))
        witnesses=[]
        for values in itertools.product((False,True),repeat=len(variables)):
            v=dict(zip(variables,values))
            if all(parser.evaluate(p,v) for p in premises) and not parser.evaluate(result,v):
                witnesses.append(v)
        errors=[]
        valid=not witnesses
        if item.get("expected_entails") is not valid:
            errors.append("incorrect truth-table label")
        if valid:
            if item.get("warning")!="valid formal inference ONLY under supplied additional premise; philosophy not proved":
                errors.append("valid proof premise misrepresented as objective ethical validity")
        else:
            counter=item.get("countervaluation")
            if not isinstance(counter,dict) or set(counter)!=set(variables):
                errors.append("countervaluation missing or not exact variable set")
            elif not (all(parser.evaluate(p,counter) for p in premises)
                      and not parser.evaluate(result,counter)):
                errors.append("countervaluation does not satisfy premises and refute conclusion")
        return errors
    except (TypeError,ValueError,IndexError,KeyError) as e:
        return ["invalid formula: "+str(e)]

def inspect(d):
    errors=[]
    versions=d.get("historical_versions",{})
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
        or d.get("scope")!="AA4:393-400_main_AA4:424_and_AA6:230_239_395_context"
        or d.get("status")!="context_only_OPEN_no_independent_philosophy_acceptance"
        or d.get("main_1785_anchor")!="AA4:398.08-27"
        or versions.get("AA4_1785_edition_image_checked") is not False
        or versions.get("V008_first_edition_D3") is not False
        or versions.get("V008_second_edition_print80_D3") is not False
        or versions.get("AA6_context_year")!=1797):
        errors.append("original source, range or acceptance level falsely changed")
    source=d.get("sources",[])
    by={x.get("id"):x for x in source}
    if len(source)!=9 or set(by)!=SOURCES:
        errors.append("missing/duplicated independent-source records")
    else:
        if (by["NEFSKY_TENENBAUM_2026"].get("reading_tier")!="Springer_open_full_HTML_sections_1_through_7_NOT_PDF"
            or by["NEFSKY_TENENBAUM_2026"].get("kant_literal_1785_claim") is not False
            or by["NEFSKY_TENENBAUM_2026"].get("doi")!="10.1007/s11098-026-02566-2"):
            errors.append("modern structural theory falsely treated as Kant or PDF")
        if "not_final_typeset" not in by["HOPE_2026"].get("reading_tier",""):
            errors.append("Hope accepted manuscript called final publisher PDF")
        if (by["WALLA_2015"].get("reading_tier")!="Springer_official_abstract_and_notes_ONLY_subscription_fulltext"
            or "search_index" not in by["DUINDAM_2025"].get("reading_tier","")
            or by["JOHNSON_2010"].get("reading_tier")!="Cambridge_chapter_summary_and_introduction_ONLY"):
            errors.append("abstract/index promoted to full academic paper")
        if (by["KANT_AA4"].get("year")!=1785
            or any(by[k].get("year")!=1797 for k in ("KANT_AA6_230","KANT_AA6_239","KANT_AA6_395"))):
            errors.append("1797 Kant transferred to 1785 original")
    types=d.get("notation",{})
    required={"PIV","TOKEN","CASE_NORM","PERFECT_KANT","STRUCT_NORM","PERFECT_STRUCT",
     "CLAIM","COERCE","PATTERN","SKIP","LAT_NORM","ACT","GOOD","WORTH","ALT",
     "SAFE","CAN","FAR","NEAR","NEED"}
    if set(types)!=required or "distinct" not in types["PERFECT_STRUCT"]:
        errors.append("modern/Kant duty types conflated")
    pairs=d.get("paired_case_constraints",{})
    scenarios=pairs.get("pairs",[])
    if (len(scenarios)!=2 or {x.get("id") for x in scenarios}!={"POND","CRITICAL_MEDICATION"}
        or {x.get("distance") for x in scenarios}!={"near","far"}
        or {x.get("intended_impact") for x in scenarios}!={"life_saved"}
        or any(x.get("claim_status")!="OPEN" for x in scenarios)
        or pairs.get("shared_inputs",{}).get("counterfactual_effect")!="one additional timely life saved if action, no substitute"
        or len(pairs.get("independence_issues",[]))!=3):
        errors.append("near/far comparison changed, outcome falsely inferred, or assumptions hidden")
    cases=d.get("hard_cases",[])
    if len(cases)!=5 or len({x.get("id") for x in cases})!=5:
        errors.append("pivotality counterexamples absent")
    logic=d.get("logic_fixtures",[])
    byid={x.get("id"):x for x in logic}
    if len(logic)!=18 or set(byid)!=set(EXPECTED):
        errors.append("18 independent formal cases incomplete")
    else:
        for id,expected in EXPECTED.items():
            case=byid[id]
            if case.get("expected_entails") is not expected:
                errors.append(id+" expected flag altered")
            errors.extend(id+": "+error for error in test_fixture(case))
    bridges=d.get("unresolved_bridges",[])
    if len(bridges)!=8 or len({x.get("id") for x in bridges})!=8 or any(
            x.get("status")!="OPEN" for x in bridges):
        errors.append("source/philosophy G2 bridge unjustifiably marked complete")
    guard=d.get("guards",{})
    if set(guard)!=GUARDS or any(guard[x] is not True for x in GUARDS):
        errors.append("no-CI, source honesty, taxonomy restrictions not retained")
    return errors

def mutation_test(data):
    assert not inspect(data), inspect(data)
    mutations=[
      ("claim 1785 imaged",lambda x:x["historical_versions"].update(AA4_1785_edition_image_checked=True)),
      ("upgrade G2",lambda x:x.update(status="accepted")),
      ("turn 1797 into 1785",lambda x:x["sources"][6].update(year=1785)),
      ("pretend Nefsky Kant literal",lambda x:x["sources"][0].update(kant_literal_1785_claim=True)),
      ("pretend Hope typeset PDF",lambda x:x["sources"][1].update(reading_tier="published_pdf_full")),
      ("pretend Walla full read",lambda x:x["sources"][2].update(reading_tier="fulltext")),
      ("pretend Duindam full read",lambda x:x["sources"][3].update(reading_tier="fulltext")),
      ("pretend Johnson full read",lambda x:x["sources"][4].update(reading_tier="fulltext")),
      ("erase right/virtue separation",lambda x:x["notation"].pop("COERCE")),
      ("conflate Kant taxonomy",lambda x:x["notation"].update(PERFECT_STRUCT="PERFECT_KANT")),
      ("falsify near/far equal impact",lambda x:x["paired_case_constraints"]["pairs"][1].update(intended_impact="no_effect")),
      ("hide shared no substitute",lambda x:x["paired_case_constraints"]["shared_inputs"].update(counterfactual_effect="uncertain")),
      ("swap negative to valid",lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
      ("erase countervaluation",lambda x:x["logic_fixtures"][2].pop("countervaluation")),
      ("corrupt countervaluation",lambda x:x["logic_fixtures"][5].update(countervaluation={"TOKEN":True,"CLAIM":True})),
      ("hide philosophical conditional",lambda x:x["logic_fixtures"][1].pop("warning")),
      ("close normative bridge",lambda x:x["unresolved_bridges"][0].update(status="accepted")),
      ("enable Actions",lambda x:x["guards"].update(no_GitHub_Actions_or_CI=False)),
    ]
    for name,modify in mutations:
        wrong=copy.deepcopy(data)
        modify(wrong)
        assert inspect(wrong),"mutation escaped: "+name
    return len(mutations)

if __name__=="__main__":
    data=json.loads(INPUT.read_text(encoding="utf-8"))
    problems=inspect(data)
    if problems:
        for problem in problems:print("FAIL:",problem,file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 18 formula cases, 15 actual countermodels, 9 graded sources, 8 OPEN normative bridges")
    if "--self-test" in sys.argv:
        print("PASS: false research status/source mutations rejected:",mutation_test(data))
