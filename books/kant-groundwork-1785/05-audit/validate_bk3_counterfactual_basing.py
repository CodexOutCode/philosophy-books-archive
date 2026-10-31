#!/usr/bin/env python3
"""Offline static, falsification-first checks for BK3 counterfactual evidence.
No external I/O except local JSON; no CI, no psychological 'mind reading'.
"""
import copy
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "03-comparisons" / "BK3-COUNTERFACTUAL-BASING-EVIDENCE-PROTOCOL-2026.json"

def validate(d):
    s=d["scope"]
    assert d["schema_version"] == "1.14"
    assert d["research_status"] == "AUTHOR_STUDY_OPEN"
    options=d["proof_target_protocol"]["options"]
    assert {x["id"] for x in options} == {"K_DEED","K_ACTION_QUA_MAXIM","K_END_WITHIN_PLAN"}
    assert all(x["attribution"]=="RESEARCHER_FORMALIZATION_UNSETTLED" for x in options)
    assert "NO_VERDICT" in d["proof_target_protocol"]["if_unresolved"]
    hybrid=d["keeling_hybrid_protocol"]
    assert hybrid["conjunction_required"] is True
    assert hybrid["explicit_conscious_rehearsal_required"] is False
    assert hybrid["apparent_vs_objective_reason_separated"] is True
    assert (s["primary_pilot"],s["main_card"]) == ("AA4:393-400","KG-P002 AA4:397-400")
    assert s["kant_1785_facsimile_newly_checked"] is False
    assert s["v008_both_editions_imaged"] is False
    assert s["github_actions_ci_executed"] is False
    assert s["independent_philosophical_proofs_passed"] == 0
    assert s["proof_obligations_total"] == 7

    original=d["original_1786_print_visual_audit"]
    assert original["status"]=="1786_SECOND_EDITION_PRINT12_16_VISUAL_DIRECT_1785_FIRST_EDITION_PAGES_NOT_VERIFIED"
    assert original["unit"]=="WUNIT_U01"==d["gw_value_transmission_audit"]["target_action_unit_id"]
    assert original["maxim"]=="MAX_WUNIT_U01"==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    assert original["main_pilot"]=="AA4:393-400" and original["cross_AA401_only"] is True
    second=original["edition1786"]
    assert second["issued"]=="Riga Johann Friedrich Hartknoch 1786 Zweyte Auflage"
    assert second["book_record"]=="https://digital.ub.uni-paderborn.de/eab/content/titleinfo/8074371"
    assert second["first_section_pdf"]=="https://digital.ub.uni-paderborn.de/download/pdf/8078921.pdf"
    assert second["pdf_page_count"]==25
    assert second["original_print_pages_directly_viewed"]==[12,13,14,15,16]
    assert second["pdf_zero_pages_directly_screenshotted"]==[12,13,14,15,16]
    assert second["selected_pages_witness_tier"]=="1786_SECOND_EDITION_ORIGINAL_PRINT_DIRECT_PAGE_IMAGES"
    assert second["complete_1786_book_collated"] is False
    first=original["edition1785"]
    assert first["id"]=="bsb10926990"
    assert first["catalog_year"]==1785
    assert first["catalog_vd18"]=="14482908"
    assert first["matching_original_print_page_images_seen"] is False
    assert first["accessible_catalog_only_not_same_as_facsimile_visual"] is True
    assert first["two_original_editions_side_by_side_completed"] is False
    pages=original["print_page_anchors"]
    assert len(pages)==5 and [x["page"] for x in pages]==[12,13,14,15,16]
    assert pages[2]["seen"]=="IF_FROM_DUTY_FORMAL_GROUND_MATERIAL_WITHDRAWN_THIRD_PROPOSITION_P14_END_INCOMPLETE_RESPECT_SENTENCE"
    assert "MAXIME_SUBJECTIVE_NOTE" in pages[3]["seen"]
    syn=original["verified_syntax"]
    assert all(v is True for k,v in syn.items() if k not in ["first_1785_corresponding_pages_visual","historic_Kant_W_verdict"])
    assert syn["first_1785_corresponding_pages_visual"] is False
    assert syn["historic_Kant_W_verdict"]=="OPEN"
    assert len(original["forbidden_inferences"])==10
    assert {z["id"] for z in original["forbidden_inferences"]}=={f"ORIG_B{i:02}" for i in range(1,11)}
    assert all(z["reject"] is True for z in original["forbidden_inferences"])
    assert original["independent_philosophical_proofs_accepted"]==0


    mx=d["aa400_maxim_law_positive_selection_audit"]
    assert mx["status"]=="KANT_AA399_400_D1_TEXT_AND_KAHN2026_DIRECT_SEMANTIC_CLASH_HISTORICAL_EXEGESIS_OPEN"
    assert mx["eval_unit_id"]=="WUNIT_U01"==d["gw_value_transmission_audit"]["target_action_unit_id"]
    assert mx["actual_maxim_id"]=="MAX_WUNIT_U01"==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    assert len(mx["source_anchors"])==7
    anchor_ids={a["id"]:a for a in mx["source_anchors"]}
    assert set(anchor_ids)=={"KANT_MAXIM_SECOND_THESIS","KANT_PRIOR_FORMAL_MATERIAL","KANT_AA400_RESPECT_SELECTION_SCOPE","KANT_AA400_FROM_DUTY_EXCLUSION","KANT_AA400_MAXIM_FOOTNOTE","KAHN_SEC1_110_115","KAHN_SEC1_124_128"}
    assert anchor_ids["KANT_AA400_MAXIM_FOOTNOTE"]["claim"]=="MAXIM_SUBJECTIVE_PRINCIPLE_OF_VOLITION_PRACTICAL_LAW_OBJECTIVE_PRINCIPLE"
    assert anchor_ids["KANT_AA400_FROM_DUTY_EXCLUSION"]["claim"]=="ACTION_FROM_DUTY_ABSTRACTS_ALL_INFLUENCE_OF_INCLINATION_IN_WILL_DETERMINATION"
    assert anchor_ids["KAHN_SEC1_110_115"]["claim"]=="MERE_PERMISSIBILITY_SECONDARY_DUTY_MAXIM_MUST_CONTAIN_NON_DUTY_POSITIVE_MOTIVE_ALSO_REAL_LAW_LIMIT"
    dictionary=mx["kant_concept_dictionary"]
    assert len(dictionary)==6
    assert dictionary["MAXIME"]["function"]=="SUBJECTIVE_PRINCIPLE_OF_VOLITION"
    assert dictionary["MAXIME"]["equals_objective_law_by_definition"] is False
    assert dictionary["PRAKTISCHES_GESETZ"]["function"]=="OBJECTIVE_PRACTICAL_PRINCIPLE"
    assert dictionary["PRAKTISCHES_GESETZ"]["equals_personal_maxim_by_definition"] is False
    assert dictionary["PRINCIP_DES_WOLLENS"]["identical_word_to_BESTIMMUNGSGRUND"] is False
    assert dictionary["TRIEBFEDER_APOSTERIORI"]["identical_to_every_feeling"] is False
    assert dictionary["FORMELLES_PRINCIP_APRIORI"]["holds_unconditionally_for_any_live_gate"] is False
    logic=mx["kant_logic"]
    assert logic["antecedent"]=="ACTION_AUS_PFLICHT"
    assert logic["consequent"]=="WILL_DETERMINED_BY_FORMAL_PRINCIPLE_WITH_MATERIAL_PRINCIPLE_WITHDRAWN"
    assert logic["converse_permission_gate_to_aus_pflicht"] is False
    assert logic["AA400_29_33_inclination_influence_exclusion_strict_not_a_decorative_veto"] is True
    assert logic["cannot_identity_maxim_with_objective_practical_law"] is True
    km=mx["kahn_actual_mixed_maxim"]
    assert km["is_merely_permitted"] is True
    assert km["real_law_gate"]=="TRUE_STIPULATED"
    assert km["requires_other_than_duty_positive_motive"]=="KAHN_2026_SEC1_EXPLICIT"
    assert km["positive_motive"]=="FRIENDSHIP_SELECTS_A_OVER_B"
    assert km["pos_motive_in_actual_maxim"]=="TRUE_STIPULATED"
    assert km["priority_of_law_over_positive_friendship"]=="TRUE_STIPULATED"
    assert km["positive_motive_reduced_to_just_affect"] is False
    assert km["strict_AA400_worth_for_whole_optional_a"]=="OPEN_HISTORICAL_KANT"
    roles={z["id"]:z for z in mx["friendship_role_types"]}
    assert set(roles)=={"F_AFFECT","F_END","F_POSITIVE_SELECTOR","F_ULTIMATE_AUTHORITY"}
    assert roles["F_POSITIVE_SELECTOR"]["U01"]=="TRUE_STIPULATED"
    assert roles["F_ULTIMATE_AUTHORITY"]["U01"]=="FALSE_STIPULATED"
    views={z["id"]:z for z in mx["rival_readings"]}
    assert set(views)=={"H_STRICT_ENTIRE_ACTION","H_INTEGRATED_PRIORITY"}
    assert all(z["status"]=="OPEN_HISTORICAL" for z in views.values())
    assert len(mx["no_conclusion_without"])==4
    assert all(z["status"]=="OPEN" for z in mx["no_conclusion_without"])
    assert len(mx["non_inferences"])==14
    assert {z["id"] for z in mx["non_inferences"]}=={f"MAXIM_B{i:02}" for i in range(1,15)}
    assert all(z["reject"] is True for z in mx["non_inferences"])
    assert mx["historical_kant_verdict"]=="OPEN"
    assert mx["independent_philosophical_acceptance"] is False
    assert mx["first_1785_v008_original_edition_facsims_unchecked"] is True


    ee=d["aa401_effect_causation_vs_action_necessity_audit"]
    assert ee["status"]=="AUTHOR_PRIMARY_KANT_D1_AND_WOOD_2008_CH2_NEW_SECTION4_READING_HISTORICAL_KANT_VERDICT_OPEN"
    assert ee["target_action_unit_id"]=="WUNIT_U01"==d["gw_value_transmission_audit"]["target_action_unit_id"]
    assert ee["target_maxim_id"]=="MAX_WUNIT_U01"==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    scope_ee=ee["scope"]
    assert scope_ee["main"]=="AA4:393-400 KG-P002"
    assert scope_ee["cross_passage"]=="AA4:401.01-16 AND AA401_RESPECT_NOTE"
    assert scope_ee["AA4_401_is_not_added_as_new_main_pilot_card"] is True
    assert scope_ee["first_1785_facsimile"]=="NOT_VERIFIED"
    assert scope_ee["v008_both_editions_facsimile"]=="NOT_VERIFIED"
    assert len(ee["primary_text_anchors"])==8
    anchor_map={z["id"]:z for z in ee["primary_text_anchors"]}
    assert anchor_map["AA401_OTHER_CAUSES"]["locator"]=="AA4:401.03-10"
    assert anchor_map["AA401_OTHER_CAUSES"]["proposition"]=="EXPECTED_EFFECTS_COULD_BE_CAUSED_BY_OTHER_CAUSES_WITHOUT_THE_WILL_OF_A_RATIONAL_BEING_BEING_NEEDED_FOR_THESE_EFFECTS"
    assert anchor_map["AA401_LAW_AS_WILL_GROUND"]["locator"]=="AA4:401.11-16"
    assert anchor_map["AA400_THIRD_PROPOSITION"]["proposition"]=="DUTY_IS_NECESSITY_OF_ACTION_FROM_RESPECT_FOR_LAW_NOT_EXPLICIT_BEHAVIOR_ABSENCE_COUNTERFACTUAL"
    wd=ee["source_wood2008"]
    assert wd["printed_pages_newly_read"]==[35,36,37,38]
    assert wd["printed_pages_newly_visually_checked"]==[35,38]
    assert wd["pdf_zero_based_pages_visually_checked"]==[54,57]
    assert wd["not_wood_2014_OUP_section_1_5"] is True
    assert wd["philosophical_reading_not_independent_first_edition_collation"] is True
    assert len(wd["claims"])==3
    assert {z["id"] for z in wd["claims"]}=={"WOOD35_RATIONAL_MORAL_FEELING","WOOD36_RATIONAL_DESIRE","WOOD38_EMPIRICAL_SYMPATHY"}
    ps={z["id"]:z for z in ee["necessity_predicates"]}
    assert set(ps)=={"NC","NB","NX","NE"}
    assert ps["NC"]["U01"]=="TRUE_STIPULATED_REAL_GATE"
    assert ps["NB"]["U01"]=="UNDETERMINED"
    assert ps["NX"]["U01"]=="UNDETERMINED"
    assert ps["NE"]["subject"]=="EXPECTED_EFFECT_OUTCOME_NOT_ACTION_TOKEN"
    assert ps["NE"]["U01"]=="AA401_GENERAL_POSSIBILITY_NOT_THIS_U01_OUTCOME_MEASURED"
    assert ps["NE"]["predicate"]=="EXPECTED_EFFECT_COULD_BE_PRODUCED_BY_OTHER_CAUSES"
    assert len(ee["independently_rejected_inferences"])==12
    assert {z["id"] for z in ee["independently_rejected_inferences"]}=={f"EFFECT_B{i:02}" for i in range(1,13)}
    assert all(z["reject"] is True for z in ee["independently_rejected_inferences"])
    assert len(ee["logical_scope_guards"])==8
    assert all(z is True for z in ee["logical_scope_guards"].values())
    out={z["id"]:z for z in ee["outstanding"]}
    assert set(out)=={"NE_OUTCOME_TYPE","WOOD_NB_FROM_KANT","KAHN_NC_TO_FORMAL","U01_FRIENDSHIP_REASON_TYPE"}
    assert out["NE_OUTCOME_TYPE"]["status"]=="TEXT_SUPPORTED_ONLY"
    assert all(out[k]["status"]=="OPEN" for k in ["WOOD_NB_FROM_KANT","KAHN_NC_TO_FORMAL","U01_FRIENDSHIP_REASON_TYPE"])
    assert ee["no_independent_philosophical_acceptance"] is True
    assert ee["historical_kant_verdict"]=="OPEN"
    assert ee["author_side_evidence_status"]=="TEXT_CHECKED_NOT_1785_VISUAL_COLLATION"


    nn=d["wood_kahn_direct_reply_and_necessity_audit"]
    assert nn["audit_status"]=="AUTHOR_PRIMARY_TEXT_ARGUMENT_EXAMINED_HISTORICAL_KANT_NOT_RESOLVED"
    assert nn["target_action_unit_id"]=="WUNIT_U01"==d["gw_value_transmission_audit"]["target_action_unit_id"]
    assert nn["target_maxim_id"]=="MAX_WUNIT_U01"==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    assert len(nn["research_sources"])==5
    assert {r["key"] for r in nn["research_sources"]}=={"WOOD_P41_42","KAHN_2026_SEC3_NOTE53","WOOD_P26_27","KANT_AA397","KANT_AA400"}
    edge=nn["direct_citation_edge"]
    assert edge["citing"]=="KAHN2026" and edge["cited"]=="WOOD2008"
    assert edge["cited_printed_page"]==42 and edge["citation_note"]==53
    assert edge["response_location"]=="KAHN_2026_SEC3_PARAS254_258"
    assert edge["target_scope"]=="CENTRALITY_AND_GOODWILL_VALUE_RELATION_NOT_A_POINT_BY_POINT_REFUTATION_OF_WOOD_PP26_27_SELF_CONSTRAINT"
    assert edge["a_direct_textual_disagreement"] is True
    assert edge["later_author_kahn_responds_to_earlier_wood"] is True
    assert edge["earlier_author_wood_replied_to_future_kahn"] is False
    assert edge["kahn_note6_also_pos_refers_to_wood2008_chapter2"] is True
    ns={r["id"]:r for r in nn["formalized_necessities"]}
    assert set(ns)=={"NC","NB","NX"}
    assert ns["NC"]["symbol"]=="N_C(g,m)" and ns["NC"]["U01"]=="TRUE_STIPULATED_REAL_GATE"
    assert ns["NB"]["symbol"]=="N_B(g,a)" and ns["NB"]["U01"]=="UNDETERMINED"
    assert ns["NX"]["symbol"]=="N_X(g,a)" and ns["NX"]["U01"]=="UNDETERMINED"
    neq={r["id"]:r for r in nn["non_entailments"]}
    assert set(neq)=={"NC_NOT_NB","NB_NOT_NC","NB_NOT_NX","NOT_OPPOSING_IMPULSE"}
    assert all(r["valid"] is True for r in neq.values())
    same=nn["same_unit_guard"]
    assert same["actual_action_unit_id"]=="WUNIT_U01" and same["actual_maxim_id"]=="MAX_WUNIT_U01"
    assert same["actual_law_priority"]=="TRUE_STIPULATED"
    assert same["friendship_selects_a_among_permitted"]=="TRUE_STIPULATED"
    assert same["normative_maxim_necessity_NC"]=="TRUE_STIPULATED"
    assert same["outward_behavior_necessity_NB"]=="UNDETERMINED"
    assert same["actual_self_constraint_NX"]=="UNDETERMINED"
    assert same["cannot_delete_constitutive_law_and_preserve_identical_actual_maxim"] is True
    assert same["wood2008_optional_scope"]=="OPEN" and same["kant_AA400_choice_ground"]=="OPEN"
    bridges={r["id"]:r for r in nn["the_two_rival_bridges"]}
    assert set(bridges)=={"WOOD_W2","KAHN_K2","WOOD_KAHN_DIRECT_DIALOGUE_EXEGETICAL_SCOPE"}
    assert bridges["WOOD_W2"]["status"]=="OPEN" and bridges["KAHN_K2"]["status"]=="OPEN"
    assert bridges["WOOD_KAHN_DIRECT_DIALOGUE_EXEGETICAL_SCOPE"]["status"]=="RESTRICTED_AND_VERIFIED"
    assert len(nn["false_inferences"])==13
    assert {r["id"] for r in nn["false_inferences"]}=={f"N_B{i:02}" for i in range(1,14)}
    assert all(r["reject"] is True for r in nn["false_inferences"])
    assert nn["independent_philosophical_acceptance"] is False
    assert nn["historical_kant_verdict"]=="OPEN"
    assert nn["independently_accepted_philosophical_proofs"]==0


    wp=d["wood_primary_self_constraint_audit"]
    assert wp["schema_version"]=="1.0"
    assert wp["target_action_unit_id"]=="WUNIT_U01"==d["gw_value_transmission_audit"]["target_action_unit_id"]
    assert wp["target_actual_maxim_id"]=="MAX_WUNIT_U01"==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    assert wp["epistemic_status"]=="PRIMARY_AUTHOR_WOOD_OTHER_BOOK_2008_NOT_WOOD2014_SECTION1_5_AND_NOT_KANT_V008_D3"
    ws=wp["source"]
    assert ws["chapter"]=="2 Moral Worth"
    assert ws["actually_read_printed_pages"]=="25-34 CONTINUOUS EXTRACTED PROSE PLUS SELECTED PRINTED PAGE SCREENSHOTS"
    assert ws["visually_checked_printed_pages"]==[24,26,27,28,30,33,34]
    assert ws["corresponding_pdf_zero_based"]==[43,45,46,47,49,52,53]
    assert ws["hosting"]=="THIRD_PARTY_HOSTED_CAMBRIDGE_TYPESET_BOOK_PDF_NOT_PUBLISHER_OFFICIAL_FREE_FULLTEXT"
    assert ws["copyright_page_year"]==2008 and ws["copyright_page_first_published"]==2008
    assert ws["cambridge_core_index_print_year"]==2007
    assert ws["publication_year_metadata_discrepancy_open"] is True
    assert ws["wood2014_1_5_actual_text_unavailable"] is True
    assert ws["screenshot_required_and_done_in_web"] is True
    assert ws["copied_copyright_text_into_repo"] is False
    claims={z["id"]:z for z in wp["source_claims"]}
    assert len(claims)==7 and set(claims)=={f"WOOD08_S{i}" for i in range(1,8)}
    assert claims["WOOD08_S2"]["claim"]=="NO_SUFFICIENT_SELF_INTERESTED_OR_EMPIRICAL_INCLINATION_NEEDED_FOR_FROM_DUTY"
    assert claims["WOOD08_S3"]["claim"]=="COUNTERVAILING_INCLINATION_OFTEN_BUT_NOT_ALWAYS_PRESENT"
    assert claims["WOOD08_S6"]["claim"]=="GOOD_WILL_WITH_INCLINATIONS_CAN_EXIST_WHEN_NO_STRICT_SPECIAL_W"
    assert len(wp["direct_philosophical_clashes"])==3
    assert all(z["status"]=="OPEN" for z in wp["direct_philosophical_clashes"])
    x=wp["action_identity_and_counterfactual"]
    assert x["actual_action_unit_id"]=="WUNIT_U01"
    assert x["actual_maxim_id"]=="MAX_WUNIT_U01"
    assert x["actual_duty_gate_stipulated"] is True
    assert x["friendship_selects_a_among_permitted"] is True
    assert x["motive_sufficiency_for_outer_event_absent_gate"]=="UNDETERMINED"
    assert x["same_action_as_willed_if_constitutive_gate_removed"]=="NOT_PRESUMED"
    assert x["wood2008_required_action_exegesis_generalizes_to_optional"]=="OPEN"
    assert x["wood2008_strict_w_u01"]=="NOT_ESTABLISHED"
    assert x["wood_counterinclination_necessary"]=="NO_IN_WOOD2008_EXPLICITLY_OFTEN_NOT_ALWAYS"
    assert x["kant_strict_w_u01"]=="OPEN"
    assert wp["necessary_vs_sufficient"][1]["status"]=="NOT_VALID_FOR_WOOD_2008_UNCONDITIONALLY"
    assert len(wp["forbidden_inferences"])==12 and all(z["reject"] is True for z in wp["forbidden_inferences"])
    assert len(wp["outstanding"])==4 and all(z["status"]=="OPEN" for z in wp["outstanding"])
    assert wp["historical_kant_accepted"] is False
    assert wp["independent_philosophical_acceptance"] is False


    wc=d["wood_value_categories_audit"]
    assert wc["status"]=="SOURCE_PP19_CUTOFF_CORRECTED_WITH_INDEPENDENT_SIGNED_BOOK_REVIEW"
    assert wc["evaluated_action_unit_id"]==d["respect_necessity_and_basing_audit"]["action_unit_id"]=="WUNIT_U01"
    assert wc["actual_maxim_id"]==d["respect_necessity_and_basing_audit"]["actual_maxim_id"]=="MAX_WUNIT_U01"
    assert wc["verified_printed_pages"]==[13,14,15,16,17,18,19]
    assert wc["preview_pdf_page_indices_zero_based"]==[29,30,31,32,33,34,35]
    assert wc["complete_chapter_read"] is False
    assert wc["acting_from_duty_section_1_5_read"] is False
    assert wc["source_tier"]=="PAGEPLACE_OUP_TYPESET_BOOK_PREVIEW_PRINTED_13_19_DIRECT_VISUAL_AND_TEXT; OUP_ABSTRACT_ONLY_SECTION_1_5; NDPR_REVIEW_SECONDARY"
    assert wc["source_page_scope"]["1_5"]=="BEGINS_PRINT_21_NOT_IN_PREVIEW"
    vt=wc["moral_value_type_system"]
    assert vt["special_W_WOOD"]=="A_DISTINCT_KIND_OF_MORAL_VALUE_NOT_A_CONTINUOUS_SCALE"
    assert vt["special_W_KAHN_U01"]=="CONDITIONALLY_YES_C_AND_ACTUAL_SECONDARY_F_K_STIPULATED"
    assert vt["special_W_HERMAN_U01"]=="NO_STRICT_W_FOR_MERELY_PERMITTED_WHOLE_VISIT_WITH_POSSIBLE_VIRTUE"
    assert vt["merit_verdienst"]=="OPEN_NEEDS_MORE_THAN_PERMISSION_EG_BENEFIT_DIFFICULTY_NORMATIVE_STATUS"
    assert vt["overall_action_moral_goodness"]=="NOT_IDENTIFIED_AS_ONE_COMPARABLE_NUMERIC_TOTAL"
    aa={t["id"]:t for t in wc["assertions"]}
    assert set(aa)=={"WOOD_W1","WOOD_W2","WOOD_W3","WOOD_W4","WOOD_W5","WOOD_W6"}
    assert aa["WOOD_W5"]["verification"]=="PUBLISHER_ABSTRACT_NOT_SECTION_1_5_BODY"
    assert aa["WOOD_W4"]["verification"]=="AUTHOR_TEXT_AND_PRINTED_PAGE_VISUAL; MS_PASSSAGE_NOT_INDEPENDENTLY_RECHECKED"
    assert len(wc["inference_blocks"])==16
    assert {x["id"] for x in wc["inference_blocks"]}=={f"WOOD_B{i:02}" for i in range(1,17)}
    assert all(x["reject"] is True for x in wc["inference_blocks"])
    assert wc["full_motive_theory_resolution"]=="OPEN_WOOD_2014_1_5_NOT_AVAILABLE_IN_THIS_PREVIEW"
    assert wc["independently_accepted_philosophical_proofs"]==0
    assert wc["independent_philosophical_acceptance"] is False

    assert wc["assertions"][-1]["id"]=="WOOD_W6"
    assert wc["assertions"][-1]["verification"]=="AUTHOR_TEXT_AND_PRINTED_PAGE_VISUAL"
    correction=wc["source_cutoff_correction"]
    assert correction["old_claim"]=="PDF_PREVIEW_ENDS_PRINTED_P18"
    assert correction["new_verified_cutoff"]=="PDF_PREVIEW_INCLUDES_PRINTED_P19_PDF_ZERO_BASED_PAGE_35"
    assert correction["original_claim_was_wrong"] is True
    assert correction["printed_p20_or_section_1_5_directly_available"] is False
    review=wc["ripstein_review"]
    assert review["author"]=="Arthur Ripstein"
    assert review["source_tier"]=="SIGNED_SCHOLARLY_BOOK_REVIEW_SECONDARY_NOT_WOOD_CHAPTER_TEXT"
    assert review["describes_wood_ground"]=="SELF_CONSTRAINT_WHEN_NONMORAL_MOTIVES_DO_NOT_SUFFICE_FOR_THE_DUTIFUL_ACT"
    assert review["reviewed_book_full_text_claim"] is False
    assert review["not_proof_that_wood_exegesis_is_true"] is True
    assert review["reviewer_is_not_project_independent_blind_reviewer"] is True
    check=wc["self_constraint_vs_priority"]
    assert check["analyzed_action_unit_id"]=="WUNIT_U01"
    assert check["analyzed_actual_maxim_id"]=="MAX_WUNIT_U01"
    assert check["actual_moral_gate"]=="STIPULATED_TRUE_IN_U01"
    assert check["friendship_selects_a_over_other_permitted_option"]=="STIPULATED_TRUE_IN_U01"
    assert check["friendship_sufficient_for_a_absent_law_gate"]=="NOT_ESTABLISHED"
    assert check["actual_countervailing_reason_to_violate_duty"]=="NOT_STIPULATED"
    assert check["actual_self_constraint_against_sufficient_countervailing_reason"]=="UNDETERMINED"
    assert check["wood_view_U01_strict_W"]=="OPEN_REVIEW_IMPLICATION_NOT_AUTHOR_FULL_TEXT_VERDICT"
    assert check["AA400_historical_verdict"]=="OPEN"
    assert check["normative_priority_not_identical_actual_overcoming"] is True
    assert check["positive_friendship_selection_not_entail_unconditionally_sufficient"] is True
    assert len(wc["open_wood_kahn_bridges"])==4
    assert {x["id"] for x in wc["open_wood_kahn_bridges"]}=={"WOOD_BRIDGE_W1","KAHN_BRIDGE_K1","GOODWILL_BRIDGE_S","GOODWILL_BRIDGE_V"}
    assert all(x["status"]=="OPEN" for x in wc["open_wood_kahn_bridges"])



    rr=d["respect_necessity_and_basing_audit"]
    assert rr["status"]=="AUTHOR_SOURCE_READING_AND_DIALECTICAL_TEST_OPEN"
    assert rr["action_unit_id"]=="WUNIT_U01"==d["unit_locked_triple_valuation"]["rows"][0]["eval_unit_id"]
    assert rr["actual_maxim_id"]=="MAX_WUNIT_U01"==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    assert rr["historical_exegesis_concluded"] is False
    assert rr["independent_philosophical_acceptance"] is False
    stages={x["id"]:x for x in rr["stages"]}
    assert set(stages)=={"R0_COGNITION","R1_ELICITATION","R2_ACTUAL_BASING","R3_FORMAL_GROUND","R4_DERIVATIVE_SPECIAL_W"}
    assert stages["R1_ELICITATION"]["evidence_ceiling"]=="MOTIVE_ELICITED_NOT_YET_ACTUAL_BASING"
    assert stages["R2_ACTUAL_BASING"]["U01"]=="ACTUAL_SECONDARY_GATE_STIPULATED_TRUE"
    assert stages["R3_FORMAL_GROUND"]["U01"]=="OPEN"
    assert stages["R4_DERIVATIVE_SPECIAL_W"]["U01"]=="THEORY_DEPENDENT_UNSETTLED_HISTORICAL"
    transitions={x["id"]:x for x in rr["transitions"]}
    assert set(transitions)=={"T01_COG_TO_ELICITED","T12_ELICITED_TO_BASED","T23_BASED_TO_FORMAL","T34_FORMAL_TO_VALUE"}
    assert transitions["T01_COG_TO_ELICITED"]["author_claim"]=="KAHN_2026_SECTION2_1_NECESSARY_SYNTHETIC_CONNECTION"
    assert transitions["T12_ELICITED_TO_BASED"]["author_claim"]=="NOT_ASSERTED_AS_UNCONDITIONAL_BY_KAHN"
    assert all(t["AA401_solely_entails"] is False and t["one_way_without_assumptions"] is False for t in transitions.values())
    assert transitions["T23_BASED_TO_FORMAL"]["status"]=="BRIDGE_S_OPEN"
    assert transitions["T34_FORMAL_TO_VALUE"]["status"]=="BRIDGE_V_HISTORICAL_OPEN"
    dist=rr["distinction_checks"]
    assert len(dist)==11 and all(v is True for v in dist.values())
    wood=rr["wood_2014"]
    assert wood["source_tier"]=="PRINTED_PP13_19_VISUALLY_VERIFIED_PAGEPLACE_PREVIEW_PLUS_OUP_ABSTRACT_FOR_SECTION_1_5"
    assert wood["preview_printed_pages_checked"]=="13-19"
    assert wood["preview_zero_based_pdf_pages"]==[29,30,31,32,33,34,35]
    assert wood["source_scope_correction"]=="SOURCE_UPGRADE_PP13_19_AFTER_CORRECTING_PREVIOUS_CUTOFF_ERROR; SECTION_1_5_PP21_PLUS_NOT_READ"
    assert len(wood["newly_verified_claims"])==6
    assert wood["philosophical_details_unverified"] is True
    assert wood["not_direct_rebuttal_of_kahn_2026"] is True
    assert len(wood["abstract_warnings"])==2
    assert len(rr["forbidden_inferences"])==12 and all(x["reject"] is True for x in rr["forbidden_inferences"])
    assert len(rr["references"])==5
    assert rr["source_status"]=="KAHN_FULL_HTML_AND_KANT_D1_ACTUALLY_READ; WOOD2014_OFFICIAL_ABSTRACT_ONLY"


    exclusion=d["aa400_exclusion_selection_audit"]
    assert exclusion["status"]=="AUTHOR_SIDE_D1_MICROEXEGESIS_OPEN"
    assert exclusion["eval_unit_id"]=="WUNIT_U01"
    assert exclusion["actual_maxim_id"]=="MAX_WUNIT_U01"
    assert exclusion["eval_unit_id"]==d["gw_value_transmission_audit"]["target_action_unit_id"]
    assert exclusion["actual_maxim_id"]==d["gw_value_transmission_audit"]["target_actual_maxim_id"]
    assert exclusion["historical_kant_resolution"]=="OPEN"
    textual={x["id"]:x for x in exclusion["textual_anchors"]}
    assert set(textual)=={"AA400_FORMAL","AA400_AUSCHLUSS","AA400_MAXIM_NOTE","AA401_BESTIMMUNG","AA401_RESPECT_NOTE","KAHN_MOTIVE","KAHN_WORTH"}
    assert textual["AA400_AUSCHLUSS"]["AA_lines"]=="25-33"
    assert "wenigstens" in textual["AA400_AUSCHLUSS"]["snippet"]
    assert textual["AA401_RESPECT_NOTE"]["claim"]=="RESPECT_IS_EFFECT_OF_LAW_ON_SUBJECT_NOT_ORIGIN_OF_LAW"
    assert len(exclusion["levels"])==3
    l={x["id"]:x for x in exclusion["levels"]}
    assert set(l)=={"L0_ADMISSIBILITY","L1_SELECTION","L2_INTEGRATED_MAXIM"}
    assert l["L0_ADMISSIBILITY"]["law_role"]=="LIVE_NORMATIVE_PRIORITY_STIPULATED"
    assert l["L1_SELECTION"]["law_role"]=="PERMISSIBILITY_UNDERDETERMINES_A_VS_B"
    assert l["L2_INTEGRATED_MAXIM"]["evidential_status"]=="KAHN_STRONGEST_AUTHOR_SIDE_RECONSTRUCTION_NOT_HISTORICALLY_SETTLED"
    options={x["id"]:x for x in exclusion["permission_alternatives"]}
    assert set(options)=={"a","b","c"}
    assert options["a"]["permission"]=="PERMITTED_STIPULATED" and options["a"]["actual_choice"] is True
    assert options["b"]["permission"]=="PERMITTED_STIPULATED" and options["b"]["actual_choice"] is False
    assert options["c"]["permission"]=="FORBIDDEN_STIPULATED"
    assert exclusion["deontic_mode"]=="MERELY_PERMITTED"
    logic=exclusion["discriminative_deductions"]
    assert logic["permission_a_and_b_does_not_entail_law_selects_a"] is True
    assert logic["inability_to_select_a_among_allowed_does_not_entail_gate_inert"] is True
    assert logic["live_gate_does_not_entail_aa400_ground_for_whole_a"] is True
    assert logic["strict_aa400_compatibility_with_secondary_friendship_open"] is True
    assert logic["historically_proven_for_kahn"] is False
    respect=exclusion["respect_direction"]
    assert respect["respect"]=="SUBJECTIVE_EFFECT_OF_LAW_NOT_CAUSE_OF_LAW"
    assert respect["respect_can_have_motivational_role"] is True
    assert respect["mere_self_report_respect_proves_law_ground"] is False
    assert len(exclusion["exegesis_rivals"])==3
    assert {r["id"] for r in exclusion["exegesis_rivals"]}=={"R_STRICT_SCOPE","R_INTEGRATED_PRIORITY","R_AGNOSTIC"}
    assert len(exclusion["forbidden_inferences"])==10
    assert all(x["reject"] is True for x in exclusion["forbidden_inferences"])
    assert exclusion["independent_philosophical_acceptance"] is False

    syntactic=exclusion["syntactic_scope_guard"]
    respect_unit=syntactic["respect_object_unit"]
    duty_unit=syntactic["from_duty_unit"]
    regression=syntactic["regressive_unit"]
    candidate=syntactic["integrated_maxim_candidate"]
    assert respect_unit["anchor"]=="AA4:400.25-29"
    assert respect_unit["grammatical_predicate"]=="CAN_BE_OBJECT_OF_RESPECT_AND_COMMAND"
    assert respect_unit["conclusion_does_not_directly_apply_to"]=="ALL_MERELY_PERMITTED_ACTIONS_HAVE_W"
    assert duty_unit["anchor"]=="AA4:400.29-33"
    assert duty_unit["conditional_antecedent"]=="ACTION_AUS_PFLICHT"
    assert duty_unit["not_equivalent_to"]=="EVERY_ACTION_WITH_ACTUAL_PERMISSION_GATE_IS_AUS_PFLICHT"
    assert regression["mathematical_direction"]=="AUS_PFLICHT_IMPLIES_FORMAL_DETERMINATION"
    assert regression["cannot_reverse_to"]=="ANY_REAL_PERMISSION_GATE_IMPLIES_AUS_PFLICHT"
    assert regression["screenshot_status"]=="REQUESTED_AND_FAILED_403_THIS_TURN"
    assert candidate["same_action_unit"]==exclusion["eval_unit_id"]=="WUNIT_U01"
    assert candidate["same_maxim"]==exclusion["actual_maxim_id"]=="MAX_WUNIT_U01"
    assert candidate["whole_action_formal_ground"]=="OPEN_NOT_FOLLOWS_AUTOMATICALLY"
    assert candidate["whole_action_strict_moral_worth"]=="THEORY_SPECIFIC_OPEN_HISTORICAL"
    assert {b["id"] for b in syntactic["distinct_bridges"]}=={"BRIDGE_S","BRIDGE_V"}
    assert all(b["status"]=="OPEN" for b in syntactic["distinct_bridges"])
    assert len(syntactic["errors_to_reject"])==8
    assert all(t["reject"] is True for t in syntactic["errors_to_reject"])
    assert syntactic["independent_philosophical_acceptance"] is False

    assert exclusion["next_proof_obligation"]=="PROVE_OR_REFUTE_COMPATIBILITY_OF_AA400_EXCLUSION_OF_MATERIAL_INCENTIVES_WITH_KAHN_ACTUAL_SECONDARY_LIMIT_IN_SAME_MAXIM"


    gw=d["gw_value_transmission_audit"]
    assert gw["target_action_unit_id"]=="WUNIT_U01"
    assert gw["target_actual_maxim_id"]=="MAX_WUNIT_U01"
    assert gw["parent_comparison"]=="unit_locked_triple_valuation"
    assert gw["study_status"]=="AUTHOR_CRITICAL_RECONSTRUCTION_NOT_INDEPENDENT_ACCEPTANCE"
    assert gw["worlds_are_real_observations"] is False
    assert gw["objective_C_assumed_conditionally_not_proven_for_real_people"] is True
    assert "W_K iff C and F_K" in gw["kahn_value_formula_is_scholar_thesis"]
    assert len(gw["premise_ledger"])==6
    p={z["id"]:z for z in gw["premise_ledger"]}
    assert set(p)=={"GW0","DUTY_PRIMARY_SECONDARY","GOOD_WILL_INSTANCE_SCOPE","DERIVATIVE_VALUE_BEARER","OBJECTIVE_C","FROM_KAHN_TO_KANT"}
    assert p["GOOD_WILL_INSTANCE_SCOPE"]["independent_philosophy"]=="OPEN"
    assert p["DERIVATIVE_VALUE_BEARER"]["independent_philosophy"]=="OPEN"
    assert p["FROM_KAHN_TO_KANT"]["for_U01"]=="NOT_ESTABLISHED"
    assert p["OBJECTIVE_C"]["for_U01"]=="STIPULATED_TRUE_NOT_EMPIRICALLY_VERIFIED"
    op={z["id"]:z for z in gw["opponent_ledger"]}
    assert set(op)=={"HERMAN_LOCAL_WORTH","ISSEROW_NO_FILTER","ISSEROW_BODYGUARD","KAHN_STRONG_REPLY","KAHN_ANTI_NONACCIDENT","ISSEROW_COMPETENT_UPTAKE"}
    assert op["KAHN_STRONG_REPLY"]["not_claimed"]=="Verbatim response in Kahn's own text"
    assert op["ISSEROW_BODYGUARD"]["not_claimed"]=="Actual gate and dormant bodyguard are the same"
    assert len(gw["inferential_blocks"])==12
    assert {x["id"] for x in gw["inferential_blocks"]}=={f"GW_B{i:02}" for i in range(1,13)}
    assert all(x["must_reject"] is True for x in gw["inferential_blocks"])
    v=gw["theory_verdicts"]
    assert v["kahn_U01"]=="W_K_CONDITIONAL_YES_UNDER_HIS_EXPLICIT_BRIDGES"
    assert v["herman_U01"]=="STRICT_W_H_NO_WITH_VIRTUE_POSSIBLE"
    assert v["kant_aa400_U01"]=="OPEN_HISTORICAL_GROUND"
    assert v["status"]=="NO_UNIQUE_HISTORICAL_KANT_VERDICT"
    assert set(gw["open_targets"])=={"BK3_C1","BK3_SCOPE_SECONDARY","BK3_C5","BK3_C6"}
    assert gw["proof_open"] is True
    assert gw["independent_philosophical_acceptance"] is False

    compare=d["unit_locked_triple_valuation"]
    assert compare["method"]=="AUTHOR-SIDE THEORY COMPARISON NOT HISTORICAL KANT VERDICT"
    assert compare["action_unit_basis"]=="ACTION_AS_WILLED_EDITORIAL_PREFERENCE"
    assert compare["actual_minds_observed"] is False
    assert compare["mode_and_conformity_are_distinct"] is True
    assert compare["one_row_one_eval_target_across_theories"] is True
    assert compare["same_outward_deed_is_not_same_actual_maxim"] is True
    assert compare["pure_permission_decision_is_distinct_from_permitted_visit"] is True
    rows=compare["rows"]
    assert len(rows)==5 and {z["id"] for z in rows}=={"U01","U02","U03","U04","U05"}
    assert len({z["eval_unit_id"] for z in rows})==5
    assert len({z["actual_maxim_id"] for z in rows})==5
    for z in rows:
        assert z["action_unit_id_by_theory"]=={"kahn":z["eval_unit_id"],"herman":z["eval_unit_id"],"kant_aa400":z["eval_unit_id"]}
        assert z["inner_motive_is_empirically_observed"] is False
        assert z["independent_philosophical_acceptance"] is False
    u={z["id"]:z for z in rows}
    assert u["U01"]["deontic_mode"]=="MERELY_PERMITTED" and u["U01"]["objective_C"]=="C_TRUE_STIPULATED"
    assert u["U01"]["actual_duty_motive_role"]=="SECONDARY_MORAL_PERMISSION_ACTUALLY_OPERATIVE_STIPULATED"
    assert u["U01"]["verdicts"]["kahn"]=="KAHN_W_CONDITIONAL_YES"
    assert u["U01"]["verdicts"]["herman"]=="HERMAN_STRICT_W_NO_VIRTUE_POSSIBLE"
    assert u["U01"]["verdicts"]["kant_aa400"]=="AA400_SECONDARY_GROUND_OPEN"
    assert u["U01"]["comparison_status"]=="DISAGREE_ON_SCOPE_OF_W"
    assert u["U02"]["common_outward_deed_type"]==u["U01"]["common_outward_deed_type"]
    assert u["U02"]["actual_maxim_id"]!=u["U01"]["actual_maxim_id"]
    assert u["U03"]["deontic_mode"]=="REQUIRED" and u["U03"]["actual_duty_motive_role"]=="PRIMARY_DUTY_ACTUALLY_DETERMINES_STIPULATED"
    assert u["U03"]["verdicts"]["kahn"]=="KAHN_W_CONDITIONAL_YES"
    assert u["U03"]["verdicts"]["herman"]=="HERMAN_W_CONDITIONAL_YES"
    assert u["U04"]["comparison_status"]=="STRICT_W_NEGATIVE_BOTH_IS_SERIOUS_ISSEROW_CHALLENGE"
    assert u["U05"]["deontic_mode"]=="UNKNOWN" and u["U05"]["objective_C"]=="C_UNKNOWN"
    assert u["U05"]["verdicts"]["kahn"]=="KAHN_W_UNDETERMINED_C_NOT_CHECKED"
    assert u["U05"]["verdicts"]["herman"]=="HERMAN_W_UNDETERMINED_MODE_NOT_CHECKED"
    controls=compare["cross_unit_controls"]
    assert len(controls)==3 and all(z["may_transfer_W"] is False for z in controls)
    assert controls[2]["lhs"]=="PERMITTING_DECISION_U01" and controls[2]["rhs"]=="WUNIT_U01"
    bridges=compare["open_exegetical_bridges"]
    assert {z["id"] for z in bridges}=={"BK3_C1","BK3_SCOPE_SECONDARY","BK3_C5","BK3_C6"}
    assert all(z["status"]=="OPEN" for z in bridges)

    unit = d["action_unit_protocol"]
    assert unit["editor_method"] == "ACTION_AS_WILLED_PREFERRED_NOT_UNIQUE_KANTIAN_THEOREM"
    assert unit["outward_event_is_maxim_identity"] is False
    assert unit["every_movement_has_separate_maxim"] is False
    assert unit["agent_life_rule_is_each_action_maxim"] is False
    assert unit["independent_philosophical_acceptance"] is False
    assert unit["herman_ch1_permission_worth"] == "HERMAN_PREFERS_VIRTUE_INTERPRETATION_NOT_AUTOMATIC_SPECIAL_W_FOR_PERMISSION"
    assert unit["applicability_to_kahn"] == "PLAUSIBLE_RESEARCHER_FORMALIZATION_NOT_EXPLICIT_KAHN_IDENTIFICATION"
    assert d["proof_target_protocol"]["editorial_preference"] == "K_ACTION_QUA_MAXIM"
    assert d["proof_target_protocol"]["editorial_preference_status"] == "AUTHOR_METHOD_CHOICE_NOT_KAHN_DEMONSTRATION"
    assert d["proof_target_protocol"]["outward_deed_suffices_for_W_identity"] is False
    units=d["action_unit_cases"]
    assert len(units) == 4 and {x["id"] for x in units} == {"A01","A02","A03","A04"}
    a={x["id"]:x for x in units}
    assert a["A01"]["same_outward_event"] is True and a["A01"]["may_infer_observed_inner_maxim"] is False
    assert len(a["A01"]["reason_variants"]) == 3 and a["A01"]["different_maxims_due_to_real_reason_kind"] is True
    assert a["A02"]["counterfactual_deed_identity_does_not_screen_intention"] is True
    assert a["A02"]["objective_moral_conformity"] == "UNDETERMINED_NEEDS_NORMATIVE_ARGUMENT"
    assert a["A03"]["plan_w_entails_micro_w"] is False and a["A03"]["micro_w"] == "UNDETERMINED_NOT_AUTOMATIC"
    assert a["A03"]["morally_salient_independent_intention"] is False
    assert "third-party OCR" in unit["source_confirmation"]
    assert a["A04"]["herman_ch1_permission_moral_worth"] == "NOT_AFFIRMED_PREFERS_VIRTUE"
    assert a["A04"]["theories_equivalent"] is False
    cases=d["cases"]
    assert len(cases)==10 and {c["id"] for c in cases} == {f"E{i:02d}" for i in range(1,11)}
    assert len({c["actual_maxim_id"] for c in cases}) == len(cases)
    for c in cases:
        assert c["action_token_id"] and c["actual_maxim_id"]
        assert c["epistemic_kind"] in d["evidence_kinds"]
        assert c["probe"]["worlds_are_real_observations"] is False
        assert c["certainty"] == "STIPULATED_OR_DEFEASIBLE_NOT_CERTAIN"
        assert c["kant_aa400_final_ground"] == "NOT_INDEPENDENTLY_PROVEN"
        assert c["independent_philosophical_acceptance"] is False
    x={c["id"]:c for c in cases}
    assert x["E03"]["probe"]["compared_action_outcome"]=="SAME"
    assert x["E03"]["probe"]["compared_reason_basis"]=="DIFFERENT"
    assert x["E03"]["conclusion"]=="BASING_DIFFERENCE_WITHOUT_DEED_DIFFERENCE"
    e03=x["E03"]["interpretive_correction"]
    assert x["E03"]["second_order_basing"]=="CAUSAL_REASON_SHIFT_STIPULATED_APPRAISAL_NOT_ESTABLISHED"
    assert e03["keeling_doxastic_condition"]=="NOT_ESTABLISHED"
    assert e03["keeling_full_hybrid_basing"]=="NOT_ESTABLISHED"
    assert e03["kahn_necessity_target"]=="UNSETTLED"
    assert e03["no_kahn_refutation_from_same_outcome"] is True
    e05=x["E05"]["interpretive_correction"]
    assert x["E05"]["proposed_actual_gate"]=="MORAL_VETO_STIPULATED_NOT_INFERRED_FROM_SINGLE_REMOVAL"
    assert x["E05"]["second_order_basing"]=="NOT_ESTABLISHED"
    assert e05["keeling_full_hybrid_basing"]=="NOT_ESTABLISHED"
    assert e05["keeling_doxastic_condition"]=="NOT_ESTABLISHED"
    assert e05["single_but_for_diagnostic"]=="NEITHER_SUFFICIENT_POSITIVE_NOR_SUFFICIENT_NEGATIVE"
    assert x["E04"]["probe"]["compared_action_outcome"]=="DIFFERENT"
    assert x["E04"]["proposed_actual_gate"]=="NONE_STIPULATED"
    assert x["E09"]["actual_world"]["normative_status"]=="C_FALSE_STIPULATED"
    assert x["E09"]["conclusion"]=="NO_KAHN_W_C_FALSE"
    assert x["E10"]["second_order_basing"]=="PLAN_ONLY"
    assert len(d["invalid_inferences"])==16
    assert len({v["id"] for v in d["invalid_inferences"]})==16
    assert all(v["must_reject"] is True for v in d["invalid_inferences"])
    assert {b["id"] for b in d["new_open_bridges"]}=={"BK3_C5","BK3_C6"}
    assert all(b["status"]=="OPEN" for b in d["new_open_bridges"])

def negative_tests(d):
    mutations=[
        lambda z:z["cases"][2]["probe"].update(compared_reason_basis="SAME"),
        lambda z:z["cases"][3].update(proposed_actual_gate="LIVE_STIPULATED"),
        lambda z:z["cases"][8]["actual_world"].update(normative_status="C_TRUE"),
        lambda z:z["scope"].update(kant_1785_facsimile_newly_checked=True),
        lambda z:z["cases"][0].update(independent_philosophical_acceptance=True),
        lambda z:z["invalid_inferences"][0].update(must_reject=False),
        lambda z:z["new_open_bridges"][0].update(status="PASS"),
        lambda z:z["cases"][2]["interpretive_correction"].update(keeling_full_hybrid_basing="PROVEN"),
        lambda z:z["cases"][2]["interpretive_correction"].update(no_kahn_refutation_from_same_outcome=False),
        lambda z:z["cases"][4]["interpretive_correction"].update(keeling_doxastic_condition="PROVEN"),
        lambda z:z["cases"][4].update(proposed_actual_gate="PROVED_BY_PROBE"),
        lambda z:z["proof_target_protocol"]["options"][0].update(attribution="KAHN_EXPLICITLY_ASSERTED"),
        lambda z:z["keeling_hybrid_protocol"].update(conjunction_required=False),
        lambda z:z["action_unit_protocol"].update(outward_event_is_maxim_identity=True),
        lambda z:z["action_unit_protocol"].update(every_movement_has_separate_maxim=True),
        lambda z:z["action_unit_protocol"].update(agent_life_rule_is_each_action_maxim=True),
        lambda z:z["action_unit_protocol"].update(herman_ch1_permission_worth="PERMISSION_IS_MORAL_WORTH"),
        lambda z:z["proof_target_protocol"].update(editorial_preference_status="KAHN_PROVEN"),
        lambda z:z["action_unit_cases"][0].update(may_infer_observed_inner_maxim=True),
        lambda z:z["action_unit_cases"][1].update(objective_moral_conformity="PROVEN_FALSE"),
        lambda z:z["action_unit_cases"][2].update(plan_w_entails_micro_w=True),
        lambda z:z["action_unit_cases"][3].update(theories_equivalent=True),
        lambda z:z["action_unit_cases"][2].update(morally_salient_independent_intention=True),
        lambda z:z["unit_locked_triple_valuation"].update(mode_and_conformity_are_distinct=False),
        lambda z:z["unit_locked_triple_valuation"].update(one_row_one_eval_target_across_theories=False),
        lambda z:z["unit_locked_triple_valuation"]["rows"][0]["action_unit_id_by_theory"].update(herman="WUNIT_U02"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][0].update(deontic_mode="REQUIRED"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][0]["verdicts"].update(herman="HERMAN_W_CONDITIONAL_YES"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][0]["verdicts"].update(kant_aa400="AA400_GROUND_PROVEN"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][1].update(actual_maxim_id="MAX_WUNIT_U01"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][2]["verdicts"].update(herman="HERMAN_STRICT_W_NO_VIRTUE_POSSIBLE"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][4].update(objective_C="C_TRUE_STIPULATED"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][4]["verdicts"].update(kahn="KAHN_W_CONDITIONAL_YES"),
        lambda z:z["unit_locked_triple_valuation"]["cross_unit_controls"][2].update(may_transfer_W=True),
        lambda z:z["unit_locked_triple_valuation"]["open_exegetical_bridges"][1].update(status="PROVEN"),
        lambda z:z["unit_locked_triple_valuation"]["rows"][0].update(inner_motive_is_empirically_observed=True),
        lambda z:z["gw_value_transmission_audit"].update(target_action_unit_id="WUNIT_U02"),
        lambda z:z["gw_value_transmission_audit"].update(worlds_are_real_observations=True),
        lambda z:z["gw_value_transmission_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["gw_value_transmission_audit"]["premise_ledger"][2].update(independent_philosophy="PROVEN"),
        lambda z:z["gw_value_transmission_audit"]["premise_ledger"][3].update(independent_philosophy="PROVEN"),
        lambda z:z["gw_value_transmission_audit"]["premise_ledger"][4].update(for_U01="EMPIRICALLY_PROVEN"),
        lambda z:z["gw_value_transmission_audit"]["premise_ledger"][5].update(for_U01="HISTORICALLY_PROVEN"),
        lambda z:z["gw_value_transmission_audit"]["opponent_ledger"][3].update(not_claimed="ACTUALLY_SAID_VERBATIM"),
        lambda z:z["gw_value_transmission_audit"]["opponent_ledger"][2].update(not_claimed="Actual gate and dormant bodyguard are identical"),
        lambda z:z["gw_value_transmission_audit"]["inferential_blocks"][3].update(must_reject=False),
        lambda z:z["gw_value_transmission_audit"]["theory_verdicts"].update(kant_aa400_U01="PROVEN_HISTORICAL_KANT"),
        lambda z:z["gw_value_transmission_audit"].update(proof_open=False),
        lambda z:z["aa400_exclusion_selection_audit"].update(eval_unit_id="WUNIT_U02"),
        lambda z:z["aa400_exclusion_selection_audit"].update(historical_kant_resolution="PROVEN"),
        lambda z:z["aa400_exclusion_selection_audit"]["textual_anchors"][1].update(AA_lines="20-24"),
        lambda z:z["aa400_exclusion_selection_audit"]["levels"][1].update(law_role="LAW_UNIQUELY_SELECTS_A"),
        lambda z:z["aa400_exclusion_selection_audit"]["permission_alternatives"][1].update(permission="FORBIDDEN_STIPULATED"),
        lambda z:z["aa400_exclusion_selection_audit"]["discriminative_deductions"].update(live_gate_does_not_entail_aa400_ground_for_whole_a=False),
        lambda z:z["aa400_exclusion_selection_audit"]["discriminative_deductions"].update(inability_to_select_a_among_allowed_does_not_entail_gate_inert=False),
        lambda z:z["aa400_exclusion_selection_audit"]["respect_direction"].update(respect="RESPECT_IS_CAUSE_OF_LAW"),
        lambda z:z["aa400_exclusion_selection_audit"]["respect_direction"].update(respect_can_have_motivational_role=False),
        lambda z:z["aa400_exclusion_selection_audit"]["respect_direction"].update(mere_self_report_respect_proves_law_ground=True),
        lambda z:z["aa400_exclusion_selection_audit"]["forbidden_inferences"][0].update(reject=False),
        lambda z:z["aa400_exclusion_selection_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["respect_object_unit"].update(anchor="AA4:400.30-33"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["respect_object_unit"].update(conclusion_does_not_directly_apply_to="EVERY_PERMITTED_DEED_HAS_W"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["from_duty_unit"].update(conditional_antecedent="ANY_LAW_VETO"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["regressive_unit"].update(mathematical_direction="ANY_LAW_GATE_IMPLIES_AUS_PFLICHT"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["regressive_unit"].update(screenshot_status="VISUAL_PDF_PAGE_CONFIRMED"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["integrated_maxim_candidate"].update(whole_action_formal_ground="PROVEN"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["distinct_bridges"][0].update(status="PROVEN"),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"]["errors_to_reject"][0].update(reject=False),
        lambda z:z["aa400_exclusion_selection_audit"]["syntactic_scope_guard"].update(independent_philosophical_acceptance=True),
        lambda z:z["respect_necessity_and_basing_audit"].update(action_unit_id="WUNIT_U02"),
        lambda z:z["respect_necessity_and_basing_audit"].update(historical_exegesis_concluded=True),
        lambda z:z["respect_necessity_and_basing_audit"]["stages"][1].update(evidence_ceiling="PROVEN_ACTUAL_BASING"),
        lambda z:z["respect_necessity_and_basing_audit"]["stages"][2].update(U01="NO_GATE"),
        lambda z:z["respect_necessity_and_basing_audit"]["stages"][3].update(U01="PROVEN"),
        lambda z:z["respect_necessity_and_basing_audit"]["transitions"][0].update(author_claim="KAHN_NEVER_ASSERTED_THIS"),
        lambda z:z["respect_necessity_and_basing_audit"]["transitions"][1].update(author_claim="KAHN_TREATS_CAPABILITY_AS_ACTUAL_BASING"),
        lambda z:z["respect_necessity_and_basing_audit"]["transitions"][2].update(AA401_solely_entails=True),
        lambda z:z["respect_necessity_and_basing_audit"]["transitions"][3].update(status="KANT_HISTORICALLY_PROVEN"),
        lambda z:z["respect_necessity_and_basing_audit"]["distinction_checks"].update(motivational_availability_not_actual_reason_in_maxim=False),
        lambda z:z["respect_necessity_and_basing_audit"]["wood_2014"].update(source_tier="PUBLISHER_CHAPTER_FULL_TEXT_READ"),
        lambda z:z["respect_necessity_and_basing_audit"]["wood_2014"].update(not_direct_rebuttal_of_kahn_2026=False),
        lambda z:z["respect_necessity_and_basing_audit"]["forbidden_inferences"][0].update(reject=False),
        lambda z:z["respect_necessity_and_basing_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["wood_value_categories_audit"].update(evaluated_action_unit_id="WUNIT_U02"),
        lambda z:z["wood_value_categories_audit"].update(complete_chapter_read=True),
        lambda z:z["wood_value_categories_audit"].update(acting_from_duty_section_1_5_read=True),
        lambda z:z["wood_value_categories_audit"].update(verified_printed_pages=list(range(13,40))),
        lambda z:z["wood_value_categories_audit"]["source_page_scope"].update({"1_5":"SECTION_BODY_READ"}),
        lambda z:z["wood_value_categories_audit"]["moral_value_type_system"].update(merit_verdienst="MERIT_AUTO_YES_BECAUSE_PERMITTED"),
        lambda z:z["wood_value_categories_audit"]["moral_value_type_system"].update(special_W_WOOD="A_NUMERIC_QUANTITY"),
        lambda z:z["wood_value_categories_audit"]["assertions"][4].update(verification="WOOD_SECTION_1_5_FULL_TEXT_DIRECT"),
        lambda z:z["wood_value_categories_audit"]["inference_blocks"][0].update(reject=False),
        lambda z:z["wood_value_categories_audit"].update(full_motive_theory_resolution="HISTORICALLY_PROVEN"),
        lambda z:z["wood_value_categories_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["wood_value_categories_audit"].update(verified_printed_pages=[13,14,15,16,17,18]),
        lambda z:z["wood_value_categories_audit"]["source_cutoff_correction"].update(original_claim_was_wrong=False),
        lambda z:z["wood_value_categories_audit"]["source_cutoff_correction"].update(printed_p20_or_section_1_5_directly_available=True),
        lambda z:z["wood_value_categories_audit"]["ripstein_review"].update(source_tier="WOOD_2014_CHAPTER_1_5_DIRECT_TEXT"),
        lambda z:z["wood_value_categories_audit"]["ripstein_review"].update(reviewer_is_not_project_independent_blind_reviewer=False),
        lambda z:z["wood_value_categories_audit"]["self_constraint_vs_priority"].update(friendship_sufficient_for_a_absent_law_gate="PROVEN_TRUE"),
        lambda z:z["wood_value_categories_audit"]["self_constraint_vs_priority"].update(actual_self_constraint_against_sufficient_countervailing_reason="PROVEN_ABSENT"),
        lambda z:z["wood_value_categories_audit"]["self_constraint_vs_priority"].update(wood_view_U01_strict_W="DEFINITIVELY_FALSE"),
        lambda z:z["wood_value_categories_audit"]["open_wood_kahn_bridges"][0].update(status="PROVEN"),
        lambda z:z["wood_value_categories_audit"]["inference_blocks"][12].update(reject=False),
        lambda z:z["wood_primary_self_constraint_audit"].update(target_action_unit_id="WUNIT_U02"),
        lambda z:z["wood_primary_self_constraint_audit"]["source"].update(wood2014_1_5_actual_text_unavailable=False),
        lambda z:z["wood_primary_self_constraint_audit"]["source"].update(hosting="CAMBRIDGE_OFFICIAL_OPEN_ACCESS_PDF"),
        lambda z:z["wood_primary_self_constraint_audit"]["source"].update(cambridge_core_index_print_year=2008),
        lambda z:z["wood_primary_self_constraint_audit"]["source"].update(copied_copyright_text_into_repo=True),
        lambda z:z["wood_primary_self_constraint_audit"]["source_claims"][2].update(claim="STRONG_COUNTERINCLINATION_ALWAYS_PRESENT"),
        lambda z:z["wood_primary_self_constraint_audit"]["source_claims"][5].update(claim="GOODWILL_ALWAYS_STRICT_W"),
        lambda z:z["wood_primary_self_constraint_audit"]["action_identity_and_counterfactual"].update(motive_sufficiency_for_outer_event_absent_gate="PROVEN_SUFFICIENT"),
        lambda z:z["wood_primary_self_constraint_audit"]["action_identity_and_counterfactual"].update(same_action_as_willed_if_constitutive_gate_removed="PROVEN"),
        lambda z:z["wood_primary_self_constraint_audit"]["action_identity_and_counterfactual"].update(wood2008_required_action_exegesis_generalizes_to_optional="PROVEN"),
        lambda z:z["wood_primary_self_constraint_audit"]["action_identity_and_counterfactual"].update(wood2008_strict_w_u01="PROVEN_NO"),
        lambda z:z["wood_primary_self_constraint_audit"]["forbidden_inferences"][0].update(reject=False),
        lambda z:z["wood_primary_self_constraint_audit"]["outstanding"][0].update(status="CLOSED"),
        lambda z:z["wood_primary_self_constraint_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"].update(target_action_unit_id="WUNIT_U02"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["direct_citation_edge"].update(cited_printed_page=26),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["direct_citation_edge"].update(citation_note=6),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["direct_citation_edge"].update(target_scope="PROVEN_REFUTATION_OF_ALL_WOOD_ARGUMENTS"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["direct_citation_edge"].update(earlier_author_wood_replied_to_future_kahn=True),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["formalized_necessities"][0].update(U01="UNDETERMINED"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["formalized_necessities"][1].update(U01="PROVEN_TRUE"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["formalized_necessities"][2].update(U01="PROVEN_FALSE"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["non_entailments"][0].update(valid=False),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["same_unit_guard"].update(outward_behavior_necessity_NB="TRUE"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["same_unit_guard"].update(cannot_delete_constitutive_law_and_preserve_identical_actual_maxim=False),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["the_two_rival_bridges"][0].update(status="PROVEN"),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"]["false_inferences"][1].update(reject=False),
        lambda z:z["wood_kahn_direct_reply_and_necessity_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"].update(target_action_unit_id="WUNIT_U02"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["scope"].update(AA4_401_is_not_added_as_new_main_pilot_card=False),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["scope"].update(first_1785_facsimile="VERIFIED"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["primary_text_anchors"][5].update(proposition="AA401_OUTWARD_ACTION_NEEDS_DUTY_MOTIVE"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["source_wood2008"].update(printed_pages_newly_visually_checked=[35,36,37,38]),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["source_wood2008"].update(not_wood_2014_OUP_section_1_5=False),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["necessity_predicates"][3].update(subject="SAME_OUTWARD_VISIT_TOKEN"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["necessity_predicates"][3].update(U01="ALTERNATE_CAUSES_OBSERVED"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["necessity_predicates"][1].update(U01="TRUE_PROVEN_FROM_AA401"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["independently_rejected_inferences"][0].update(reject=False),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["logical_scope_guards"].update(NE_DOES_NOT_ENTAIL_NB_TRUE_OR_FALSE=False),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"]["outstanding"][1].update(status="PROVEN"),
        lambda z:z["aa401_effect_causation_vs_action_necessity_audit"].update(historical_kant_verdict="WOOD_PROVEN"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"].update(eval_unit_id="WUNIT_U02"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["source_anchors"][4].update(claim="MAXIME_EQUALS_OBJECTIVE_LAW"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["source_anchors"][5].update(claim="KAHN_REQUIRES_ONLY_DUTY"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["kant_concept_dictionary"]["MAXIME"].update(equals_objective_law_by_definition=True),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["kant_concept_dictionary"]["TRIEBFEDER_APOSTERIORI"].update(identical_to_every_feeling=True),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["kant_logic"].update(converse_permission_gate_to_aus_pflicht=True),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["kahn_actual_mixed_maxim"].update(pos_motive_in_actual_maxim="FALSE"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["kahn_actual_mixed_maxim"].update(strict_AA400_worth_for_whole_optional_a="PROVEN"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["friendship_role_types"][2].update(U01="MERELY_EMOTION"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["friendship_role_types"][3].update(U01="TRUE_STIPULATED"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["rival_readings"][0].update(status="KANT_HISTORICALLY_PROVEN"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["rival_readings"][1].update(status="KANT_HISTORICALLY_PROVEN"),
        lambda z:z["aa400_maxim_law_positive_selection_audit"]["non_inferences"][4].update(reject=False),
        lambda z:z["aa400_maxim_law_positive_selection_audit"].update(first_1785_v008_original_edition_facsims_unchecked=False),
        lambda z:z["aa400_maxim_law_positive_selection_audit"].update(independent_philosophical_acceptance=True),
        lambda z:z["original_1786_print_visual_audit"].update(main_pilot="AA4:393-401"),
        lambda z:z["original_1786_print_visual_audit"]["edition1786"].update(original_print_pages_directly_viewed=[12,13,14,15]),
        lambda z:z["original_1786_print_visual_audit"]["edition1786"].update(selected_pages_witness_tier="1785_AND_1786_FULLY_VISUALLY_COLLATED"),
        lambda z:z["original_1786_print_visual_audit"]["edition1785"].update(matching_original_print_page_images_seen=True),
        lambda z:z["original_1786_print_visual_audit"]["edition1785"].update(two_original_editions_side_by_side_completed=True),
        lambda z:z["original_1786_print_visual_audit"]["verified_syntax"].update(p15_maxime_subjective_vs_law_objective_note_visible=False),
        lambda z:z["original_1786_print_visual_audit"]["verified_syntax"].update(historic_Kant_W_verdict="KAHN_PROVEN"),
        lambda z:z["original_1786_print_visual_audit"]["forbidden_inferences"][0].update(reject=False),
        lambda z:z["original_1786_print_visual_audit"].update(independent_philosophical_proofs_accepted=7),
        lambda z:z["respect_necessity_and_basing_audit"]["wood_2014"].update(preview_printed_pages_checked="13-39")
    ]
    for mutate in mutations:
        sample=copy.deepcopy(d)
        mutate(sample)
        try:
            validate(sample)
        except AssertionError:
            continue
        raise AssertionError("unjustified claim not blocked")

if __name__ == "__main__":
    data=json.loads(DATA.read_text(encoding="utf-8"))
    validate(data)
    negative_tests(data)
    print("Author-side counterfactual structure PASS; NOT Kantian philosophical or facsimile certification, NOT CI")
