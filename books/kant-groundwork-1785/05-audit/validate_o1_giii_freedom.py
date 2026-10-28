#!/usr/bin/env python3
"""Fail-closed checks for Groundwork III cross-scope logical fixtures, source tiers and
1785/1786 facsimile access. Does not prove ethics or certify ancient page readings.

Usage: python books/kant-groundwork-1785/05-audit/validate_o1_giii_freedom.py --self-test
"""
import copy
import itertools
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "03-comparisons" / "O1-GIII-FREEDOM-AUTONOMY-RECIPROCITY.json"

def implies(a, b):
    return (not a) or b

def assignments(*keys):
    for booleans in itertools.product([False, True], repeat=len(keys)):
        yield dict(zip(keys, booleans))

def entailment(k):
    if k == "G3F1":
        return all(not (v["Fp"] == v["L"]) or v["Fp"] for v in assignments("Fp","L"))
    if k == "G3F2":
        return all(not (v["P"] and implies(v["P"],v["Fp"]) and implies(v["Fp"],v["L"]))
                   or v["L"] for v in assignments("P","Fp","L"))
    if k == "G3F3":
        return all(not v["Fp"] or v["Fm"] for v in assignments("Fp","Fm"))
    if k == "G3F4":
        return all(not (v["Fp"] and v["R"] and v["T"]) or v["O"]
                   for v in assignments("Fp","R","T","G","O"))
    if k == "G3F5":
        return all(not (v["Fp"] and v["R"] and v["T"] and v["G"] and
                        implies(v["Fp"] and v["R"] and v["T"] and v["G"],v["O"])) or v["O"]
                   for v in assignments("Fp","R","T","G","O"))
    if k == "G3F6":
        return all(not v["O"] or v["M"] for v in assignments("O","M"))
    if k == "G3F7":
        return all(not v["S"] or v["O"] for v in assignments("S","O"))
    raise ValueError(k)

EXPECTED = {"G3F1":False,"G3F2":True,"G3F3":False,"G3F4":False,"G3F5":True,"G3F6":False,"G3F7":False}
COUNTER = {
    "G3F1":{"Fp":False,"L":False},
    "G3F3":{"Fp":True,"Fm":False},
    "G3F4":{"Fp":True,"R":True,"T":True,"G":False,"O":False},
    "G3F6":{"O":True,"M":False},
    "G3F7":{"S":True,"O":False},
}

def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002"
            or d.get("primary_scope")!="AA 4:393-400"
            or d.get("purpose")!="cross_scope_contextual_challenge_of_R_B2_and_R_B3"
            or d.get("review")!="open_not_independently_accepted"):
        errors.append("schema/scope/review changed")
    if (d.get("image_1785_primary_pilot")!="not_checked"
            or d.get("image_1785_print80")!="not_checked"
            or d.get("image_1786_print80")!="not_checked"):
        errors.append("original images falsely claimed")
    steps=d.get("argument_steps",[])
    if (len(steps)!=8 or {a.get("id") for a in steps}!={f"K{i}" for i in range(8)}
            or any(a.get("scope")!="context_only" or
                   a.get("status")!="attested_AA_online_text" or
                   not a.get("AA") or not a.get("url") for a in steps)):
        errors.append("text or chapter range inflated")
    models=d.get("logic_fixtures",[])
    model_by_id={m.get("id"):m for m in models}
    if len(models)!=7 or set(model_by_id)!=set(EXPECTED):
        errors.append("logic fixture set incomplete")
    else:
        for key,truth in EXPECTED.items():
            item=model_by_id[key]
            if item.get("expected_entails") is not truth or entailment(key) is not truth:
                errors.append("bad logical validity flag: "+key)
            if key in COUNTER and item.get("countervaluation") != COUNTER[key]:
                errors.append("bad countervaluation: "+key)
    vocab=d.get("type_dictionary",{})
    if (set(vocab)!={"P","Fp","Fm","R","L","T","G","O","S","M"}
            or "not yet objective authority" not in vocab["S"]
            or "metaphysical freedom" not in vocab["Fm"]
            or "independently justified" not in vocab["G"]):
        errors.append("practical/metaphysical/normative types conflated")
    scholars=d.get("scholarly_positions",[])
    if (len(scholars)!=6 or
            {x.get("id") for x in scholars} != {"ALLISON_CH9","ALLISON_CH10","ALLISON_CH11","ALLISON_CH12","AMERIKS_CH9","SEP_KANT_MORAL"} or
            any(x.get("not_full_text") is not True or "abstract_only" not in x.get("evidence_level","")
                and x.get("id")!="SEP_KANT_MORAL" for x in scholars)):
        errors.append("scholarly reading level fabricated")
    bridges=d.get("remaining_bridges",[])
    if (len(bridges)!=5 or len({b.get("id") for b in bridges})!=5
            or any(b.get("status")!="open" for b in bridges)):
        errors.append("missing bridges fraudulently resolved")
    w=d.get("witness_access",{})
    b=w.get("BSB_1785",{})
    p=w.get("PADERBORN_1786",{})
    ny=w.get("NYPL_IA_1785",{})
    if (b.get("manifest_retrieval")!="failed"
            or b.get("printed_page80_image")!="not_seen"
            or p.get("canvas_exists_in_manifest") is not True
            or not p.get("canvas_printed_page80","").endswith("/8079002")
            or p.get("manifest_retrieval")!="successful_JSON"
            or p.get("canvas_resource_image_retrieval")!="failed"
            or p.get("printed_page80_image")!="not_seen"
            or p.get("chapter_pdf_retrieval")!="failed_19MB_limit"
            or ny.get("printed_page80_image")!="not_seen"):
        errors.append("catalog or manifest conflated with observed image")
    guard=d.get("epistemic_constraints",{})
    for name in ("no_pilot_scope_expansion","no_facsimile_evidence_upgrade",
                 "no_independent_acceptance","no_main_argument_graph_entails_edge",
                 "no_metaphysical_freedom_proven","do_not_omit_GIII_reply_to_circle",
                 "do_not_conflate_practical_validity_with_motive_mechanism",
                 "all_original_images_unchecked","source_tiers_are_not_accepted_philosophical_proofs"):
        if guard.get(name) is not True:
            errors.append("missing epistemic bound: "+name)
    if guard.get("readiness")!="draft_open":
        errors.append("draft status silently promoted")
    return errors

def self_test(d):
    assert not inspect(d),inspect(d)
    attacks=[
        ("false first edition", lambda x:x.update(image_1785_print80="checked")),
        ("false second edition", lambda x:x.update(image_1786_print80="checked")),
        ("metaphysical proof", lambda x:x["epistemic_constraints"].update(no_metaphysical_freedom_proven=False)),
        ("add GIII page into pilot", lambda x:x["argument_steps"][0].update(scope="pilot")),
        ("erase contradiction counterexample", lambda x:x["logic_fixtures"][0].pop("countervaluation")),
        ("reverse logic validity", lambda x:x["logic_fixtures"][2].update(expected_entails=True)),
        ("claim Allison full-text", lambda x:x["scholarly_positions"][0].update(not_full_text=False)),
        ("claim Ameriks full-text", lambda x:x["scholarly_positions"][4].update(evidence_level="full_text")),
        ("short-circuit bridge G", lambda x:x["remaining_bridges"][3].update(status="accepted")),
        ("manifest means facsimile", lambda x:x["witness_access"]["PADERBORN_1786"].update(printed_page80_image="seen")),
        ("invent BSB scan", lambda x:x["witness_access"]["BSB_1785"].update(manifest_retrieval="successful_JSON")),
        ("claim ready", lambda x:x["epistemic_constraints"].update(readiness="ready_to_merge")),
    ]
    for label, mutation in attacks:
        bad=copy.deepcopy(d);mutation(bad)
        assert inspect(bad),"dangerous false acceptance: "+label
    return len(attacks)

if __name__=="__main__":
    d=json.loads(SOURCE.read_text(encoding="utf-8"))
    mistakes=inspect(d)
    if mistakes:
        print("\n".join("FAIL "+m for m in mistakes),file=sys.stderr)
        raise SystemExit(1)
    print("PASS: GIII 8 text steps, 7 propositional fixtures, 6 scholar source tiers, 5 bridges open")
    if "--self-test" in sys.argv:
        print("PASS: rejected intentional bad reports:",self_test(d))
