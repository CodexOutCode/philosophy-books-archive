#!/usr/bin/env python3
"""Offline scenario and logic audit: causal pivotality != rescue role != moral authority.
Consumes actual checked-in JSON in a local checkout. No CI/Actions, no network.
  python books/kant-groundwork-1785/05-audit/validate_pond_donation_counterfactual.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
MODEL=HERE.parent/"03-comparisons"/"POND-DONATION-COUNTERFACTUAL-ROLE-2026.json"
spec=importlib.util.spec_from_file_location("ful_parser_for_pond",HERE/"validate_ful_joint_willing.py")
logic=importlib.util.module_from_spec(spec)
spec.loader.exec_module(logic)
EXPECTED={f"PD{i}": i in {8,11} for i in range(1,19)}
SOURCES={"BYRNE2025","NEFSKY_TENENBAUM2026","POND_ANALOGY_WP2024",
         "POND_ANALOGY_CHAPTER","UNRULY_RESCUE2025","KANT_AA398","KANT_AA430","KANT_AA6_230"}
SCENARIOS={"POND_DIRECT","EARMARKED_REMOTE_B","POOLED_FUND",
           "HELICOPTER_FUEL","EXPERT_ALREADY_RESCUES","STOP_BEFORE_HARM"}
GUARDS={"no_new_review_pass","no_main_pilot_scope_expansion",
"no_original_1785_or_V008_D3_claim","no_1797_original_as_1785",
"no_Byrne_MIT_PDF_claim","no_working_paper_or_chapter_fulltext_claim",
"no_false_independent_same_authors","no_group_expectation_as_actual_lives",
"no_real_world_charity_effectiveness_measurement",
"no_automatic_pivotality_as_moral_authority","no_individual_right_from_aid",
"no_moral_worth_from_success","no_GitHub_Actions_CI",
"no_independent_philosophical_acceptance"}

def names(ast):
    if ast[0]=="var":return {ast[1]}
    if ast[0]=="not":return names(ast[1])
    return names(ast[1])|names(ast[2])

def inspect_fixture(f):
    try:
        ps=[logic.parse(x) for x in f["premises"]]
        q=logic.parse(f["conclusion"])
        keys=sorted(set().union(*(names(a) for a in ps+[q])))
        counter=[]
        for bits in itertools.product((False,True),repeat=len(keys)):
            v=dict(zip(keys,bits))
            if all(logic.evaluate(p,v) for p in ps) and not logic.evaluate(q,v):
                counter.append(v)
        errors=[]
        if f.get("expected_entails") is not (not counter):
            errors.append("incorrect actual Boolean entailment")
        if counter:
            w=f.get("countervaluation")
            if not isinstance(w,dict) or set(w)!=set(keys):
                errors.append("missing or incomplete exact-variable countermodel")
            elif not (all(logic.evaluate(p,w) for p in ps)
                      and not logic.evaluate(q,w)):
                errors.append("not a real true-premise/false-conclusion witness")
        elif f.get("conditional_inference_not_independent_ethics_proof") is not True:
            errors.append("formal validity misreported as philosophical authority")
        return errors
    except (TypeError, ValueError, IndexError, KeyError) as e:
        return ["malformed expression: "+str(e)]

def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
            or d.get("status")!="research_open_not_independently_accepted"
            or d.get("primary_scope")!="AA 4:393-400"
            or d.get("cross_scope")!=["AA4:423","AA4:430","AA6:230 (1797)"]):
        errors.append("unverified Kant scope / independent acceptance promoted")
    sources=d.get("source_records",[])
    by={x.get("id"):x for x in sources}
    if len(sources)!=8 or set(by)!=SOURCES:
        errors.append("eight unique source tiers not preserved")
    else:
        if ("Wiley_publisher_full_HTML" not in by["BYRNE2025"].get("reading_tier","")
                or "not_PDF" not in by["BYRNE2025"].get("reading_tier","")
                or "429" not in by["BYRNE2025"].get("warning","")):
            errors.append("Byrne MIT final PDF download claim false")
        if ("sections_1_8" not in by["NEFSKY_TENENBAUM2026"].get("reading_tier","")
                or not any("outside" in str(c) for c in by["NEFSKY_TENENBAUM2026"].get("claims",[]))):
            errors.append("Nefsky2026 abstract source status or explicit caveat lost")
        for k in ("POND_ANALOGY_WP2024","POND_ANALOGY_CHAPTER","UNRULY_RESCUE2025"):
            if any(word in by[k].get("reading_tier","") for word in ("full_read","PDF_visual_read")):
                errors.append("separate same-author paper falsely marked fully read")
        if (by["KANT_AA398"].get("year")!=1785 or by["KANT_AA430"].get("year")!=1785
                or by["KANT_AA6_230"].get("year")!=1797):
            errors.append("1797 context passed off as 1785 original")
    terms=d.get("types",{})
    if set(terms)!={"ACTUAL","SAVE","EXPECTED","FAR","NEAR","JOINT","DIRECT","INDIRECT",
      "WITHOUT_DEAD","WITH_ALIVE","TARGET","NO_SUB","ON_TIME","NORM","MUST",
      "RIGHT","COERCE","KANT_PERFECT","WORTH","POOLED","DUTY_ANY",
      "NONHARM","DUTY_TOKEN"}:
        errors.append("causal-role/ethical categories conflated")
    worlds=d.get("worlds",[])
    w={x.get("id"):x for x in worlds}
    if len(worlds)!=6 or set(w)!=SCENARIOS or any(
        x.get("status")!="stipulated_thought_experiment" for x in worlds):
        errors.append("missing/duplicate scenario, or hypothetical turned real")
    else:
        def delta(x):
            a,b=x["with_actor"],x["without_actor"]
            return a["total_survivors"]-b["total_survivors"]
        for name in ("POND_DIRECT","EARMARKED_REMOTE_B","HELICOPTER_FUEL","STOP_BEFORE_HARM"):
            if (delta(w[name])!=1 or w[name]["with_actor"]["patient_alive"] is not True
                    or w[name]["without_actor"]["patient_alive"] is not False):
                errors.append(name+" crucial stipulated causal dependency missing")
        for name in ("POOLED_FUND","EXPERT_ALREADY_RESCUES"):
            if delta(w[name])!=0:
                errors.append(name+" was falsely assigned an actual extra life")
        if (w["EARMARKED_REMOTE_B"]["distance"]!="far" or w["EARMARKED_REMOTE_B"]["target_identified"] is not True or not w["EARMARKED_REMOTE_B"]["cooperates_with_rescuer"]
                or w["EARMARKED_REMOTE_B"]["substitute_available"] is not False
                or w["POND_DIRECT"]["distance"]!="near"
                or not w["POOLED_FUND"]["pooled"]
                or w["POOLED_FUND"]["target_identified"]
                or w["POOLED_FUND"]["expected_group_gain"]!="positive_possibility_no_numeric_estimate"
                or w["STOP_BEFORE_HARM"]["actor_nonharm_against_self_threat"] is not True):
            errors.append("near/far, Byrne coordinated case or red-light attribution falsified")
        if any("not_estimated" not in x.get("expected_group_gain","")
               and x["id"]!="POOLED_FUND" for x in worlds):
            errors.append("empirical expected probabilities fabricated")
    f=d.get("logic_fixtures",[])
    ids={x.get("id"):x for x in f}
    if len(f)!=18 or set(ids)!=set(EXPECTED):
        errors.append("formal negative/conditional fixtures missing")
    else:
        for id,v in EXPECTED.items():
            if ids[id].get("expected_entails") is not v:
                errors.append(id+": expected validity flag altered")
            errors.extend(id+": "+x for x in inspect_fixture(ids[id]))
    bridge=d.get("open_bridges",[])
    if len(bridge)!=8 or len({x.get("id") for x in bridge})!=8 or any(
        x.get("status")!="OPEN" for x in bridge):
        errors.append("normative philosophical bridge invented as accepted")
    g=d.get("guards",{})
    if set(g)!=GUARDS or any(g[k] is not True for k in GUARDS):
        errors.append("version, independent philosophical review or no-CI guard lost")
    return errors

def self_test(model):
    assert not inspect(model),inspect(model)
    attacks=[
    ("philosophy accepted",lambda x:x.update(status="accepted")),
    ("pilot expanded",lambda x:x.update(primary_scope="AA4:393-430")),
    ("AA6 falsely 1785",lambda x:x["source_records"][7].update(year=1785)),
    ("Byrne PDF faked",lambda x:x["source_records"][0].update(reading_tier="MIT_scanned_PDF")),
    ("Nefsky caveat omitted",lambda x:x["source_records"][1]["claims"].pop()),
    ("workpaper fulltext faked",lambda x:x["source_records"][2].update(reading_tier="full_read")),
    ("targeted lost beneficiary",lambda x:x["worlds"][1].update(target_identified=False)),
    ("targeted loses pivotality",lambda x:x["worlds"][1]["without_actor"].update(total_survivors=1)),
    ("pooled gift claims life",lambda x:x["worlds"][2]["with_actor"].update(total_survivors=11)),
    ("pool claims certain patient",lambda x:x["worlds"][2].update(target_identified=True)),
    ("already rescued falsely pivotal",lambda x:x["worlds"][4]["without_actor"].update(total_survivors=0)),
    ("avoid harming labeled saving",lambda x:x["worlds"][5].update(actor_nonharm_against_self_threat=False)),
    ("validity flag false positive",lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
    ("wrong countervaluation",lambda x:x["logic_fixtures"][0].update(countervaluation={"ACTUAL":True,"SAVE":True})),
    ("conditional warning removed",lambda x:x["logic_fixtures"][7].pop("conditional_inference_not_independent_ethics_proof")),
    ("normative bridge closed",lambda x:x["open_bridges"][0].update(status="approved")),
    ("Actions allowed",lambda x:x["guards"].update(no_GitHub_Actions_CI=False)),
    ("real-world causal claim fabricated",lambda x:x["worlds"][0].update(status="observed_charity_result")),
    ]
    for name,attack in attacks:
        d=copy.deepcopy(model);attack(d)
        assert inspect(d),"bad claim undetected: "+name
    return len(attacks)

if __name__=="__main__":
    d=json.loads(MODEL.read_text(encoding="utf-8"))
    problems=inspect(d)
    if problems:
        for p in problems:print("FAIL:",p,file=sys.stderr)
        sys.exit(1)
    print("PASS: 6 causal thought-worlds; 18 logical fixtures, 16 witnesses, 8 graded source records; no CI.")
    if "--self-test" in sys.argv:
        print("PASS: rejected deliberate false claims:",self_test(d))
