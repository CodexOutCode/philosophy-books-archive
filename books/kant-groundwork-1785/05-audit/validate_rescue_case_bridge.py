#!/usr/bin/env python3
"""Offline evidence + propositional check of Hope/Duindam rescue case bridges.
NOT Kant exegesis independently approved, NOT categorical moral proof.
Do not run GitHub Actions / CI. Stdlib only.
Run in checkout: python books/kant-groundwork-1785/05-audit/validate_rescue_case_bridge.py --self-test
"""
import copy
import importlib.util
import itertools
import json
import sys
from pathlib import Path

BASE=Path(__file__).resolve().parent
DATA=BASE.parent/"03-comparisons"/"RESCUE-CASE-BRIDGE-TYPED-OBLIGATIONS-2026.json"
logic_spec=importlib.util.spec_from_file_location("ful_parser_for_rescue",BASE/"validate_ful_joint_willing.py")
engine=importlib.util.module_from_spec(logic_spec)
logic_spec.loader.exec_module(engine)
EXPECTED={f"RC{i}":i in {9,16} for i in range(1,17)}
SOURCE_KEYS={"KANT_AA398","KANT_AA424","HOPE2026","DUINDAM2025","JOHNSON2010","MIHAILOV2025","GALVIN2025","PORTMORE2026"}
GUARD_KEYS={"no_fifth_review_round","no_pilot_page_expansion","no_first_edition_image_upgrade","no_V008_page80_D3_upgrade",
"no_Hope_final_typeset_PDF_claim","no_Duindam_full_text_claim","no_Portmore_full_text_claim",
"no_Johnson_full_chapter_claim","no_auto_directed_right_from_token","no_perfect_duty_from_essential_case",
"no_moral_worth_from_visible_aid","no_actual_moral_deduction_from_logic",
"no_CI_or_Actions","no_independent_philosophy_acceptance"}

def variables(ast):
    if ast[0]=="var": return {ast[1]}
    if ast[0]=="not": return variables(ast[1])
    return variables(ast[1]) | variables(ast[2])

def formal_errors(f):
    out=[]
    try:
        ps=[engine.parse(x) for x in f["premises"]]
        target=engine.parse(f["conclusion"])
        names=sorted(set().union(*(variables(ast) for ast in ps+[target])))
        fails=[]
        for bits in itertools.product((False,True),repeat=len(names)):
            env=dict(zip(names,bits))
            if all(engine.evaluate(x,env) for x in ps) and not engine.evaluate(target,env):
                fails.append(env)
        is_valid=not fails
        if f.get("expected_entails") is not is_valid:
            out.append("actual truth table differs from expected flag")
        if is_valid:
            if f.get("conditional_logic_only_normative_bridge_unproved") is not True:
                out.append("conditional inference improperly promoted as moral proof")
        else:
            witness=f.get("witness")
            if not isinstance(witness,dict) or set(witness)!=set(names):
                out.append("missing or incomplete countervaluation")
            elif not (all(engine.evaluate(x,witness) for x in ps) and not engine.evaluate(target,witness)):
                out.append("countervaluation fails to refute inference")
    except (KeyError,TypeError,ValueError,IndexError) as err:
        out.append("invalid Boolean formula "+str(err))
    return out

def inspect(data):
    errors=[]
    if (data.get("schema_version")!="0.1" or data.get("unit_id")!="KG-P002"
        or data.get("status")!="cross_scope_open_not_philosophy_accepted"
        or data.get("primary_scope")!="AA 4:393-400"
        or data.get("main_pilot_anchor")!="AA4:398.08-27"
        or data.get("main_pilot_anchor_text_tier")!="Akademie_German_online_transcript_not_1785_facsimile"):
        errors.append("main pilot AA398 source, scope or accept status changed")
    sources=data.get("source_audit",[])
    d={x.get("id"):x for x in sources}
    if len(sources)!=8 or set(d)!=SOURCE_KEYS:
        errors.append("missing or repeated academic source identifiers")
    else:
        if (d["HOPE2026"].get("read_tier")!="university_accepted_manuscript_full_searchable_PDF_with_3_pages_visual_spotcheck_not_final_typeset"
            or d["HOPE2026"].get("pdf_pages_visual_checked_zero_based")!=[1,23,27]
            or d["HOPE2026"].get("full_published_pdf_checked") is not False):
            errors.append("Hope 2026 manuscript and visual evidence overstated")
        if (d["DUINDAM2025"].get("full_text_read") is not False
            or "search_index" not in d["DUINDAM2025"].get("read_tier","")):
            errors.append("Duindam 2025 index was falsely counted as full text")
        if (d["JOHNSON2010"].get("read_tier")!="publisher_chapter_summary_and_intro_only"
            or d["JOHNSON2010"].get("print_year")!=2010
            or d["JOHNSON2010"].get("online_year")!=2011):
            errors.append("Johnson summary and publication chronology overstated")
        if d["MIHAILOV2025"].get("read_tier")!="publisher_open_full_HTML_main_sections_not_PDF":
            errors.append("Mihailov evidentiary level misrepresented")
        if (d["PORTMORE2026"].get("read_tier")!="publisher_chapter_abstract_only"
            or d["PORTMORE2026"].get("author")!="Douglas W. Portmore"
            or d["PORTMORE2026"].get("editor")!="Mark Timmons"):
            errors.append("Portmore 2026 abstract or author/editor conflated")
        if any("original_print" not in d[k].get("read_tier","") for k in ["KANT_AA398","KANT_AA424"]):
            errors.append("AA4 digital transcription promoted to original facsimile")
    types=data.get("typed_terms",{})
    required={"IMPERFECT","PERFECT","TOKEN_REQUIRED","CLAIM_RIGHT","ACT","MORAL_WORTH","DUTY_MOTIVE",
              "DECL","ADOPT","EASY","URGENT","CAN","SAFE","NO_ALTERNATIVE","J","SAFE_METHOD","RESPECT","NEED"}
    if set(types)!=required:
        errors.append("disambiguated duty / rescue / motive types missing")
    cases=data.get("cases",[])
    if len(cases)!=6 or len({x.get("id") for x in cases})!=6 or any(
        x.get("kind")!="hypothetical_not_verified_normative_verdict" for x in cases):
        errors.append("thought experiments conflated with proven Kant moral outcomes")
    fixtures=data.get("logic_fixtures",[])
    by={x.get("id"):x for x in fixtures}
    if len(fixtures)!=16 or set(by)!=set(EXPECTED):
        errors.append("16 logic fixtures incomplete or duplicated")
    else:
        for k, expected in EXPECTED.items():
            if by[k].get("expected_entails") is not expected:
                errors.append(k+": flag changed")
            errors.extend(k+": "+msg for msg in formal_errors(by[k]))
    bridges=data.get("open_bridges",[])
    if len(bridges)!=8 or len({x.get("id") for x in bridges})!=8 or any(
        x.get("status")!="open" for x in bridges):
        errors.append("philosophical question falsely closed")
    guards=data.get("guards",{})
    if set(guards)!=GUARD_KEYS or any(v is not True for v in guards.values()):
        errors.append("version, evidence, no-CI or philosophy guard missing")
    return errors

def self_test(original):
    assert not inspect(original), inspect(original)
    mistakes=[
      ("falsify original 1785 image",lambda d:d["guards"].update(no_first_edition_image_upgrade=False)),
      ("declare philosophical pass",lambda d:d.update(status="accepted")),
      ("expand original pilot",lambda d:d.update(primary_scope="AA 4:393-424")),
      ("invent Hope final PDF",lambda d:d["source_audit"][2].update(full_published_pdf_checked=True)),
      ("invent Duindam full text",lambda d:d["source_audit"][3].update(full_text_read=True)),
      ("invent Johnson full chapter",lambda d:d["source_audit"][4].update(read_tier="chapter_full")),
      ("promote Portmore source",lambda d:d["source_audit"][7].update(read_tier="full_oxford_chapter")),
      ("wrong Portmore author",lambda d:d["source_audit"][7].update(author="Mark Timmons")),
      ("pretend duty kind equals token",lambda d:d["typed_terms"].pop("IMPERFECT")),
      ("reverse false entailment",lambda d:d["logic_fixtures"][1].update(expected_entails=True)),
      ("erase witness",lambda d:d["logic_fixtures"][2].pop("witness")),
      ("corrupt witness",lambda d:d["logic_fixtures"][3].update(witness={"ACT":True,"MORAL_WORTH":True})),
      ("remove bridge warning",lambda d:d["logic_fixtures"][8].pop("conditional_logic_only_normative_bridge_unproved")),
      ("upgrade hypothetical to fact",lambda d:d["cases"][0].update(kind="moral_verdict_proved")),
      ("close G2",lambda d:d["open_bridges"][0].update(status="accepted")),
      ("enable Actions",lambda d:d["guards"].update(no_CI_or_Actions=False)),
    ]
    for label,change in mistakes:
        mutant=copy.deepcopy(original);change(mutant)
        assert inspect(mutant), "failed to detect false claim: "+label
    return len(mistakes)

if __name__=="__main__":
    model=json.loads(DATA.read_text(encoding="utf-8"))
    mistakes=inspect(model)
    if mistakes:
        for x in mistakes:print("FAIL:",x,file=sys.stderr)
        sys.exit(1)
    print("PASS: 16 formula fixtures, 14 witness valuations, 8 sources, 8 open bridges. No CI.")
    if "--self-test" in sys.argv:
        print("PASS: rejected deliberate false-claim mutations:",self_test(model))
