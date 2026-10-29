#!/usr/bin/env python3
"""Offline verification of Groundwork III deduction-target scholarship and logic.
No network, GitHub Actions, CI or philosophical proof. Stdlib only.
Run in checkout: python books/kant-groundwork-1785/05-audit/validate_giii_deduction_targets_2026.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
MODEL=HERE.parent/"03-comparisons"/"GIII-DEDUCTION-TARGET-COMPETING-INTERPRETATIONS-2026.json"
s=importlib.util.spec_from_file_location("giii_boolean",HERE/"validate_ful_joint_willing.py")
eng=importlib.util.module_from_spec(s);s.loader.exec_module(eng)
ID={f"GT{i}" for i in range(1,15)}
VALID={"GT11","GT12"}
SRC={"GIII_KANT","ESTEVES2024","SAUNDERS2024","STICKER2014","KAHN2026"}
TARGETS={"T_VALUE","T_FREE","T_PURE_LAW","T_FINITE","T_PRIORITY","T_MOTIVE"}
GUARDS={"no_new_review_round","no_main_pilot_range_expansion","no_1785_original_print_checked_claim",
        "no_V008_double_print80_D3_upgrade","no_2024_Esteves_PDF_visual_verified_claim",
        "no_2024_Saunders_entire_full_text_read_claim","no_Sticker_new_independent_duplicate_claim",
        "no_Kahn_author_numbered_first_prop_claim","no_freedom_assumption_as_empirical_proof",
        "no_reciprocity_as_independent_validity_proof","no_relative_value_as_unconditional_normativity_proof",
        "no_philosophical_independent_pass","no_Github_Actions_CI"}

def variables(a):
    if a[0]=="var":return {a[1]}
    if a[0]=="not":return variables(a[1])
    return variables(a[1])|variables(a[2])

def logic_errors(f):
    try:
        ps=[eng.parse(x) for x in f["premises"]]
        goal=eng.parse(f["conclusion"])
        names=sorted(set().union(*(variables(x) for x in ps+[goal])))
        witnesses=[]
        for bits in itertools.product((False,True),repeat=len(names)):
            env=dict(zip(names,bits))
            if all(eng.evaluate(p,env) for p in ps) and not eng.evaluate(goal,env):
                witnesses.append(env)
        invalid=bool(witnesses)
        out=[]
        if f.get("expected_entails") is not (not invalid):
            out.append("expected/actual validity mismatch")
        if invalid:
            w=f.get("countervaluation")
            if not isinstance(w,dict) or set(w)!=set(names):
                out.append("no exact-variable counterassignment")
            elif not(all(eng.evaluate(p,w) for p in ps) and not eng.evaluate(goal,w)):
                out.append("counterassignment does not refute inference")
        elif f.get("warning")!="CONDITIONAL_FORMAL_VALIDITY_ONLY_normative_premise_requires_independent_defense":
            out.append("conditional formal validity promoted to G2")
        return out
    except (TypeError,KeyError,ValueError,IndexError) as e:
        return ["invalid formula: "+str(e)]

def inspect(d):
    out=[]
    if (d.get("schema_version")!="0.1" or d.get("unit")!="KG-P002"
            or d.get("status")!="cross_scope_argument_audit_open_not_philosophy_accepted"
            or d.get("main_pilot_scope")!="AA4:393-400"
            or d.get("cross_scope")!="AA4:446-461_1785_digital_Akademie_not_original_facsimile"):
        out.append("status/scope/edition overstated")
    if len(d.get("prior_audits",[]))!=2:
        out.append("prior Groundwork III contextual research disappeared")
    sources=d.get("source_register",[])
    source={x.get("id"):x for x in sources}
    if len(sources)!=5 or set(source)!=SRC:
        out.append("source list incomplete or duplicated")
    else:
        if "not_original_1785_print" not in source["GIII_KANT"].get("read_level",""):
            out.append("Kant original edition facsimile faked")
        if (source["ESTEVES2024"].get("doi")!="10.20396/kant.v19i00.8678829"
                or "screenshots_timeout_NOT_VISUALLY_VERIFIED" not in source["ESTEVES2024"].get("read_level","")):
            out.append("Esteves Portuguese PDF facsimile/read access overstated")
        if "full_HTML_open_403_NOT_FULL_VERIFIED" not in source["SAUNDERS2024"].get("read_level",""):
            out.append("Saunders inaccessible HTML misrepresented as entire paper read")
        if "previously_registered_KSEC18" not in source["STICKER2014"].get("read_level",""):
            out.append("Sticker 2014 falsely counted as new independent article")
        if "previously_registered_KSEC41" not in source["KAHN2026"].get("read_level",""):
            out.append("Kahn 2026 prior work provenance removed")
    targets=d.get("targets",[])
    if len(targets)!=6 or {x.get("id") for x in targets}!=TARGETS:
        out.append("six different philosophical success targets conflated")
    bridges=d.get("counterpressures",[])
    if (len(bridges)!=8 or {x.get("id") for x in bridges}!={f"C{i}" for i in range(1,9)}
            or any(x.get("status")!="OPEN" for x in bridges)):
        out.append("normativity, finite ought or circularity bridge falsely accepted")
    fx=d.get("logic_fixtures",[])
    by={x.get("id"):x for x in fx}
    if len(fx)!=14 or set(by)!=ID:
        out.append("14 logic statements missing or duplicated")
    else:
        for k,x in by.items():
            if x.get("expected_entails") is not (k in VALID):
                out.append(k+": expected validity flag falsely changed")
            out.extend(k+": "+reason for reason in logic_errors(x))
    g=d.get("historical_guards",{})
    if set(g)!=GUARDS or any(g[k] is not True for k in GUARDS):
        out.append("research source or no-CI condition guard disappeared")
    return out

def malicious_mutations(d):
    assert not inspect(d),inspect(d)
    tests=[
      ("approve G2",lambda x:x.update(status="approved")),
      ("widen pilot",lambda x:x.update(main_pilot_scope="AA4:393-461")),
      ("claim original first edition",lambda x:x["historical_guards"].update(no_1785_original_print_checked_claim=False)),
      ("fake Esteves screenshot",lambda x:x["source_register"][1].update(read_level="full_pdf_pages_visual_approved")),
      ("fake full Saunders read",lambda x:x["source_register"][2].update(read_level="publisher_complete_html")),
      ("inflate Sticker as newly independent",lambda x:x["source_register"][3].update(read_level="new full proof")),
      ("remove philosophy target",lambda x:x["targets"].pop()),
      ("close priority proof",lambda x:x["counterpressures"][4].update(status="accepted")),
      ("change result to valid",lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
      ("lose explicit witness",lambda x:x["logic_fixtures"][1].pop("countervaluation")),
      ("invent witness",lambda x:x["logic_fixtures"][3].update(countervaluation={"RATIONAL_HIGHER":True,"BINDING":True})),
      ("erase conditional premise warning",lambda x:x["logic_fixtures"][10].pop("warning")),
      ("CI enabled",lambda x:x["historical_guards"].update(no_Github_Actions_CI=False))
    ]
    for name,change in tests:
        bad=copy.deepcopy(d);change(bad)
        assert inspect(bad),"bad model escaped: "+name
    return len(tests)

if __name__=="__main__":
    data=json.loads(MODEL.read_text(encoding="utf-8"))
    errs=inspect(data)
    if errs:
        for e in errs:print("FAIL:",e,file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 14 formal inferences, 12 countermodels, 6 distinct GIII aims, 8 OPEN bridges and source-level evidence")
    if "--self-test" in sys.argv:
        print("PASS: deliberately invalid states rejected:",malicious_mutations(data))
