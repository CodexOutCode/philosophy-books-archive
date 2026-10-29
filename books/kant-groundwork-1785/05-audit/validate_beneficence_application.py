#!/usr/bin/env python3
"""Offline checks of a cross-range Kant beneficence model, NOT philosophical
proof or endorsement of particular aid outcomes. Stdlib only; no Actions.
Usage: python books/kant-groundwork-1785/05-audit/validate_beneficence_application.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "03-comparisons" / "BENEFICENCE-RECIPROCITY-ADOPTION-APPLICATION.json"
S = importlib.util.spec_from_file_location("ful_expression_engine", BASE / "validate_ful_joint_willing.py")
ENGINE = importlib.util.module_from_spec(S)
S.loader.exec_module(ENGINE)

IDS = {f"BG{i}" for i in range(1,15)}
VALID = {"BG4","BG11"}
ORIGINS = {"KANT_GMS","KANT_MS","STICKER2024","STICKER_CORR","SAUNDERS_SLATER_STICKER2024"}

def free_vars(expr):
    op=expr[0]
    if op=="var":return {expr[1]}
    if op=="not":return free_vars(expr[1])
    return free_vars(expr[1])|free_vars(expr[2])

def check_formula(f):
    mistakes=[]
    try:
        formulas=[ENGINE.parse(x) for x in f["premises"]]
        goal=ENGINE.parse(f["conclusion"])
        names=sorted(set().union(*(free_vars(a) for a in formulas+[goal])))
        failing=[]
        for bits in itertools.product((False,True),repeat=len(names)):
            env=dict(zip(names,bits))
            if all(ENGINE.evaluate(p,env) for p in formulas) and not ENGINE.evaluate(goal,env):
                failing.append(env)
        is_valid=not failing
        if f.get("expected_entails") is not is_valid:
            mistakes.append("wrong truth-table entailment")
        if is_valid:
            if f.get("warning")!="conditional Boolean validity does not prove bridge X or CASE":
                mistakes.append("unqualified philosophical proof from propositional logic")
        else:
            witness=f.get("witness")
            if not isinstance(witness,dict) or set(witness)!=set(names):
                mistakes.append("missing exact-variable countervaluation")
            elif not (all(ENGINE.evaluate(p,witness) for p in formulas)
                      and not ENGINE.evaluate(goal,witness)):
                mistakes.append("countervaluation does not falsify conclusion under true premises")
    except (ValueError, KeyError, TypeError, IndexError) as e:
        mistakes.append("malformed expression: "+str(e))
    return mistakes

def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
            or d.get("status")!="cross_scope_context_open_not_independently_accepted"
            or d.get("primary_scope")!="AA 4:393-400"
            or d.get("new_round") is not False):
        errors.append("pilot, round or independent review improperly upgraded")
    if d.get("context_later_1797")!=["6:390"]:
        errors.append("1797 Metaphysics-of-Morals passage conflated with 1785")
    origin=d.get("origin",{})
    if set(origin)!=ORIGINS:
        errors.append("scholar source origin set changed")
    else:
        if ("not_1785_original_scan" not in origin["KANT_GMS"].get("tier","")
                or "1797_later_work" not in origin["KANT_MS"].get("tier","")
                or origin["STICKER_CORR"].get("related_original") != origin["STICKER2024"].get("doi")
                or origin["STICKER_CORR"].get("not_retraction") is not True
                or origin["SAUNDERS_SLATER_STICKER2024"].get("overlaps_sticker2024_author") is not True):
            errors.append("first edition, correction or independent scholarship tier false")
    terms=d.get("terms",{})
    if set(terms)!={"R","H","X","A","DECL","MAINTAIN","T","URG","CAP","CASE","DUTY_T","MAX","LAT","NEVER","ALL_WISHES","O"}:
        errors.append("missing differentiated adoption/implementation concepts")
    cases=d.get("cases",[])
    if len(cases)!=5 or len({c.get("id") for c in cases})!=5 or any(
            c.get("status")!="interpretive_stress" for c in cases):
        errors.append("ethical thought experiment presented as fact or main sample")
    f=d.get("logic_fixtures",[])
    ids={item.get("id") for item in f}
    if len(f)!=14 or ids!=IDS:
        errors.append("fourteen fixtures missing or duplicate")
    else:
        for item in f:
            if item.get("expected_entails") is not (item["id"] in VALID):
                errors.append("entailment label changed "+item["id"])
            errors.extend(item["id"]+": "+err for err in check_formula(item))
    bridges=d.get("unresolved_bridges",[])
    if len(bridges)!=7 or len({x.get("id") for x in bridges})!=7 or any(
            x.get("status")!="open" for x in bridges):
        errors.append("philosophical proof bridge marked accepted")
    g=d.get("guards",{})
    if len(g)!=10 or any(v is not True for v in g.values()):
        errors.append("source/no-CI/no-fifth-round restrictions weakened")
    return errors

def negative_cases(d):
    assert not inspect(d),inspect(d)
    mutations=[
      ("promote philosophy",lambda a:a.update(status="accepted")),
      ("expand pilot",lambda a:a.update(primary_scope="AA 4:393-431")),
      ("misdate late Kant",lambda a:a.update(context_later_1797=[])),
      ("pretend 1785 original",lambda a:a["origin"]["KANT_GMS"].update(tier="facsimile_1785_checked")),
      ("pretend 1797 is 1785",lambda a:a["origin"]["KANT_MS"].update(tier="1785_original")),
      ("separate correction article",lambda a:a["origin"]["STICKER_CORR"].update(related_original="independent")),
      ("invent independent Sticker",lambda a:a["origin"]["SAUNDERS_SLATER_STICKER2024"].update(overlaps_sticker2024_author=False)),
      ("flip invalid",lambda a:a["logic_fixtures"][0].update(expected_entails=True)),
      ("erase invalid witness",lambda a:a["logic_fixtures"][1].pop("witness")),
      ("fake countervaluation",lambda a:a["logic_fixtures"][2].update(witness={"H":True,"A":True})),
      ("delete normativity caveat",lambda a:a["logic_fixtures"][3].pop("warning")),
      ("pretend token behavior",lambda a:a["cases"][1].update(status="attested_Kant_fact")),
      ("close bridge",lambda a:a["unresolved_bridges"][0].update(status="accepted")),
      ("allow CI",lambda a:a["guards"].update(no_GitHub_Actions_CI=False))
    ]
    for name,attack in mutations:
        changed=copy.deepcopy(d);attack(changed)
        assert inspect(changed), "negative mutation escaped: "+name
    return len(mutations)

if __name__=="__main__":
    data=json.loads(DATA.read_text(encoding="utf-8"))
    errors=inspect(data)
    if errors:
        for error in errors:print("FAIL:",error,file=sys.stderr)
        sys.exit(1)
    print("PASS: 14 formula truth tables, 12 counterassignments, 7 open bridges; no Actions")
    if "--self-test" in sys.argv:
        print("PASS: rejected malicious state mutations:",negative_cases(data))
