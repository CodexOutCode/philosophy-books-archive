#!/usr/bin/env python3
"""Offline joint-ought / individual-reason stress-test, stdlib only.
Runs only in a local checkout; no GitHub Actions/CI, network, moral proof.
python books/kant-groundwork-1785/05-audit/validate_collective_rescue_transmission.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
MODEL=HERE.parent/"03-comparisons"/"COLLECTIVE-RESCUE-JOINT-OUGHT-INDIVIDUAL-REASONS-2026.json"
spec=importlib.util.spec_from_file_location("ful_joint_parser",HERE/"validate_ful_joint_willing.py")
parser=importlib.util.module_from_spec(spec)
spec.loader.exec_module(parser)
VALID={"JT5","JT15"}
FIXTURE_IDS={f"JT{i}" for i in range(1,17)}
IDS={"MELLOR2025","ASKER2023","NEFSKY2017","BYRNE2025","KANT_AA398","KANT_AA6_390"}
WORLD_IDS={"SURGERY_BOTH","SURGERY_SLICE_ONLY","SURGERY_PATCH_ONLY","SURGERY_NEITHER",
           "REMOTE_DONOR_MEDIC","REMOTE_DONOR_NO_MEDIC","REMOTE_MEDIC_NO_DONOR","REMOTE_NEITHER"}
TERM_IDS={"JOINT_OUGHT","PART_ASSIGNED","IND_REASON","IND_OUGHT","RELIABLE","IND_NORM",
          "ACT","GROUP_GOOD","NO_DIFF","HELP_POSSIBLE","WEIGHTY","GROUP_EXPECTED",
          "ACTUAL_DELTA","MORAL_WORTH","PART_HARM","JOINT_DELIB","AGREED","NO_SAVE_IDENTIFIED"}
GUARDS={"no_fifth_pass_or_pilot_expansion","no_1785_original_or_V008_both_D3_claim",
        "no_1797_as_1785_witness","no_Nefsky2017_original_fulltext_claim",
        "no_Asker_Mellor_pdf_visual_claim","no_group_duty_automatic_member_duty",
        "no_group_duty_automatic_pro_tanto_reason",
        "no_joint_rescue_alone_when_partner_unreliable","no_real_patient_or_charity_data",
        "no_independent_G2_authority_acceptance","no_CI_or_Actions"}

def vars_in(t):
    if t[0]=="var":return {t[1]}
    if t[0]=="not":return vars_in(t[1])
    return vars_in(t[1])|vars_in(t[2])

def logical_errors(f):
    errors=[]
    try:
        ps=[parser.parse(s) for s in f["premises"]]
        q=parser.parse(f["conclusion"])
        keys=sorted(set().union(*(vars_in(x) for x in ps+[q])))
        vals=[]
        for bits in itertools.product((False,True),repeat=len(keys)):
            env=dict(zip(keys,bits))
            if all(parser.evaluate(p,env) for p in ps) and not parser.evaluate(q,env):
                vals.append(env)
        if f.get("expected_entails") is not (len(vals)==0):
            errors.append("invalid truth-table expectation")
        if vals:
            w=f.get("countervaluation")
            if not isinstance(w,dict) or set(w)!=set(keys):
                errors.append("witness absent/incomplete or variable mismatch")
            elif not (all(parser.evaluate(p,w) for p in ps) and not parser.evaluate(q,w)):
                errors.append("not true-premise false-conclusion witness")
        elif f.get("warning")!="Formal entailment only WITH additional IND_NORM premise; not philosophical proof":
            errors.append("formal conditional disguised as philosophical validation")
    except (KeyError,TypeError,ValueError,IndexError) as e:
        errors.append("formula error "+str(e))
    return errors

def inspect(d):
    issues=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
        or d.get("status")!="context_only_OPEN_no_independent_philosophy_pass"
        or d.get("primary_scope")!="AA 4:393-400"
        or d.get("later_context_1797")!=["AA6:230","AA6:390"]):
        issues.append("Kant primary scope or philosophical acceptance changed")
    sources=d.get("sources",[])
    src={x.get("id"):x for x in sources}
    if len(sources)!=6 or set(src)!=IDS:
        issues.append("six source records incorrect")
    else:
        if (src["MELLOR2025"].get("tier")!="Wiley_publisher_open_full_HTML_sections_1_7_not_PDF"
            or src["ASKER2023"].get("tier")!="Springer_publisher_open_full_HTML_sections_1_8_not_PDF"
            or src["NEFSKY2017"].get("tier")!="Springer_official_abstract_ONLY_and_secondary_excerpt_in_Asker2023"
            or src["KANT_AA398"].get("year")!=1785
            or src["KANT_AA6_390"].get("year")!=1797):
            issues.append("reading tiers or 1785/1797 separation distorted")
    if set(d.get("terms",{}))!=TERM_IDS:
        issues.append("joint-ought/member-reason/source terms conflated")
    worlds=d.get("coordination_worlds",[])
    by={x.get("id"):x for x in worlds}
    if len(worlds)!=8 or set(by)!=WORLD_IDS:
        issues.append("missing/duplicated 8 thought-worlds")
    else:
        if any(x.get("experiment_only") is not True for x in worlds):
            issues.append("thought-world wrongly marked actual medical experiment")
        for id in WORLD_IDS:
            item=by[id]
            both=item["actor_part"] and item["other_part"]
            if item.get("patient_survives") is not both:
                issues.append(id+" independent coordinated success falsified")
        for id in ("SURGERY_SLICE_ONLY","SURGERY_PATCH_ONLY"):
            if by[id].get("additional_agonizing_harm") is not True:
                issues.append("source says either unilateral surgery part adds agony")
        for id in ("SURGERY_BOTH","SURGERY_NEITHER","REMOTE_DONOR_MEDIC",
                   "REMOTE_DONOR_NO_MEDIC","REMOTE_MEDIC_NO_DONOR","REMOTE_NEITHER"):
            if by[id].get("additional_agonizing_harm") is not False:
                issues.append("source unsupported harm invented")
        if any(x.get("group_plan_beneficial") is not True for x in worlds):
            issues.append("jointly beneficial plan hypothetical lost")
    fs=d.get("logic_fixtures",[])
    byid={x.get("id"):x for x in fs}
    if len(fs)!=16 or set(byid)!=FIXTURE_IDS:
        issues.append("16 unique formal fixtures missing")
    else:
        for id,fx in byid.items():
            if fx.get("expected_entails") is not (id in VALID):
                issues.append(id+": expected validity flag changed")
            issues.extend(id+": "+error for error in logical_errors(fx))
    bridges=d.get("open_bridges",[])
    if len(bridges)!=8 or len({x.get("id") for x in bridges})!=8 or any(
        x.get("status")!="OPEN" for x in bridges):
        issues.append("8 normative questions falsely passed or deleted")
    guards=d.get("anti_overclaim",{})
    if set(guards)!=GUARDS or any(guards[k] is not True for k in GUARDS):
        issues.append("source, witness, no-CI or ethics status guard lost")
    return issues

def attacks(original):
    assert not inspect(original),inspect(original)
    tests=[
    ("fake 1785 as 1797",lambda x:x["sources"][5].update(year=1785)),
    ("claim original Nefsky2017 full text",lambda x:x["sources"][2].update(tier="full_text")),
    ("fake Mellor PDF image",lambda x:x["sources"][0].update(tier="PDF_visual_full")),
    ("accept G2",lambda x:x.update(status="independently_accepted")),
    ("expand pilot",lambda x:x.update(primary_scope="AA4:393-430")),
    ("unilateral surgery falsely safe",lambda x:x["coordination_worlds"][1].update(additional_agonizing_harm=False)),
    ("unilateral patch falsely safe",lambda x:x["coordination_worlds"][2].update(additional_agonizing_harm=False)),
    ("medic missing but rescue succeeds",lambda x:x["coordination_worlds"][5].update(patient_survives=True)),
    ("no donor but medic succeeds",lambda x:x["coordination_worlds"][6].update(patient_survives=True)),
    ("invent real hospital",lambda x:x["coordination_worlds"][0].update(experiment_only=False)),
    ("flip non-entailment",lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
    ("erase non-entailment witness",lambda x:x["logic_fixtures"][1].pop("countervaluation")),
    ("countervaluation no longer refutes",lambda x:x["logic_fixtures"][6].update(countervaluation={"IND_REASON":True,"IND_OUGHT":True})),
    ("conceal premise bridge",lambda x:x["logic_fixtures"][4].pop("warning")),
    ("close group ought proof",lambda x:x["open_bridges"][0].update(status="accepted")),
    ("enable Actions",lambda x:x["anti_overclaim"].update(no_CI_or_Actions=False))
    ]
    for name,mutation in tests:
        wrong=copy.deepcopy(original);mutation(wrong)
        assert inspect(wrong), "bad state escaped: "+name
    return len(tests)

if __name__=="__main__":
    d=json.loads(MODEL.read_text(encoding="utf-8"))
    errs=inspect(d)
    if errs:
        for x in errs:print("FAIL:",x,file=sys.stderr)
        sys.exit(1)
    print("PASS: eight 2x2 coordinated worlds, 16 Boolean fixtures, 14 countervaluations, 8 normative questions OPEN")
    if "--self-test" in sys.argv:
        print("PASS: false-claim mutations rejected:",attacks(d))
