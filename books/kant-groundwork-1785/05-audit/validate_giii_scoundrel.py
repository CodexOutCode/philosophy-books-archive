#!/usr/bin/env python3
"""Offline fail-closed evidence and logical fixture checks for the scoundrel/O1
inquiry. Stdlib only; no network, Actions, CI, or scholarly certification.
Run in checkout:
  python books/kant-groundwork-1785/05-audit/validate_giii_scoundrel.py --self-test
"""
import copy
import itertools
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "03-comparisons" / "GIII-SCOUNDREL-RECOGNITION-AUTHORITY.json"

EXPECTED = {"SC1":False,"SC2":False,"SC3":False,"SC4":False,
            "SC5":True,"SC6":False,"SC7":False}
BAD_WITNESSES = {
    "SC1":{"REC":True,"ACT":False},
    "SC2":{"HIGH":True,"G2":False},
    "SC3":{"SP":True,"AU":False},
    "SC4":{"O":True,"ACT":False},
    "SC6":{"G1":True,"G2":True,"O":False},
    "SC7":{"O":True,"MOT":False},
}

def impl(a,b):
    return not a or b

def assignments(*names):
    for values in itertools.product((False,True),repeat=len(names)):
        yield dict(zip(names,values))

def logical_result(key):
    if key=="SC5":
        return all(not (v["G1"] and v["G2"] and impl(v["G1"] and v["G2"],v["O"])) or v["O"]
                   for v in assignments("G1","G2","O"))
    keys={"SC1":("REC","ACT"),"SC2":("HIGH","G2"),
          "SC3":("SP","AU"),"SC4":("O","ACT"),"SC6":("G1","O"),
          "SC7":("O","MOT")}
    if key=="SC6":
        return all(not (v["G1"] and v["G2"]) or v["O"]
                   for v in assignments("G1","G2","O"))
    a,b=keys[key]
    return all(not v[a] or v[b] for v in assignments(a,b))

def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002" or
            d.get("status")!="open_not_independently_accepted" or
            d.get("primary_scope")!="AA 4:393-400" or
            d.get("scope")!="AA4:454-455 context_only" or
            d.get("pilot_increment")!=0):
        errors.append("improper dataset scope/status")
    original=d.get("primary",{})
    if set(original)!={"A454","A455","A448","A461"} or any(
            original[k].get("reading")!="AA_digital_text_not_1785_original_page_image"
            for k in ("A454","A455")):
        errors.append("Kant pages not source-tiered")
    scholars=d.get("scholarship",[])
    sources={v.get("id"):v for v in scholars}
    if len(scholars)!=4 or set(sources)!={"STICKER2014","ALLISON1990","ALLISON2011","ALLISON2012"}:
        errors.append("scholarship missing or duplicated")
    else:
        st=sources["STICKER2014"]
        if (st.get("doi")!="10.1017/hgl.2014.20" or
                st.get("reading_tier")!="full_publisher_HTML_text_not_PDF_visual" or
                st.get("no_false_final_refutation") is not True):
            errors.append("Sticker full-HTML-only evidence overstated")
        a90=sources["ALLISON1990"]
        if a90.get("year")!=1990 or a90.get("online_posted")!=2012 or a90.get("not_full_text") is not True:
            errors.append("Allison1990 book misdated as Cambridge online release 2012")
        for k in ("ALLISON2011","ALLISON2012"):
            if (sources[k].get("year")!=int(k[-4:]) or
                    "abstract" not in sources[k].get("reading_tier","") or
                    sources[k].get("not_full_text") is not True):
                errors.append(k+" full text falsely claimed")
    if set(d.get("distinctions",{}))!={"SP","AU","POSS","PF","REC","HIGH","WISH","ACT","G1","G2","O","MOT"}:
        errors.append("normative and motivational terms mixed")
    cases=d.get("cases",[])
    if len(cases)!=4 or any(c.get("role")!="interpretive_stress_not_Kant_attested_person" for c in cases):
        errors.append("fictional stress cases falsely attributed to Kant")
    models=d.get("logic_fixtures",[])
    ix={v.get("id"):v for v in models}
    if len(models)!=7 or set(ix)!=set(EXPECTED):
        errors.append("seven formal fixture records missing")
    else:
        for k,valid in EXPECTED.items():
            if logical_result(k) is not valid or ix[k].get("expected_valid") is not valid:
                errors.append("wrong formal entailment "+k)
            if k in BAD_WITNESSES and ix[k].get("countervaluation") != BAD_WITNESSES[k]:
                errors.append("countervaluation corrupt "+k)
        if ix["SC5"].get("bridge_truth_not_proven") is not True:
            errors.append("conditional formal proof mistaken for moral normativity")
    # Abstract-only positive G2 alternatives: recognizability/intersubjectivity
    # cannot be counted as a demonstrated categorical bindingness theorem.
    rivals=d.get("rival_normativity_routes",[])
    if (len(rivals)!=2 or
            {x.get("id") for x in rivals}!={"O_NEILL_UNIVERSAL_AUDIENCE","WOOD_INTERSUBJECTIVE_REASON"} or
            any(x.get("reading_tier")!="publisher_abstract_only" or
                x.get("status")!="open_not_accepted" or
                not x.get("unproved_bridge") for x in rivals)):
        errors.append("O'Neill/Wood abstract-level bridges misrepresented as normativity proofs")
    extras=d.get("additional_logic_fixtures",[])
    if (len(extras)!=2 or
            {x.get("id") for x in extras}!={"SC8","SC9"} or
            any(x.get("expected_valid") is not False or
                x.get("countervaluation",{}).get("O") is not False for x in extras) or
            next((x for x in extras if x.get("id")=="SC8"),{}).get("countervaluation",{}).get("UR") is not True or
            next((x for x in extras if x.get("id")=="SC9"),{}).get("countervaluation",{}).get("IR") is not True):
        errors.append("public-recognizability or intersubjectivity falsely proves O")
    bridges=d.get("open_bridges",[])
    if len(bridges)!=5 or len({x.get("id") for x in bridges})!=5 or any(x.get("status")!="open" for x in bridges):
        errors.append("missing objective-normativity bridge closed without evidence")
    guard=d.get("scope_guard",{})
    expected_flags=("primary_pilot_unexpanded","no_new_pass_number",
                    "source_full_html_not_pdf","Allison1990_distinct_from_Allison2011",
                    "Allison2012_distinct_from_2011","no_claim_Allison_retracted_his_1990_position",
                    "no_independent_normativity_proof","not_a_historical_case_counterexample",
                    "no_original_edition_facsimile_upgrade","no_Github_Actions_or_CI_execution")
    if any(guard.get(k) is not True for k in expected_flags):
        errors.append("research provenance, edition, or no-CI gate weakened")
    return errors

def self_test(data):
    assert not inspect(data),inspect(data)
    attacks=[
      ("promote pilot", lambda x:x.update(pilot_increment=1)),
      ("pretend image", lambda x:x["primary"]["A454"].update(reading="1785_facsimile_checked")),
      ("pretend Sticker PDF", lambda x:x["scholarship"][0].update(reading_tier="pdf_checked")),
      ("pretend Allison book 2012", lambda x:x["scholarship"][1].update(year=2012)),
      ("pretend Allison full", lambda x:x["scholarship"][2].update(not_full_text=False)),
      ("hide source distinction", lambda x:x["scope_guard"].update(Allison2012_distinct_from_2011=False)),
      ("claim actual Kant case", lambda x:x["cases"][0].update(role="historical_Kant_case")),
      ("flip acknowledgement", lambda x:x["logic_fixtures"][0].update(expected_valid=True)),
      ("erase higher-worth witness", lambda x:x["logic_fixtures"][1].pop("countervaluation")),
      ("promote G2", lambda x:x["open_bridges"][1].update(status="accepted")),
      ("claim proof", lambda x:x["scope_guard"].update(no_independent_normativity_proof=False)),
      ("allow CI", lambda x:x["scope_guard"].update(no_Github_Actions_or_CI_execution=False)),
      ("claim public criterion proves", lambda x:x["additional_logic_fixtures"][0].update(expected_valid=True)),
      ("claim Wood full text", lambda x:x["rival_normativity_routes"][1].update(reading_tier="full_text")),
    ]
    for label,mutate in attacks:
        t=copy.deepcopy(data); mutate(t)
        assert inspect(t), "negative test failed: "+label
    return len(attacks)

if __name__=="__main__":
    data=json.loads(SOURCE.read_text(encoding="utf-8"))
    faults=inspect(data)
    if faults:
        for fault in faults:
            print("FAIL:",fault,file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 7 core + 2 alternative-bridge logical fixtures, 6 source tiers, 5 OPEN bridges, no CI")
    if "--self-test" in sys.argv:
        print("PASS: malicious mutations rejected:",self_test(data))
