#!/usr/bin/env python3
"""Offline fail-closed Kant/Kahn/Bader moral-worth evidence checker.
Uses stdlib + existing local FUL parser; no GitHub Actions or remote CI.
Usage: python books/kant-groundwork-1785/05-audit/validate_kahn_bader_worth.py --self-test
"""
import copy, importlib.util, itertools, json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
MODEL=HERE.parent/"03-comparisons"/"KAHN-BADER-2026-MORAL-WORTH-CONDITIONS.json"
spec=importlib.util.spec_from_file_location("ful_for_bader",HERE/"validate_ful_joint_willing.py")
engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
VALID={"WB5","WB7","WB10","WB22"}
IDS={f"WB{i}" for i in range(1,23)}
SOURCES={"KANT_AA4_390","KANT_AA4_393","KANT_AA4_397_398","KANT_AA6_401","KAHN_2026","BADER_2026"}
GUARDS={"no_CI_actions","no_fifth_pass","no_pilot_denominator_expansion","no_1785_original_V008_D3_claim",
"no_1797_as_1785_original","no_Kahn_first_proposition_as_Kant_explicit",
"no_Bader_Kahn_as_identical","no_bad_Gesinnung_by_actor_assertion",
"no_Kahn_iff_from_GMS_390_alone","no_C_F_equated_to_G",
"no_Bader_rightness_bridge_as_proven","no_moral_worth_by_outcome",
"no_full_PDF_scholar_claim","no_G2_independent_acceptance"}

def names(ast):
    if ast[0]=="var":return {ast[1]}
    if ast[0]=="not":return names(ast[1])
    return names(ast[1])|names(ast[2])

def formula_failures(f):
    try:
        ps=[engine.parse(s) for s in f["premises"]]
        q=engine.parse(f["conclusion"])
        vars_=sorted(set().union(*(names(t) for t in ps+[q])))
        counter=[]
        for bits in itertools.product((False,True), repeat=len(vars_)):
            env=dict(zip(vars_,bits))
            if all(engine.evaluate(p,env) for p in ps) and not engine.evaluate(q,env):
                counter.append(env)
        bad=[]
        if (not counter) is not f.get("expected_entails"):
            bad.append("actual truth table differs")
        if counter:
            witness=f.get("countervaluation")
            if not isinstance(witness,dict) or set(witness)!=set(vars_):
                bad.append("missing/extraneous witness keys")
            elif not all(engine.evaluate(p,witness) for p in ps) or engine.evaluate(q,witness):
                bad.append("false-premise or true-conclusion witness")
        elif f.get("conditional_only") is not True:
            bad.append("conditional inference misreported as philosophical proof")
        return bad
    except (TypeError,ValueError,KeyError,IndexError) as e:
        return ["malformed formula "+str(e)]

def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
        or d.get("status")!="KAHN_BADER_RIVAL_OPEN_NO_INDEPENDENT_PHILOSOPHICAL_ACCEPTANCE"
        or d.get("scope")!="AA4:393-400_original_P002_with_AA4:390_preface_and_AA6:401_1797_only"):
        errors.append("pilot range or independent philosophical status changed")
    source=d.get("src",[])
    refs={x.get("id"):x for x in source}
    if len(source)!=6 or set(refs)!=SOURCES:
        errors.append("six unique primary/scholar sources missing")
    else:
        for id in ("KANT_AA4_390","KANT_AA4_393","KANT_AA4_397_398"):
            if refs[id].get("year")!=1785 or "not_1785_facsimile" not in refs[id].get("tier",""):
                errors.append(id+" false original witness status")
        if refs["KANT_AA6_401"].get("year")!=1797 or "1797" not in refs["KANT_AA6_401"].get("tier",""):
            errors.append("AA6:401 falsely promoted to 1785 original")
        if (refs["KAHN_2026"].get("doi")!="10.1111/phin.70036"
            or refs["KAHN_2026"].get("tier")!="Wiley_publisher_open_full_HTML_sections_1_to_3_not_PDF"
            or refs["BADER_2026"].get("doi")!="10.1017/9781009292030.011"
            or refs["BADER_2026"].get("online")!="2025-12-16"
            or refs["BADER_2026"].get("print_year")!=2026
            or refs["BADER_2026"].get("tier")!="Cambridge_open_book_chapter_HTML_sections_7_1_to_7_4_not_PDF"):
            errors.append("Kahn/Bader original publication date or full HTML tier misrepresented")
    if set(d.get("terms",{}))!={"C","F","G","O","S","KW","BW","KAX","KNEC","BAX","BADER_RIGHT","G2"}:
        errors.append("necessary vs sufficient vs fundamental attitude predicates collapsed")
    cases=d.get("cases",[])
    if len(cases)!=6 or len({x.get("id") for x in cases})!=6 or any(
        x.get("kind")!="research_thought_experiment_no_real_mindreading" for x in cases):
        errors.append("six countercases omitted or declared real")
    else:
        idx={x["id"]:x for x in cases}
        tie=idx["BAD_GESINNUNG_DUTY_TIE_BREAK"]
        if (tie.get("C") is not True or tie.get("F") is not True or tie.get("G") is not False
            or "positive" not in tie.get("Kahn","") or "negative" not in tie.get("Bader","")):
            errors.append("essential Kahn-Bader tie-break disagreement erased")
        mistaken=idx["SINCERE_MISTAKEN_HELP"]
        if mistaken.get("C") is not False or mistaken.get("F") is not True:
            errors.append("conscientious-error pressure case removed")
    fs=d.get("logic_fixtures",[])
    by={x.get("id"):x for x in fs}
    if len(fs)!=22 or set(by)!=IDS:
        errors.append("22 formal fixture records missing/duplicate")
    else:
        for k,f in by.items():
            if f.get("expected_entails") is not (k in VALID):
                errors.append(k+" expected logic status altered")
            errors.extend(k+": "+e for e in formula_failures(f))
    bridges=d.get("open_bridges",[])
    if len(bridges)!=8 or len({x.get("id") for x in bridges})!=8 or any(
        x.get("status")!="OPEN" for x in bridges):
        errors.append("normative authority or interpretation bridge falsely closed")
    guards=d.get("guards",{})
    if set(guards)!=GUARDS or any(guards[k] is not True for k in GUARDS):
        errors.append("no-CI, original image, author conjecture or other evidence guards lost")
    return errors

def negative_tests(original):
    assert not inspect(original), inspect(original)
    tests=[
        ("accept independent philosophy",lambda d:d.update(status="approved")),
        ("upgrade 1785 image",lambda d:d["guards"].update(no_1785_original_V008_D3_claim=False)),
        ("date late Kant as 1785",lambda d:d["src"][3].update(year=1785)),
        ("Kahn PDF faked",lambda d:d["src"][4].update(tier="publisher_PDF_full")),
        ("Bader online 2026 falsely",lambda d:d["src"][5].update(online="2026-10-30")),
        ("Bader PDF faked",lambda d:d["src"][5].update(tier="publisher_PDF_full")),
        ("collapse will and motivation",lambda d:d["terms"].pop("G")),
        ("erase central bad-will tie break",lambda d:d["cases"][2].update(G=True)),
        ("erase conscience error",lambda d:d["cases"][3].update(C=True)),
        ("invent actual mindreading",lambda d:d["cases"][0].update(kind="observed_true_agent")),
        ("mark false as valid",lambda d:d["logic_fixtures"][0].update(expected_entails=True)),
        ("erase 1 countervaluation",lambda d:d["logic_fixtures"][1].pop("countervaluation")),
        ("invalidate witness",lambda d:d["logic_fixtures"][2].update(countervaluation={"C":True,"F":True,"G":True})),
        ("erase axiomatic warning",lambda d:d["logic_fixtures"][4].pop("conditional_only")),
        ("G2 closed",lambda d:d["open_bridges"][7].update(status="accepted")),
        ("CI allowed",lambda d:d["guards"].update(no_CI_actions=False))
    ]
    for name,fn in tests:
        v=copy.deepcopy(original);fn(v)
        assert inspect(v),"failed to reject bad state: "+name
    return len(tests)

if __name__=="__main__":
    d=json.loads(MODEL.read_text(encoding="utf-8"))
    failures=inspect(d)
    if failures:
        for e in failures:print("FAIL:",e,file=sys.stderr)
        raise SystemExit(1)
    print("PASS 22 truth tables, 18 countermodels, 6 graded sources, 8 OPEN research bridges")
    if "--self-test" in sys.argv:
        print("PASS negative mutations:",negative_tests(d))
