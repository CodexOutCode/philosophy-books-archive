#!/usr/bin/env python3
"""Verify exact nonbeneficence-maxim interpretation fixtures + source tiers.
Run from a full checkout only. Stdlib, no Actions/CI. Not philosophical proof.
python books/kant-groundwork-1785/05-audit/validate_case_bridge_nonbeneficence.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

BASE=Path(__file__).resolve().parent
DATA=BASE.parent/"03-comparisons"/"CASE-BRIDGE-NONBENEFICENCE-MAXIM-SEMANTICS-2026.json"
spec=importlib.util.spec_from_file_location("ful_nonbenef_parser",BASE/"validate_ful_joint_willing.py")
engine=importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
IDS={f"NM{i}" for i in range(1,17)}
VALID={"NM13","NM14"}
GUARDS={"no_P002_page_expansion","no_new_fifth_round","no_philosophical_acceptance","no_G2_proven",
"no_APW_2012_equals_2015_verbatim","no_all_201_pages_read",
"no_Kleingeld2019_entire_HTML_or_PDF_claim","no_Zimmermann2025_entire_HTML_or_PDF_claim",
"no_Duindam2025_full_text_claim","no_single_omission_equals_anti_maxim",
"no_essential_token_equals_perfect_duty","no_emergency_equals_unique_method",
"no_original_1785_D3_upgrade","no_V008_D3_upgrade","no_Actions_CI"}
SOURCES={"APW_THESIS_2012","APW_PAPER_2015","KLEINGELD2019","ZIMMERMANN2025","DUINDAM2025","KANT"}

def free_vars(ast):
    if ast[0]=="var": return {ast[1]}
    if ast[0]=="not": return free_vars(ast[1])
    return free_vars(ast[1]) | free_vars(ast[2])

def formal_check(f):
    errors=[]
    try:
        ps=[engine.parse(s) for s in f["premises"]]
        q=engine.parse(f["conclusion"])
        keys=sorted(set().union(*(free_vars(a) for a in ps+[q])))
        counter=[]
        for seq in itertools.product((False,True),repeat=len(keys)):
            env=dict(zip(keys,seq))
            if all(engine.evaluate(a,env) for a in ps) and not engine.evaluate(q,env):
                counter.append(env)
        is_valid=(len(counter)==0)
        if f.get("expected_entails") is not is_valid:
            errors.append("entailment flag differs from exhaustive truth table")
        if is_valid:
            if f.get("philosophical_bridge_explicitly_unproven") is not True:
                errors.append("valid conditional claims moral authority without proof")
        else:
            w=f.get("witness")
            if not isinstance(w,dict) or set(w)!=set(keys):
                errors.append("missing or incomplete countermodel")
            elif not (all(engine.evaluate(a,w) for a in ps)
                    and not engine.evaluate(q,w)):
                errors.append("countermodel fails: all premises true and conclusion false required")
    except (ValueError,TypeError,KeyError,IndexError) as err:
        errors.append("malformed logic: "+str(err))
    return errors

def audit(d):
    bad=[]
    if (d.get("schema_version")!="0.1" or d.get("parent_unit")!="KG-P002"
        or d.get("status")!="cross_scope_substantive_open"
        or d.get("pilot_primary_anchor")!="AA4:398 (already inside 397-400)"
        or d.get("cross_scope_AA4")!=["4:421 footnote","4:423","4:424"]
        or d.get("later_1797_AA6")!=["6:390","6:393"]):
        bad.append("main pilot, date or independent acceptance misclassified")
    src=d.get("source_grades",[])
    by={x.get("id"):x for x in src}
    if len(src)!=6 or set(by)!=SOURCES:
        bad.append("six graded source records not exactly present")
    else:
        a=by["APW_THESIS_2012"]
        if (a.get("year")!=2012 or "PhD_thesis" not in a.get("grade","")
            or a.get("visually_verified_zero_based")!=[146]
            or a.get("read_pdf_index")!=list(range(144,153))
            or "not_whole_thesis" not in a.get("grade","")):
            bad.append("APW original 2012 chapter/image tier inflated")
        if (by["APW_PAPER_2015"].get("year")!=2015
            or by["APW_PAPER_2015"].get("grade")!="publisher_or_index_abstract_only_not_interchangeable_with_2012_thesis"):
            bad.append("APW 2015 abstract conflated with 2012 dissertation")
        if (by["KLEINGELD2019"].get("grade")!="publisher_search_index_substantive_original_author_paragraphs_from_I_III_IV_open_page_PDF_minimal_failure"
            or by["ZIMMERMANN2025"].get("grade")!="publisher_search_index_substantive_original_author_I_III_sections_direct_full_and_PDF_403"
            or by["DUINDAM2025"].get("grade")!="publisher_search_index_substantive_excerpt_only_405_full"):
            bad.append("secondary publisher search index falsely counted full")
    states=d.get("nonbeneficence_types",[])
    if len(states)!=5 or {x.get("code") for x in states}!={"N0","N1","N2","N3","N4"}:
        bad.append("observable token and maxim commitment classes missing")
    elif any(x.get("status")=="moral_verdict_independently_proven" for x in states):
        bad.append("actor's true maxim falsely inferred from observation")
    scenarios=d.get("scenario_switches",[])
    if len(scenarios)!=6 or len({x.get("id") for x in scenarios})!=6:
        bad.append("counterfactual scenarios missing")
    formal=d.get("formal_fixtures",[])
    idx={x.get("id"):x for x in formal}
    if len(formal)!=16 or set(idx)!=IDS:
        bad.append("boolean test matrix incomplete or duplicated")
    else:
        for fid,fixture in idx.items():
            if fixture.get("expected_entails") is not (fid in VALID):
                bad.append(fid+": wrong expected validity")
            bad.extend(fid+": "+problem for problem in formal_check(fixture))
    openq=d.get("open_questions",[])
    if len(openq)!=8 or len({q.get("id") for q in openq})!=8 or any(q.get("status")!="open" for q in openq):
        bad.append("philosophical proof gaps prematurely closed")
    flags=d.get("guards",{})
    if set(flags)!=GUARDS or any(flags[k] is not True for k in GUARDS):
        bad.append("evidence/continuity/no-CI guard missing")
    return bad

def self_test(original):
    assert not audit(original),audit(original)
    tests=[
      ("invent full APW thesis read",lambda a:a["source_grades"][0].update(grade="all_201_pages_read")),
      ("fabricate visual page",lambda a:a["source_grades"][0].update(visually_verified_zero_based=[146,149])),
      ("invent APW2015 text read",lambda a:a["source_grades"][1].update(grade="full_article_identical_to_thesis")),
      ("invent Kleingeld full publisher",lambda a:a["source_grades"][2].update(grade="entire_article_read")),
      ("invent Zimmermann full",lambda a:a["source_grades"][3].update(grade="full_PDF_read")),
      ("invent Duindam full",lambda a:a["source_grades"][4].update(grade="full_PDF_read")),
      ("erase unknown-omission classification",lambda a:a["nonbeneficence_types"].pop(0)),
      ("accept philosophy",lambda a:a.update(status="accepted")),
      ("reclassify new round",lambda a:a["guards"].update(no_new_fifth_round=False)),
      ("claim 1785 facsimile",lambda a:a["guards"].update(no_original_1785_D3_upgrade=False)),
      ("flip entailment",lambda a:a["formal_fixtures"][0].update(expected_entails=True)),
      ("erase witness",lambda a:a["formal_fixtures"][1].pop("witness")),
      ("corrupt witness",lambda a:a["formal_fixtures"][2].update(witness={"AID":True,"ADOPT":True})),
      ("remove normative caveat",lambda a:a["formal_fixtures"][12].pop("philosophical_bridge_explicitly_unproven")),
      ("close normative bridge",lambda a:a["open_questions"][0].update(status="accepted")),
      ("allow CI",lambda a:a["guards"].update(no_Actions_CI=False))
    ]
    for label,mutate in tests:
        changed=copy.deepcopy(original);mutate(changed)
        assert audit(changed),"failed to detect deliberate invalid state: "+label
    return len(tests)

if __name__=="__main__":
    data=json.loads(DATA.read_text(encoding="utf-8"))
    errors=audit(data)
    if errors:
        for e in errors:print("FAIL:",e,file=sys.stderr)
        sys.exit(1)
    print("PASS: 16 Boolean fixtures, 14 actual countermodels, 6 graded sources, 8 open bridges. No CI.")
    if "--self-test" in sys.argv:
        print("PASS: rejected false-report mutations:",self_test(data))
