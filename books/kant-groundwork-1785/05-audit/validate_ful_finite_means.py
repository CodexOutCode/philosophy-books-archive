#!/usr/bin/env python3
"""Stdlib-only offline cross-scope review. Requires repository checkout, no CI.
Reuses the existing FUL expression parser; evaluates actual model fixture formulas
rather than trusting literal booleans or unverified semantic assertions.

python books/kant-groundwork-1785/05-audit/validate_ful_finite_means.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
MODEL=HERE.parent/"03-comparisons"/"FUL-FINITE-MEANS-QUANTIFIER-NORMATIVITY.json"
EXPR=HERE/"validate_ful_joint_willing.py"
spec=importlib.util.spec_from_file_location("ful_joint_logic",EXPR)
logic=importlib.util.module_from_spec(spec)
spec.loader.exec_module(logic)
EXPECTED={**{f"FM{x}":False for x in (1,2,4,5,6,7,8,10,11,12,14)},
          **{f"FM{x}":True for x in (3,9,13)}}
SOURCE_TIER={
 "KLEINGELD2023":"open_access_full_publisher_HTML_sections_2_3_3_2",
 "WALSCHOTS2023":"open_access_full_publisher_HTML_section_4",
 "TIMMONS2023":"official_publisher_abstract_only_subscription_full_article",
 "KANT_AA":"AA4_German_digital_transcription_not_1785_facsimile"
}
def vars_in_ast(ast):
    if ast[0]=="var":return {ast[1]}
    if ast[0]=="not":return vars_in_ast(ast[1])
    return vars_in_ast(ast[1])|vars_in_ast(ast[2])

def analyze_fixture(f):
    premises=[logic.parse(x) for x in f["premises"]]
    conclusion=logic.parse(f["conclusion"])
    names=sorted(set().union(*(vars_in_ast(x) for x in premises+[conclusion])))
    expected=f["expected_entails"]
    if not isinstance(expected,bool):
        return ["nonboolean expected_entails"]
    counterexamples=[]
    for vals in itertools.product((False,True),repeat=len(names)):
        env=dict(zip(names,vals))
        if all(logic.evaluate(p,env) for p in premises) and not logic.evaluate(conclusion,env):
            counterexamples.append(env)
    errors=[]
    if (len(counterexamples)==0)!=expected:
        errors.append("truth-table validity incorrectly labelled")
    if not expected:
        witness=f.get("witness")
        if not isinstance(witness,dict) or set(witness)!=set(names):
            errors.append("witness absent/incomplete or outside free variables")
        elif not (all(logic.evaluate(p,witness) for p in premises)
                  and not logic.evaluate(conclusion,witness)):
            errors.append("witness does not actually refute argument")
    elif f.get("warning")!="only conditionally valid; no philosophical bridge certified":
        errors.append("successful formal entailment silently reported as moral validity")
    return errors

def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
            or d.get("status")!="open_not_independently_accepted"
            or d.get("primary_scope")!="AA 4:393-400"
            or d.get("scope")!="cross_scope_AA4:414-420_423_Kleingeld2023"
            or d.get("first_edition_imaged") is not False
            or d.get("V008_1785_D3") is not False
            or d.get("V008_1786_D3") is not False):
        errors.append("scope/original-version evidence upgraded without image")
    src=d.get("sources",[])
    by={s.get("id"):s for s in src}
    if len(src)!=4 or set(by)!=set(SOURCE_TIER) or any(
            by[k].get("tier")!=v for k,v in SOURCE_TIER.items() if k in by):
        errors.append("scholar/Kant source tier hallucinated")
    aa=d.get("aa_text",[])
    if len(aa)!=8 or {x.get("id") for x in aa}!={"AA414","AA415","AA416","AA417","AA418","AA419","AA420","AA423"}:
        errors.append("primary text anchors missing")
    terms=d.get("typed_terms",{})
    if set(terms)!={"E","K","D","R","W","ACT","FUT","GEN","NOHELP","CON","J","HAPP","G2","O"}:
        errors.append("finite means/formal validity types changed")
    q=d.get("premises_and_quantifiers",[])
    if len(q)!=4 or {x.get("id") for x in q}!={"Q1","Q2","Q3","Q4"} or not any(
            x.get("status")=="explicitly_rejected_overstrong_reading" for x in q):
        errors.append("overstrong all-future-specific-means reading accepted")
    ex=d.get("cases",[])
    if len(ex)!=3 or {x.get("id") for x in ex}!={"FALSE_PROMISE","UNDEVELOPED_TALENTS","NO_ASSISTANCE"} or any(
            x.get("status")!="interpretive_not_formal_verdict" or not x.get("premise_required")
            for x in ex):
        errors.append("empirical cases treated as unconditional theorem")
    fixtures=d.get("logic_fixtures",[])
    by_id={x.get("id"):x for x in fixtures}
    if len(fixtures)!=14 or set(by_id)!=set(EXPECTED):
        errors.append("missing or duplicated logic fixture")
    else:
        for k,v in EXPECTED.items():
            item=by_id[k]
            if item.get("expected_entails") is not v:
                errors.append("expected flag changed "+k)
            errors.extend(k+": "+x for x in analyze_fixture(item))
    bridges=d.get("unresolved_bridges",[])
    if len(bridges)!=6 or len({x.get("id") for x in bridges})!=6 or any(
            x.get("status")!="open" for x in bridges):
        errors.append("necessary-means to categorical bridge closed without warrant")
    guard=d.get("anti_overclaim",{})
    required=("no_new_proof_pass","no_pilot_scope_expansion","no_1785_facsimile_claim",
              "no_V008_D3_upgrade","no_specific_future_means_as_Kleingeld_claim",
              "no_analytic_means_as_moral_law_proof","no_actual_obedience_from_willing",
              "no_Timmons_full_text_claim","no_G2_independent_acceptance","no_CI_Actions")
    if set(guard)!=set(required) or any(guard[k] is not True for k in required):
        errors.append("evidence-level and no-CI guards lost")
    return errors

def self_test(d):
    assert not inspect(d),inspect(d)
    attacks=[
      ("falsify first edition",lambda x:x.update(first_edition_imaged=True)),
      ("falsify 1785 V008",lambda x:x.update(V008_1785_D3=True)),
      ("falsify 1786 V008",lambda x:x.update(V008_1786_D3=True)),
      ("pretend Timmons fulltext",lambda x:x["sources"][2].update(tier="publisher_full_HTML")),
      ("Kleingeld all specific means",lambda x:x["premises_and_quantifiers"][2].update(status="valid_Kleingeld_claim")),
      ("flip entailment",lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
      ("corrupt counterexample",lambda x:x["logic_fixtures"][0].update(witness={"E":True,"W":True})),
      ("omit counterexample",lambda x:x["logic_fixtures"][1].pop("witness")),
      ("remove bridge warning",lambda x:x["logic_fixtures"][2].pop("warning")),
      ("mark social premise as theorem",lambda x:x["cases"][2].update(status="objective_truth_proven")),
      ("promote G2",lambda x:x["unresolved_bridges"][5].update(status="accepted")),
      ("enable GitHub CI",lambda x:x["anti_overclaim"].update(no_CI_Actions=False)),
      ("expand pilot",lambda x:x.update(primary_scope="AA 4:393-423")),
      ("delete uncertainty",lambda x:x["anti_overclaim"].update(no_analytic_means_as_moral_law_proof=False))
    ]
    for name,attack in attacks:
        wrong=copy.deepcopy(d);attack(wrong)
        assert inspect(wrong),"invalid mutation slipped past guard: "+name
    return len(attacks)

if __name__=="__main__":
    d=json.loads(MODEL.read_text(encoding="utf-8"))
    errors=inspect(d)
    if errors:
        for e in errors:print("FAIL:",e,file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 14 actual Boolean formula truth tables, 11 witnesses, 4 graded sources, 6 OPEN bridges")
    if "--self-test" in sys.argv:
        print("PASS: deliberate false claims rejected:",self_test(d))
