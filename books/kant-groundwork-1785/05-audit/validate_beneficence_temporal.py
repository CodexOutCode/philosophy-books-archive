#!/usr/bin/env python3
"""Fail-closed offline check of AA6 beneficence/temporal model.
Checks propositional logic, source tiers, witnesses and scope guards.
NOT a philosophical proof; no Actions or CI.
Usage: python books/kant-groundwork-1785/05-audit/validate_beneficence_temporal.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
MODEL=HERE.parent/"03-comparisons"/"BENEFICENCE-TEMPORAL-OPPORTUNITIES-2026.json"
s=importlib.util.spec_from_file_location("ful_temporal_parser",HERE/"validate_ful_joint_willing.py")
engine=importlib.util.module_from_spec(s)
s.loader.exec_module(engine)
IDS={f"BT{i}" for i in range(1,17)}
VALID={"BT9","BT13"}
SOURCES={"KANT6_390","KANT6_393","KANT6_433","KANT6_452","KANT6_453","GALVIN2025","PORTMORE2026","HERMAN2021","DUINDAM2025"}
GUARDS={"no_main_pilot_scope_expansion","no_additional_review_round",
"no_original_1785_D3_upgrade","no_V008_dual_original_page80_checked",
"no_1797_text_as_1785_wording","no_full_text_claim_for_Portmore_Herman_Duindam",
"no_editor_as_Portmore_author","no_Galvin_2025_reading_as_consensus",
"no_6_433_self_duty_automatically_beneficence",
"no_golden_case_normativity_by_definition",
"no_psychological_maxim_proven_by_action_statistics",
"no_CI_or_Github_Actions","no_independent_philosophy_acceptance"}

def vars_in(t):
    if t[0]=="var":return {t[1]}
    if t[0]=="not":return vars_in(t[1])
    return vars_in(t[1])|vars_in(t[2])

def truth_check(f):
    try:
        premises=[engine.parse(x) for x in f["premises"]]
        q=engine.parse(f["conclusion"])
        vars_=sorted(set().union(*(vars_in(p) for p in premises+[q])))
        counter=[]
        for values in itertools.product((False,True),repeat=len(vars_)):
            v=dict(zip(vars_,values))
            if all(engine.evaluate(p,v) for p in premises) and not engine.evaluate(q,v):
                counter.append(v)
        errors=[]
        if (not counter) is not f.get("expected_entails"):
            errors.append("boolean truth label disagrees with enumerated logic")
        if counter:
            val=f.get("countervaluation")
            if not isinstance(val,dict) or set(val)!=set(vars_):
                errors.append("missing or partial explicit countervaluation")
            elif not (all(engine.evaluate(p,val) for p in premises) and not engine.evaluate(q,val)):
                errors.append("countervaluation is not a true-premises false-conclusion case")
        elif f.get("conditional_reason_not_certified") is not True:
            errors.append("conditionally valid argument promoted as ethical authority")
        return errors
    except (TypeError,ValueError,KeyError,IndexError) as e:
        return ["malformed formal claim: "+str(e)]

def inspect(d):
    fail=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
        or d.get("status")!="context_only_open_not_independently_accepted"
        or d.get("primary_scope")!="AA 4:393-400"
        or d.get("context_texts")!=["AA 6:390","AA 6:393","AA 6:433 footnote","AA 6:452","AA 6:453"]):
        fail.append("historical scope and acceptance changed")
    docs=d.get("source_audit",[])
    sources={x.get("id"):x for x in docs}
    if len(docs)!=9 or set(sources)!=SOURCES:
        fail.append("source set missing or duplicated")
    else:
        for k in ("KANT6_390","KANT6_393","KANT6_452","KANT6_453"):
            if sources[k].get("tier")!="1797_Kant_AA_German_digital_transcript":
                fail.append("1797 original historical witness false: "+k)
        if sources["KANT6_433"].get("tier")!="1797_Kant_AA_German_digital_transcript_self_duty_context_only":
            fail.append("6:433 self-duty context silently applied to strangers")
        if (sources["GALVIN2025"].get("tier")!="publisher_full_open_HTML_sections_1_to_5_not_PDF"
                or sources["GALVIN2025"].get("doi")!="10.1017/S136941542400058X"):
            fail.append("Galvin source level or identifier misrepresented")
        for k in ("PORTMORE2026","HERMAN2021"):
            if sources[k].get("tier")!="publisher_chapter_abstract_only":
                fail.append(k+" abstract-only promoted to full text")
        if (sources["PORTMORE2026"].get("author")!="Douglas W. Portmore"
                or sources["PORTMORE2026"].get("editor")!="Mark Timmons"):
            fail.append("Portmore 2026 author/editor conflated")
        if sources["DUINDAM2025"].get("tier")!="publisher_abstract_and_search_excerpt_only_page_405":
            fail.append("Duindam full text unverified")
    terms=d.get("temporal_types",{})
    if set(terms)!={"DECL","ADOPT","MAINTAIN","ONCE","EVERY","MAX","ACT","MANY_OMIT","GOLD","CAN","CASE","DUTY","PROMOTE","TIME_BR","LONG_DUTY","OFFER","COST","RESPECT"}:
        fail.append("temporal obligation types conflated")
    cases=d.get("cases",[])
    if len(cases)!=5 or len({x.get("id") for x in cases})!=5 or any(
        x.get("level")!="interpretive_counterfactual_not_moral_verdict" for x in cases):
        fail.append("scenario described as established moral outcome")
    fs=d.get("logic_fixtures",[])
    fsidx={x.get("id"):x for x in fs}
    if len(fs)!=16 or set(fsidx)!=IDS:
        fail.append("16 formula fixture records are incomplete")
    else:
        for k,f in fsidx.items():
            if f.get("expected_entails") is not (k in VALID):
                fail.append("expected formally valid bridge changed: "+k)
            fail.extend(k+": "+x for x in truth_check(f))
    bridges=d.get("open_bridges",[])
    if len(bridges)!=8 or len({x.get("id") for x in bridges})!=8 or any(
            x.get("status")!="open" for x in bridges):
        fail.append("moral proof status falsely accepted")
    guard=d.get("provenance_guards",{})
    if set(guard)!=GUARDS or any(guard[k] is not True for k in GUARDS):
        fail.append("original edition, philosopher or CI guard not retained")
    return fail

def deliberate_bad_cases(d):
    assert not inspect(d),inspect(d)
    attacks=[
      ("make philosophical pass",lambda x:x.update(status="accepted")),
      ("expand pilot",lambda x:x.update(primary_scope="AA 4:393-453")),
      ("fabricate 1785",lambda x:x["provenance_guards"].update(no_original_1785_D3_upgrade=False)),
      ("invent Galvin PDF reading",lambda x:x["source_audit"][5].update(tier="scanned_PDF_full")),
      ("misassign Portmore author",lambda x:x["source_audit"][6].update(author="Mark Timmons")),
      ("claim Portmore chapter read",lambda x:x["source_audit"][6].update(tier="publisher_full_text")),
      ("claim Duindam full",lambda x:x["source_audit"][8].update(tier="full_article")),
      ("erase 6:433 context",lambda x:x["source_audit"][2].update(tier="1785_beneficence")),
      ("false positive inference",lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
      ("wrong actual witness",lambda x:x["logic_fixtures"][1].update(countervaluation={"ONCE":True,"MAINTAIN":True})),
      ("erase 1 countervaluation",lambda x:x["logic_fixtures"][2].pop("countervaluation")),
      ("remove proof condition",lambda x:x["logic_fixtures"][8].pop("conditional_reason_not_certified")),
      ("close ethics proof",lambda x:x["open_bridges"][2].update(status="accepted")),
      ("label moral case fact",lambda x:x["cases"][2].update(level="Kant_proven_verdict")),
      ("remove no CI",lambda x:x["provenance_guards"].update(no_CI_or_Github_Actions=False)),
      ("conflate direct acts and maxims",lambda x:x["temporal_types"].pop("ADOPT")),
    ]
    for name,fn in attacks:
        bad=copy.deepcopy(d)
        fn(bad)
        assert inspect(bad),"bad mutation incorrectly passed: "+name
    return len(attacks)

if __name__=="__main__":
    d=json.loads(MODEL.read_text(encoding="utf-8"))
    bad=inspect(d)
    if bad:
        for x in bad:print("FAIL:",x,file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 16 truth tables, 14 countermodels, 9 source tiers, 8 OPEN bridges, zero CI")
    if "--self-test" in sys.argv:
        print("PASS: deliberately invalid states rejected:",deliberate_bad_cases(d))
