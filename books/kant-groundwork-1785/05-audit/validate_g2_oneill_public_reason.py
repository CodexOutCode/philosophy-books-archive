#!/usr/bin/env python3
"""Stdlib-only fail-closed evidence checker. Validity fixtures are finite Boolean
non-entailment checks, not a Kant moral-law proof or historical counterexample.
Usage: python books/kant-groundwork-1785/05-audit/validate_g2_oneill_public_reason.py --self-test
"""
import copy
import itertools
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "03-comparisons" / "G2-ONEILL-FOLLOWABILITY-REASON-AUTHORITY.json"
EXPECTED = {"O1":False,"O2":False,"O3":False,"O4":False,"O5":True,"O6":False,"O7":False}
WITNESSES = {
 "O1":{"L":True,"P":False},
 "O2":{"P":True,"A":False},
 "O3":{"P":True,"O":False},
 "O4":{"H":True,"L":True,"C":True,"P":False},
 "O6":{"R":True,"P":False},
 "O7":{"U":True,"O":False},
}
def implies(a,b): return not a or b
def assignments(*names):
    for values in itertools.product([False,True],repeat=len(names)):
        yield dict(zip(names,values))
def valid(name):
    if name=="O5":
        return all(not (x["P"] and x["G"] and implies(x["P"] and x["G"],x["O"])) or x["O"]
                   for x in assignments("P","G","O"))
    mapping={"O1":(["L","P"],lambda x: implies(x["L"],x["P"])),
             "O2":(["P","A"],lambda x: implies(x["P"],x["A"])),
             "O3":(["P","O"],lambda x: implies(x["P"],x["O"])),
             "O4":(["H","L","C","P"],lambda x: implies(x["H"] and x["L"] and x["C"],x["P"])),
             "O6":(["R","P"],lambda x: implies(x["R"],x["P"])),
             "O7":(["U","O"],lambda x: implies(x["U"],x["O"]))}
    keys,fn=mapping[name]
    return all(fn(x) for x in assignments(*keys))
def inspect(d):
    errors=[]
    if (d.get("schema_version")!="0.1" or d.get("unit_id")!="KG-P002" or
            d.get("status")!="open_not_independently_accepted" or
            d.get("primary_scope")!="AA 4:393-400"):
        errors.append("pilot scope/status inflated")
    sources={s.get("id"):s for s in d.get("source_evidence",[])}
    if len(d.get("source_evidence",[]))!=4 or set(sources)!={"ONEILL2015_INTRO","ONEILL2004_OXFORD","WOOD2014_OUP","WOOD2013_OUP"}:
        errors.append("source identifier set incomplete")
    else:
        direct=sources["ONEILL2015_INTRO"]
        if (direct.get("reading_tier")!="publisher_intro_excerpt_text_and_selected_pdf_images"
                or direct.get("screenshot_page_indices") != [1,3,4]
                or direct.get("not_chapter_2_fulltext") is not True
                or "1-10" not in direct.get("printed_pages","")):
            errors.append("2015 introduction incorrectly described as book or chapter fulltext")
        if (sources["ONEILL2004_OXFORD"].get("reading_tier")!="publisher_abstract_only"
                or sources["ONEILL2004_OXFORD"].get("full_text_read") is not False
                or sources["ONEILL2004_OXFORD"].get("year")!=2004):
            errors.append("Oxford chapter reading level invented")
        for code in ("WOOD2014_OUP","WOOD2013_OUP"):
            if (sources[code].get("reading_tier")!="publisher_abstract_only"
                    or sources[code].get("full_text_read") is not False):
                errors.append("Wood abstract promoted to full chapter")
        if sources["WOOD2013_OUP"].get("relation_to_2014")!="highly_similar_abstracts_reprint_or_relation_not_verified":
            errors.append("Wood two versions asserted identical without proof")
    if len(d.get("verified_claims",[]))!=4 or any(
            x.get("status")!="textual_author_interpretation_not_Kant_original" for x in d.get("verified_claims",[])[:3]):
        errors.append("O'Neill original interpretation not distinguished from Kant primary")
    models=d.get("logic_fixtures",[])
    by={x.get("id"):x for x in models}
    if len(models)!=7 or set(by)!=set(EXPECTED):
        errors.append("logic fixtures missing or duplicated")
    else:
        for k,expect in EXPECTED.items():
            if by[k].get("expected_entails") is not expect or valid(k) is not expect:
                errors.append("wrong logical validity: "+k)
            if k in WITNESSES and by[k].get("witness")!=WITNESSES[k]:
                errors.append("wrong invalidity witness: "+k)
    bridges=d.get("missing_bridges",[])
    if len(bridges)!=4 or len({x.get("id") for x in bridges})!=4 or any(x.get("status")!="open" for x in bridges):
        errors.append("philosophical law-authority bridge falsely accepted")
    variant=d.get("variant_guard",{})
    if (variant.get("first_edition_1785_print_page80")!="not_checked"
            or variant.get("second_edition_1786_print_page80")!="not_checked"
            or variant.get("V008_remains_D1") is not True
            or variant.get("akademie_1903_not_1785_original") is not True
            or variant.get("publisher_intro_not_original_Kant_image") is not True):
        errors.append("edition and authorship evidence improperly upgraded")
    guard=d.get("acceptance_guard",{})
    if any(val is not True for val in guard.values()) or len(guard)!=9:
        errors.append("no-CI/independence/author-source gates missing")
    return errors
def self_test(d):
    assert not inspect(d),inspect(d)
    attacks=[
      ("claim accepted moral norm", lambda x:x.update(status="philosophy_accepted")),
      ("promote 2015 book", lambda x:x["source_evidence"][0].update(not_chapter_2_fulltext=False)),
      ("invent extra PDF screenshots", lambda x:x["source_evidence"][0].update(screenshot_page_indices=[1,2,3,4])),
      ("pretend Oxford full article", lambda x:x["source_evidence"][1].update(full_text_read=True)),
      ("pretend Wood 2014 full book", lambda x:x["source_evidence"][2].update(reading_tier="publisher_full_text")),
      ("assert Wood identical", lambda x:x["source_evidence"][3].update(relation_to_2014="identical_proven")),
      ("invert lawlike", lambda x:x["logic_fixtures"][0].update(expected_entails=True)),
      ("erase public but no adoption", lambda x:x["logic_fixtures"][1].pop("witness")),
      ("drop unproved G", lambda x:x["missing_bridges"][0].update(status="accepted")),
      ("pretend first image", lambda x:x["variant_guard"].update(first_edition_1785_print_page80="checked")),
      ("pretend second image", lambda x:x["variant_guard"].update(second_edition_1786_print_page80="checked")),
      ("expand pilot", lambda x:x["acceptance_guard"].update(no_KG_P002_pilot_page_expansion=False)),
      ("run CI", lambda x:x["acceptance_guard"].update(no_CI_or_GitHub_Actions=False)),
      ("claim unconditional law", lambda x:x["acceptance_guard"].update(no_independent_philosophy_acceptance=False))
    ]
    for name,mutate in attacks:
        broken=copy.deepcopy(d);mutate(broken)
        assert inspect(broken),"false pass for intentional mutation "+name
    return len(attacks)
if __name__=="__main__":
    data=json.loads(SOURCE.read_text(encoding="utf-8"))
    mistakes=inspect(data)
    if mistakes:
        for x in mistakes: print("FAIL:",x,file=sys.stderr)
        raise SystemExit(1)
    print("PASS: 7 Boolean fixtures; 4 source reading tiers; 4 unresolved bridges; no Actions/CI")
    if "--self-test" in sys.argv:
        print("PASS: intentional invalid models rejected:",self_test(data))
