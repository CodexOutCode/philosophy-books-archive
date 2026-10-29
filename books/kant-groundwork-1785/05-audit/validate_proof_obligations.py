#!/usr/bin/env python3
"""Structural & logical-fixture validation, NOT a proof of Kant or a scholarly consensus."""
import json
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "03-comparisons" / "FIRST-PROPOSITION-PROOF-OBLIGATIONS.json"
EXPECTED = {"P1-R", "P1-G"}


def inspect(data):
    errors = []
    if data.get("schema_version") != "0.2" or data.get("unit_id") != "KG-P002":
        errors.append("unexpected model schema/unit")
    if data.get("first_edition_facsimile_checked") is not False:
        errors.append("first-edition image must remain unverified")
    if data.get("verification", {}).get("independent_philosophy_review") != "not_checked":
        errors.append("independent review has not been carried out")
    hypotheses = data.get("hypotheses", [])
    if {h.get("id") for h in hypotheses} != EXPECTED or len(hypotheses) != 2:
        errors.append("missing or duplicate reconstruction hypothesis")
    for hypothesis in hypotheses:
        if not hypothesis.get("source_id") and not hypothesis.get("source_ids"):
            errors.append("hypothesis missing source")
        checks = hypothesis.get("proof_obligations", [])
        if not checks or len({x.get("id") for x in checks}) != len(checks):
            errors.append("missing or duplicate proof obligations")
        for check in checks:
            if check.get("status") != "open" or not check.get("question"):
                errors.append("an unproved premise is marked as complete")
    # The real scholarly register must preserve all seven unresolved first-pass checks.
    if data.get("cross_scope_evidence"):
        proofs = [item for h in hypotheses for item in h.get("proof_obligations", [])]
        if len(proofs) != 7:
            errors.append("full evidence register must contain exactly seven obligations")
        for proof in proofs:
            first = proof.get("first_pass", {})
            if first.get("finding") != "textual_anchor_located_not_proof" or not first.get("anchors") or not first.get("unresolved_bridge"):
                errors.append(f"evidence bridge incomplete or prematurely accepted: {proof.get('id')}")
        for item in data.get("cross_scope_evidence", []):
            if item.get("facsimile_1785") != "not_checked" or not item.get("AA_url"):
                errors.append("AA4:390 first-edition evidence overstated or unsourced")
        # AA5 cross-work research is not an accepted Kant proof or an expansion of pilot scope.
        g_b2 = next((p for p in proofs if p.get("id") == "G-B2"), {})
        if g_b2.get("third_pass"):
            extra = g_b2["third_pass"]
            if (extra.get("status") != "open" or
                    extra.get("philosophy_acceptance") != "not_passed" or
                    len(extra.get("cross_work_anchors", [])) != 3 or
                    len(extra.get("missing_bridges", [])) < 3 or
                    "not the full" not in extra.get("noller_reading_level", "")):
                errors.append("G-B2 third pass overstated/without AA5 evidence boundary")
        vocab = data.get("logical_vocabulary", {})
        if not all(vocab.get(k) for k in ("B", "D", "L", "C", "W")) or not data.get("semantic_warning"):
            errors.append("subjective and objective motive meanings conflated")
    # Cross-work G-B2 fourth pass does not certify a Groundwork philosophical proof.
    if data.get("respect_causality_ref"):
        proof = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                      if p.get("id") == "G-B2"), {})
        fourth = proof.get("fourth_pass")
        if fourth:
            if (fourth.get("status") != "open"
                    or fourth.get("philosophy_acceptance") != "not_passed"
                    or fourth.get("finite_agent_limitation") is not True
                    or fourth.get("no_pilot_scope_expansion") is not True
                    or "not_1788_facsimile" not in fourth.get("evidence_level", "")
                    or len(fourth.get("six_primary_locations", [])) != 6
                    or len(fourth.get("unproved", [])) < 3
                    or not fourth.get("audit_ref")):
                errors.append("G-B2 fourth pass prematurely accepted or lacks AA5 edition bounds")
    # A second-pass analysis never licenses upgrading a still-open proof obligation.
    second_passes = [(p.get("id"), p.get("second_pass"))
                     for h in hypotheses for p in h.get("proof_obligations", [])
                     if "second_pass" in p]
    if second_passes:
        if len(set(x[0] for x in second_passes)) != len(second_passes) or any(x[0] not in ("R-B2", "R-B3", "G-B1", "G-B2") for x in second_passes):
            errors.append("unexpected/duplicate second-pass proof claim")
        for proof_id, details in second_passes:
            if (not isinstance(details, dict) or details.get("status") != "open"
                or details.get("philosophy_acceptance") != "not_passed"
                or not details.get("audit_ref")
                or len(details.get("missing_bridges", [])) < 3):
                errors.append(f"{proof_id}: second-pass lacks explicit unproved bridges")
    # R-B2 third pass: O1 form-to-objective-law remains an unproved bridge.
    r_b2 = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                 if p.get("id") == "R-B2"), {})
    if r_b2.get("third_pass"):
        third = r_b2["third_pass"]
        if (third.get("status") != "open" or
                third.get("philosophy_acceptance") != "not_passed" or
                third.get("model_ref") != "O1-FORM-OBJECTIVITY-EDITION-PRESSURE.json" or
                third.get("validator_ref") != "../05-audit/validate_o1_form_objectivity.py" or
                third.get("no_pilot_scope_expansion") is not True or
                third.get("first_edition_images_checked") is not False or
                third.get("v008_second_edition_image_checked") is not False or
                len(third.get("contextual_AA_anchors", [])) != 7 or
                len(third.get("missing_bridges", [])) < 5 or
                third.get("conditions_only", {}).get("not_established") != "U implies O" or
                "only D1" not in third.get("key_version_variant", "")):
            errors.append("R-B2 third pass illegitimately elevates O1 normativity or V-008 evidence")
    # R-B2 fourth-pass original-edition Maxime steelman. Do not infer moral law
    # merely from prior selection of moral maxims or from a conjectural emendation.
    r_b2 = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                 if p.get("id") == "R-B2"), {})
    if r_b2.get("fourth_pass"):
        fourth = r_b2["fourth_pass"]
        if (fourth.get("status") != "open"
                or fourth.get("philosophy_acceptance") != "not_passed"
                or fourth.get("model_ref") != "O1-MAXIME-V008-BIONDI-STEELMAN.json"
                or fourth.get("checker_ref") != "../05-audit/validate_o1_original_steelman.py"
                or fourth.get("version_reading_policies") != ["E0", "E1", "E2"]
                or fourth.get("witness_independent_strokes") != ["T1", "T2", "T3", "T4", "T5"]
                or len(fourth.get("new_Kant_boundaries", [])) != 6
                or fourth.get("logical_fixtures") != 5
                or len(fourth.get("unresolved_bridges", [])) != 5
                or fourth.get("G_independently_grounded") is not False
                or fourth.get("independent_review") != "not_checked"
                or fourth.get("no_pilot_scope_expansion") is not True
                or fourth.get("no_new_main_graph_entails_arrow") is not True
                or fourth.get("original_1785_page80_image_checked") is not False
                or fourth.get("original_1786_page80_image_checked") is not False
                or "D1 only" not in fourth.get("original_variant", "")
                or "already objective" not in fourth.get("corrected_fairness", "")):
            errors.append("R-B2 fourth pass confuses Hylomorphic interpretation and original-text evidence with objective-law proof")
    # GIII supplement of R-B2 fourth pass: cross-scope research is not a
    # newly accepted proof or an extra counted pass.
    giii = r_b2.get("fourth_pass", {}).get("giii_supplement")
    if giii:
        if (giii.get("status") != "open"
                or giii.get("scope") != "cross_scope_context_only"
                or giii.get("model_ref") != "O1-GIII-FREEDOM-AUTONOMY-RECIPROCITY.json"
                or giii.get("script_ref") != "../05-audit/validate_o1_giii_freedom.py"
                or giii.get("no_pilot_scope_expansion") is not True
                or giii.get("independent_review") != "not_passed"
                or len(giii.get("aa_anchors", [])) != 6
                or len(giii.get("semantics", [])) != 4
                or len(giii.get("objections", [])) < 5
                or giii.get("independent_authority_G") != "not_established"
                or len(giii.get("publisher_abstract_only", [])) != 2
                or "Canvas 8079002 only" not in giii.get("image_limits", "")):
            errors.append("GIII evidence incorrectly promoted to R-B2 proof or original-image attestation")
    # Full-HTML Sticker 2014 scoundrel challenge: higher relative rational
    # worth does not itself certify unconditional categorical authority.
    scoundrel = giii.get("scoundrel_review") if giii else None
    if scoundrel:
        if (scoundrel.get("status") != "open"
                or scoundrel.get("scope") != "AA4:454-455 context_only"
                or scoundrel.get("data_ref") != "GIII-SCOUNDREL-RECOGNITION-AUTHORITY.json"
                or scoundrel.get("validator_ref") != "../05-audit/validate_giii_scoundrel.py"
                or scoundrel.get("g1") != "rational self-legislative normative identity still open"
                or scoundrel.get("g2") != "unconditional normative priority over all contingent ends still open"
                or scoundrel.get("open_bridges") != 5
                or scoundrel.get("logical_fixtures") != 7
                or "not PDF" not in scoundrel.get("newly_read_scholar", "")
                or "Allison1990" not in scoundrel.get("chronology", "")
                or scoundrel.get("no_edition_upgrade") is not True
                or scoundrel.get("no_pilot_scope_expansion") is not True
                or scoundrel.get("no_ci_triggered") is not True
                or scoundrel.get("independent_philosophy_review") != "not_passed"):
            errors.append("Sticker scoundrel study falsely upgrades unconditional authority or source tier")
    # O'Neill first-hand 2015 introduction excerpt is not the full Oxford
    # Handbook 2004 chapter. Public followability does not close G2.
    public_reason = scoundrel.get("g2_public_reason") if scoundrel else None
    if public_reason:
        if (public_reason.get("status") != "open"
                or public_reason.get("scope") != "cross_scope_context_only_not_pilot"
                or public_reason.get("model_ref") != "G2-ONEILL-FOLLOWABILITY-REASON-AUTHORITY.json"
                or public_reason.get("validator_ref") != "../05-audit/validate_g2_oneill_public_reason.py"
                or "chapter abstract ONLY" not in public_reason.get("source_O_Neill_2004", "")
                or "not proven" not in public_reason.get("source_Wood_2013_and_2014", "")
                or public_reason.get("formal_fixtures") != 7
                or public_reason.get("negative_tests_defined") != 14
                or public_reason.get("missing_bridges") != 4
                or public_reason.get("normative_G2") != "open"
                or public_reason.get("first_edition_1785_80") != "not_checked"
                or public_reason.get("second_edition_1786_80") != "not_checked"
                or public_reason.get("no_new_pilot_pages") is not True
                or public_reason.get("no_Github_Actions_CI") is not True
                or public_reason.get("philosophy_acceptance") != "not_passed"):
            errors.append("O'Neill excerpt misreported as original chapter or public justification accepted")
    # Kleingeld/Walschots volitional simultaneity audit is an interpretation
    # of AA4:421-424/437, not a fifth pass or proof of unconditional law.
    joint = r_b2.get("fourth_pass", {}).get("ful_joint_willing_review")
    if joint:
        if (joint.get("status") != "open"
                or joint.get("scope") != "AA4:421-424,437 context-only beyond AA4:393-400"
                or joint.get("model_ref") != "FUL-ZUGLEICH-PUBLIC-REASON-PREMISE-GATES.json"
                or joint.get("validator_ref") != "../05-audit/validate_ful_joint_willing.py"
                or joint.get("primary_anchors") != 8
                or joint.get("scholars") != 3
                or joint.get("concrete_examples") != 3
                or joint.get("formal_fixtures") != 12
                or joint.get("open_interpretive_bridges") != 6
                or "Kleingeld2017 indexed excerpt" not in joint.get("modern_debate", "")
                or joint.get("philosophical_status") != "not_independently_accepted"
                or joint.get("first_edition_1785_imaged") is not False
                or joint.get("second_edition_1786_V008_imaged") is not False
                or joint.get("local_parser_selftests") != 9
                or joint.get("local_replayed_fixtures") != 12
                or joint.get("local_replayed_mutations") != 12
                or "complete repo Python validator not executed" not in joint.get("local_run_limit", "")
                or joint.get("CI_triggered") is not False
                or joint.get("no_pilot_scope_expansion") is not True
                or joint.get("no_new_pass_round") is not True):
            errors.append("FUL joint-willing cross-range study improperly implies moral validity or completed original-edition collation")
    # Finite practical-means interpretation: Kant's analytic hypothetical
    # end-means relation and Kleingeld's future capacity do not establish G2.
    fm = joint.get("finite_means_supplement") if joint else None
    if fm:
        if (fm.get("status")!="open"
                or fm.get("scope")!="AA4:414-420,423 context-only, no pilot expansion"
                or fm.get("model_ref")!="FUL-FINITE-MEANS-QUANTIFIER-NORMATIVITY.json"
                or fm.get("validator_ref")!="../05-audit/validate_ful_finite_means.py"
                or fm.get("primary_anchors")!=8 or fm.get("models")!=14
                or fm.get("invalidity_witnesses")!=11 or fm.get("open_bridges")!=6
                or fm.get("independent_authority_G2")!="not_established"
                or "Timmons2023 publisher abstract ONLY" not in fm.get("opposing_views","")
                or "full checkout Python script not executed" not in fm.get("local_validation","")
                or fm.get("D3_1785") is not False
                or fm.get("D3_1786_V008") is not False
                or fm.get("no_new_pass") is not True
                or fm.get("no_pilot_expansion") is not True
                or fm.get("no_ci_actions") is not True
                or fm.get("independent_review")!="not_passed"):
            errors.append("Finite means research misread as categorical moral validity, original-image proof or CI check")
    # Beneficence must be adopted as an end, but no isolated helping
    # token or maximal assistance automatically follows (AA4:430 / 6:390).
    charity = r_b2.get("fourth_pass", {}).get("beneficence_supplement")
    if charity:
        if (charity.get("status")!="open"
                or charity.get("scope")!="cross_scope_AA4:423_429-431_and_later_AA6:390"
                or charity.get("data_ref")!="BENEFICENCE-RECIPROCITY-ADOPTION-APPLICATION.json"
                or charity.get("offline_checker_ref")!="../05-audit/validate_beneficence_application.py"
                or charity.get("logic_fixtures")!=14
                or charity.get("negative_countervaluations")!=12
                or charity.get("unresolved_bridges")!=7
                or charity.get("original_1785_facsimile_checked") is not False
                or charity.get("V008_original_dual_facs_checked") is not False
                or charity.get("source_correction_retraction") is not False
                or "remain independently unproven" not in charity.get("normativity","")
                or "Python in full checkout NOT run" not in charity.get("validation_scope","")
                or charity.get("no_pilot_scope_expansion") is not True
                or charity.get("no_new_pass_round") is not True
                or charity.get("no_Actions_CI_run") is not True
                or charity.get("independent_philosophy_acceptance")!="not_passed"):
            errors.append("beneficence adoption/latitude study overclaims moral authority, later Kant text or original witnesses")
    # Ongoing end-adoption does not by itself determine a mandatory token
    # at every opportunity. Galvin full HTML != Portmore chapter abstract.
    temporal = charity.get("temporal_supplement") if charity else None
    if temporal:
        if (temporal.get("status")!="open"
                or temporal.get("scope")!="context_only_AA6:390_393_433_452_453_later_1797"
                or temporal.get("model_ref")!="BENEFICENCE-TEMPORAL-OPPORTUNITIES-2026.json"
                or temporal.get("validator_ref")!="../05-audit/validate_beneficence_temporal.py"
                or temporal.get("sources")!=9
                or temporal.get("logic_fixtures")!=16
                or temporal.get("invalid_countervaluations")!=14
                or temporal.get("open_bridges")!=8
                or "open full HTML" not in temporal.get("Galvin2025","")
                or "abstract ONLY" not in temporal.get("Portmore2026","")
                or "Douglas Portmore author" not in temporal.get("Portmore2026","")
                or "abstract only" not in temporal.get("Herman2021","")
                or "article page 405" not in temporal.get("Duindam2025","")
                or "duty to self" not in temporal.get("historical_context","")
                or temporal.get("no_global_moral_deduction") is not True
                or temporal.get("no_1785_first_edition_facsimile") is not True
                or temporal.get("no_V008_dual_original_imaged") is not True
                or temporal.get("no_new_review_round") is not True
                or temporal.get("no_pilot_scope_expansion") is not True
                or temporal.get("no_actions_ci") is not True
                or temporal.get("independent_philosophy_accepted") is not False
                or temporal.get("full_checkout_python_executed") is not False):
            errors.append("temporal beneficence model falsely promotes Golden-case authority, abstracts, original pages or CI")
    # Hope 2026: an essential local rescue token may follow from an
    # imperfect time-general duty without creating a perfect duty or
    # a directed claim-right. KG-P002 AA4:398 is already in the pilot.
    rescue = temporal.get("case_bridge_2026") if temporal else None
    if rescue:
        if (rescue.get("status")!="open"
            or rescue.get("scope")!="main_P002_AA4:398_textual_anchoring_plus_AA4:424_and_1797_context_only"
            or rescue.get("model_ref")!="RESCUE-CASE-BRIDGE-TYPED-OBLIGATIONS-2026.json"
            or rescue.get("checker_ref")!="../05-audit/validate_rescue_case_bridge.py"
            or rescue.get("first_pilot_anchor")!="AA4:398.08-27 is inside existing KG-P002, no newly counted pages"
            or rescue.get("formal_fixtures")!=16
            or rescue.get("invalidity_witnesses")!=14
            or rescue.get("source_records")!=8
            or rescue.get("open_bridges")!=8
            or "university accepted full searchable manuscript" not in rescue.get("source_Hope","")
            or "not final journal typeset PDF" not in rescue.get("source_Hope","")
            or "direct 405" not in rescue.get("source_Duindam","")
            or "summary only" not in rescue.get("source_Johnson","")
            or "IMPERFECT != token_required" not in rescue.get("classification","")
            or rescue.get("no_independent_philosophical_success") is not True
            or rescue.get("no_1785_facsimile_claim") is not True
            or rescue.get("no_V008_D3_upgrade") is not True
            or rescue.get("no_new_pilot_page") is not True
            or rescue.get("no_new_pass") is not True
            or rescue.get("no_CI_or_Actions") is not True
            or rescue.get("full_checkout_Python_run") is not False
            or rescue.get("final_status")!="not_accepted"):
            errors.append("2026 rescue token/directedness inquiry misstates Kant AA398 or source, proof or CI status")
    # 2026 structural-vs-Kant rescue taxonomy. No formal proof of G2,
    # and no inference from a pivotal life-saving act to a directed legal right.
    taxonomy = rescue.get("structural_taxonomy_2026") if rescue else None
    if taxonomy:
        if (taxonomy.get("status")!="OPEN"
            or taxonomy.get("scope")!="Kant_AA4:398_existing_P002_and_AA4:424_with_later_AA6:230_239_395"
            or taxonomy.get("data_ref")!="RESCUE-STRUCTURAL-DUTY-CLASSIFICATION-2026.json"
            or taxonomy.get("validator_ref")!="../05-audit/validate_rescue_structural_2026.py"
            or taxonomy.get("research_records")!=9
            or taxonomy.get("logic_fixtures")!=18
            or taxonomy.get("countervaluations")!=15
            or taxonomy.get("formal_conditionals")!=3
            or taxonomy.get("case_pairs")!=2
            or taxonomy.get("open_bridges")!=8
            or "NefskyTenenbaum2026 Springer full HTML" not in taxonomy.get("scholar_text_tiers","")
            or "Walla2015 publisher abstract" not in taxonomy.get("scholar_text_tiers","")
            or "different definitions from Kant AA4:424" not in taxonomy.get("new_theoretical_disagreement","")
            or taxonomy.get("no_automatic_normativity_from_counterfactual") is not True
            or taxonomy.get("no_perfect_Kant_equals_structural") is not True
            or taxonomy.get("no_directed_claim_from_token") is not True
            or taxonomy.get("no_legal_compulsion_from_claim") is not True
            or taxonomy.get("independent_philosophical_approval") is not False
            or taxonomy.get("original_1785_facsimile_checked") is not False
            or taxonomy.get("V008_D3_checked") is not False
            or taxonomy.get("no_new_pass") is not True
            or taxonomy.get("no_pilot_denominator_expansion") is not True
            or taxonomy.get("no_actions_ci") is not True
            or taxonomy.get("full_checkout_python_test_executed") is not False):
            errors.append("structural rescue study misrepresented Kant's taxonomy, rights, sources, pilot, or CI status")
    # Harden against silently deleting a whole supplemental research node.
    # Older checkers validated node fields only if the node existed.
    for node_name, node in (
        ("giii", giii),
        ("scoundrel_review", scoundrel),
        ("g2_public_reason", public_reason),
        ("ful_joint_willing_review", joint),
        ("finite_means_supplement", fm),
        ("beneficence_supplement", charity),
        ("temporal_supplement", temporal),
        ("case_bridge_2026", rescue),
    ):
        if not isinstance(node, dict) or not node:
            errors.append("required research evidence node missing: " + node_name)

    # Primary-author APW2012 text must not be replaced by a Duindam index
    # or incorrectly double-counted as full APW2015 journal research.
    triad = rescue.get("maxim_semantics_review") if isinstance(rescue, dict) else None
    if not isinstance(triad, dict):
        errors.append("required research evidence node missing: maxim_semantics_review")
    elif (triad.get("status") != "open"
            or triad.get("scope") != "AA4:398 existing pilot plus AA4:421,423,424 and 1797 AA6:390,393 context_only"
            or triad.get("model_ref") != "CASE-BRIDGE-NONBENEFICENCE-MAXIM-SEMANTICS-2026.json"
            or triad.get("validator_ref") != "../05-audit/validate_case_bridge_nonbeneficence.py"
            or triad.get("source_records") != 6
            or "only index 146 visually checked" not in triad.get("original_author_phd", "")
            or "abstract only" not in triad.get("separate_article", "")
            or "search indexed" not in triad.get("Kleingeld2019", "")
            or "direct PDF and HTML 403" not in triad.get("Zimmermann2025", "")
            or len(triad.get("canonical_three_senses", [])) != 3
            or triad.get("logic_fixtures") != 16
            or triad.get("invalid_countervaluations") != 14
            or triad.get("open_philosophy_bridges") != 8
            or triad.get("no_1785_D3_claim") is not True
            or triad.get("no_V008_D3_claim") is not True
            or triad.get("no_new_pilot_page") is not True
            or triad.get("no_new_review_round") is not True
            or triad.get("no_CI_Actions") is not True
            or triad.get("philosophy_independent_acceptance") != "not_passed"
            or triad.get("python_full_repo_run") is not False):
        errors.append("nonbeneficence maxim/type source evidence overclaimed or philosophical proof falsely passed")
    # Whether one action saves a life is distinct from expected group
    # efficacy, joint rescue role, categorical authority and directed claim.
    causal = taxonomy.get("causal_rescue_2026") if taxonomy else None
    if causal:
        if (causal.get("status")!="OPEN"
            or causal.get("scope")!="existing_AA4:398_primary_and_AA4:430_AA6:230_context_only"
            or causal.get("model_ref")!="POND-DONATION-COUNTERFACTUAL-ROLE-2026.json"
            or causal.get("checker_ref")!="../05-audit/validate_pond_donation_counterfactual.py"
            or causal.get("model_worlds")!=6
            or causal.get("logical_formulas")!=18
            or causal.get("actual_counterassignments")!=16
            or causal.get("formally_conditional_implications")!=2
            or causal.get("graded_source_records")!=8
            or causal.get("unresolved_bridges")!=8
            or "OUTSIDE" not in causal.get("main_correction","")
            or "download 429/not viewed" not in causal.get("Byrne_2025","")
            or "ALLOWS unique timed target B remote donor" not in causal.get("targeted_distance_caveat","")
            or "1797 context" not in causal.get("historical_Kant","")
            or causal.get("no_claim_of_empirical_charity_measurement") is not True
            or causal.get("no_first_edition_D3_upgrade") is not True
            or causal.get("no_V008_two_sides_D3") is not True
            or causal.get("G2_and_case_normativity_open") is not True
            or causal.get("all_logic_only_not_philosophical_success") is not True
            or causal.get("no_new_review_round") is not True
            or causal.get("no_primary_pilot_denominator_change") is not True
            or causal.get("no_actions_CI") is not True
            or causal.get("full_checkout_python_executed") is not False
            or causal.get("independent_philosophy_acceptance")!="not_passed"):
            errors.append("causal-rescue supplement misstates Byrne/Nefsky evidence, moral proof, original edition or CI")
    # Published 2025 objections: group rescue obligations do not
    # automatically transmit to each member's reasons or token duty.
    coll = causal.get("collective_transmission_2026") if causal else None
    # Fail closed on deletion of an already committed research supplement.
    if not coll:
        errors.append("collective rescue joint-to-individual evidence supplement missing")
    else:
        if (coll.get("status")!="OPEN"
            or coll.get("scope")!="cross_scope_joint_rescue_thought_worlds_existing_AA4:398_pilot_plus_1797_AA6:390"
            or coll.get("model_ref")!="COLLECTIVE-RESCUE-JOINT-OUGHT-INDIVIDUAL-REASONS-2026.json"
            or coll.get("validator_ref")!="../05-audit/validate_collective_rescue_transmission.py"
            or "Mellor2025 Wiley full open HTML" not in coll.get("full_html_sources","")
            or "Asker2023 Springer full open HTML" not in coll.get("full_html_sources","")
            or "publisher ABSTRACT only" not in coll.get("limited_source","")
            or "do not alone entail" not in coll.get("main_claim","")
            or "independently grounded reasons" not in coll.get("fairness","")
            or coll.get("worlds")!=8
            or coll.get("logical_tests")!=16
            or coll.get("invalidity_witnesses")!=14
            or coll.get("conditional_valid_inferences")!=2
            or coll.get("source_records")!=6
            or coll.get("unresolved_bridges")!=8
            or "16/16 truth tables" not in coll.get("remote_JS_checks","")
            or coll.get("moral_authority_G2")!="OPEN"
            or coll.get("no_P002_pilot_expansion") is not True
            or coll.get("no_fifth_pass") is not True
            or coll.get("no_original_1785_or_V008_D3") is not True
            or coll.get("no_CI_Actions") is not True
            or coll.get("full_checkout_python_executed") is not False
            or coll.get("independent_philosophy_review")!="not_passed"):
            errors.append("joint-to-individual obligation source, moral normativity, model counts, or no-CI guard overclaimed")
    # Separate legal contract, assigned role, group membership, duty motive and
    # genuine moral worth. Fail closed on deleting this already written node.
    individual = coll.get("individual_reason_2026") if coll else None
    if not individual:
        errors.append("individual rescue reason/source evidence supplement missing")
    else:
        counts = individual.get("numeric", {})
        if (individual.get("status")!="OPEN"
            or individual.get("scope")!="P002_existing_AA4:393_397_398_400_and_later_AA6:220_401_448_454_only"
            or individual.get("model_ref")!="INDIVIDUAL-REASONS-CONTRACT-VIRTUE-MORAL-WORTH-2026.json"
            or individual.get("validator_ref")!="../05-audit/validate_individual_reason_sources_2026.py"
            or "Samuel Kahn full Wiley HTML" not in individual.get("source_2026","")
            or "Nico Dario Müller full Springer HTML" not in individual.get("source_2022","")
            or counts!={"formulas":20,"countermodels":17,"conditional_valid":3,"source_records":10,"open_bridges":8}
            or "GROUP ≠ ROLE ≠ CONTRACT" not in individual.get("key_distinctions","")
            or "only scholarly candidate" not in individual.get("Kahn_first_proposition","")
            or individual.get("no_moral_value_from_success") is not True
            or individual.get("no_contract_from_role") is not True
            or individual.get("no_personal_duty_from_collective_only") is not True
            or individual.get("no_pilot_extension") is not True
            or individual.get("no_fifth_pass") is not True
            or individual.get("no_1785_or_V008_D3_upgrade") is not True
            or individual.get("no_CI_Actions") is not True
            or individual.get("full_checkout_python_run") is not False
            or individual.get("independent_philosophy_acceptance")!="not_passed"):
            errors.append("individual role/contract/Kahn duty motive research was falsely validated")
    # The new Kahn AA4:393 interpretation is only a candidate under existing G-B2.
    gb2_for_kahn = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                         if p.get("id")=="G-B2"), {})
    kahn_candidate = gb2_for_kahn.get("fourth_pass", {}).get("kahn_2026_first_proposition_candidate")
    if not kahn_candidate:
        errors.append("Kahn 2026 first-proposition candidate context node missing")
    elif (kahn_candidate.get("status")!="context_only_OPEN"
          or kahn_candidate.get("scope")!="main_P002_4:393_398_400_plus_later_6:401"
          or "Kahn's unnumbered first proposition" not in kahn_candidate.get("proposal","")
          or "not author-numbered" not in kahn_candidate.get("warning","")
          or kahn_candidate.get("independent_acceptance") is not False):
        errors.append("Kahn 2026 contemporary conjecture promoted as Kant-author-numbered first proposition")
    # 2026 Kahn: moral worth from the good will, not from automatic group
    # duty, contractual compliance, successful outcome or subjective certainty.
    reason = coll.get("individual_reason_2026") if coll else None
    if not reason:
        errors.append("individual reason sources and moral worth research supplement missing")
    else:
        n = reason.get("numeric", {})
        if (reason.get("status")!="OPEN"
            or reason.get("scope")!="P002_existing_AA4:393_397_398_400_and_later_AA6:220_401_448_454_only"
            or reason.get("model_ref")!="INDIVIDUAL-REASONS-CONTRACT-VIRTUE-MORAL-WORTH-2026.json"
            or reason.get("validator_ref")!="../05-audit/validate_individual_reason_sources_2026.py"
            or "Samuel Kahn full Wiley HTML" not in reason.get("source_2026", "")
            or "Müller full Springer HTML" not in reason.get("source_2022", "")
            or "not original printed witnesses" not in reason.get("first_hand", "")
            or "GROUP ≠ ROLE ≠ CONTRACT" not in reason.get("key_distinctions", "")
            or n.get("formulas")!=20 or n.get("countermodels")!=17
            or n.get("conditional_valid")!=3 or n.get("source_records")!=10
            or n.get("open_bridges")!=8
            or "not Kant's own numbered proposition" not in reason.get("Kahn_first_proposition", "")
            or reason.get("no_moral_value_from_success") is not True
            or reason.get("no_contract_from_role") is not True
            or reason.get("no_personal_duty_from_collective_only") is not True
            or reason.get("no_pilot_extension") is not True
            or reason.get("no_fifth_pass") is not True
            or reason.get("no_1785_or_V008_D3_upgrade") is not True
            or reason.get("no_CI_Actions") is not True
            or reason.get("independent_philosophy_acceptance")!="not_passed"
            or reason.get("full_checkout_python_run") is not False):
            errors.append("individual reason / moral worth study makes unsupported claim")
    # AA6:401 allows mistaken OBJECTIVE duty judgments, but conscientious
    # SELF-judgment concerns diligence; do not infer actual rightness or
    # Kantian moral worth from self-reported moral certainty.
    consc = reason.get("conscience_subreview_2024") if reason else None
    if not consc:
        errors.append("Di Giulio 2024 conscience cross-work bridge missing under R-B2")
    elif (consc.get("status")!="OPEN"
          or consc.get("matrix_cases")!=8
          or consc.get("model_ref")!="INDIVIDUAL-REASONS-CONTRACT-VIRTUE-MORAL-WORTH-2026.json#conscience_subreview_2024"
          or consc.get("no_new_review_pass") is not True
          or consc.get("not_independently_accepted") is not True
          or consc.get("no_actions_ci") is not True):
        errors.append("R-B2 conscience case matrix was falsely promoted or erased")
    # New independent source reading forces three different target tests:
    # Saunders defends practical freedom, Esteves asks why finite will is
    # obligated, Sticker shows higher worth does not establish unconditionality.
    # Deleting the entire supplement must fail, not silently pass.
    proof_targets = giii.get("target_reassessment_2026") if giii else None
    if not proof_targets:
        errors.append("Groundwork III target audit is missing")
    else:
        if (proof_targets.get("status")!="OPEN"
            or proof_targets.get("scope")!="AA4:393-400_main_GIII_446-461_context_only_not_new_review"
            or proof_targets.get("model_ref")!="GIII-DEDUCTION-TARGET-COMPETING-INTERPRETATIONS-2026.json"
            or proof_targets.get("validator_ref")!="../05-audit/validate_giii_deduction_targets_2026.py"
            or proof_targets.get("formulas")!=14
            or proof_targets.get("real_counterexamples")!=12
            or proof_targets.get("conditional_formal_validity")!=2
            or proof_targets.get("open_philosophical_bridges")!=8
            or proof_targets.get("graded_sources")!=5
            or len(proof_targets.get("distinct_targets",[]))!=6
            or "screens" not in proof_targets.get("evidence","") and "page images timeout" not in proof_targets.get("evidence","")
            or "Saunders defends freedom entitlement" not in proof_targets.get("scholar_disagreement","")
            or proof_targets.get("no_main_pilot_expansion") is not True
            or proof_targets.get("no_fifth_review_round") is not True
            or proof_targets.get("no_original_1785_page_or_V008_D3") is not True
            or proof_targets.get("no_actions_ci") is not True
            or proof_targets.get("full_checkout_python_run") is not False
            or proof_targets.get("independent_philosophy_acceptance")!="not_passed"):
            errors.append("Groundwork III target audit falsely certified source images, unconditional authority, or new pilot")
    gb2_new_target = gb2_for_kahn.get("fourth_pass", {}).get("giii_target_reassessment_2026")
    if not gb2_new_target:
        errors.append("G-B2 target disagreement evidence is missing")
    elif (gb2_new_target.get("status")!="OPEN_context_not_new_round"
          or "G2 objective unconditional normative priority" not in gb2_new_target.get("bridge","")
          or gb2_new_target.get("different_from_Kahn_value_thesis") is not True
          or gb2_new_target.get("independent_acceptance") is not False
          or gb2_new_target.get("no_actions_ci") is not True):
        errors.append("G-B2 target disagreement wrongly accepted as categorical authority")
    # 2026 open adversarial confrontation: duty motivation can occur with
    # a bad fundamental Gesinnung, so a Kahn iff model is not automatically
    # Bader's signatory moral-worth model. This branch fails on node deletion.
    rival = reason.get("kahn_bader_rival_2026") if reason else None
    if not rival:
        errors.append("Kahn-Bader 2026 rival moral-worth model is missing")
    elif (rival.get("status")!="OPEN"
          or rival.get("model_ref")!="KAHN-BADER-2026-MORAL-WORTH-CONDITIONS.json"
          or rival.get("validator_ref")!="../05-audit/validate_kahn_bader_worth.py"
          or "AA4:390 (preface)" not in rival.get("textual_scope","")
          or "Bader2026 Cambridge chapter 7" not in rival.get("scholar_full_html","")
          or "online 2025-12-16, print 2026" not in rival.get("Bader_publication","")
          or "under added interpretive premises" not in rival.get("rival_condition","")
          or "C=true F=true G=false" not in rival.get("critical_case","")
          or "AA6:401 is 1797" not in rival.get("historical_guard","")
          or rival.get("logic_fixtures")!=22
          or rival.get("nonentailments")!=18
          or rival.get("conditional_valid")!=4
          or rival.get("source_records")!=6
          or rival.get("open_bridges")!=8
          or rival.get("no_G2_acceptance") is not True
          or rival.get("no_new_review_round") is not True
          or rival.get("no_pilot_expansion") is not True
          or rival.get("no_actions_ci") is not True
          or rival.get("full_checkout_python_executed") is not False
          or rival.get("independent_philosophy_accepted") is not False):
        errors.append("Kahn-Bader study overclaims conditional logic, scholarly tiers, historical texts, or moral proof")
    bader_g2 = gb2_for_kahn.get("fourth_pass",{}).get("bader_2026_fundamental_will")
    if not bader_g2:
        errors.append("Bader Gesinnung objection to Kahn first proposition missing")
    elif (bader_g2.get("status")!="OPEN_CONTEXT_ONLY"
          or "Cambridge 2026 print/2025 online" not in bader_g2.get("literature","")
          or "self-interest tie-break" not in bader_g2.get("contrast","")
          or "G2 categorical authority" not in bader_g2.get("unproved","")
          or bader_g2.get("independent_acceptance") is not False
          or bader_g2.get("no_new_round") is not True
          or bader_g2.get("no_CI") is not True):
        errors.append("Bader fundamental-will objection wrongly marked completed")
    # Herman 1983 original journal facsimile: limiting-condition motive and
    # durable good willing, not an automatic moral-worth action count.
    herman = individual.get("herman_1983_original_scan") if individual else None
    if not herman:
        errors.append("Herman1983 scanned source evidence node missing")
    elif (herman.get("status")!="OPEN_CONTEXT_ONLY"
          or herman.get("report_ref")!="../05-audit/HERMAN-1983-PRIMARY-SECONDARY-MOTIVE-GOOD-WILL-2026.md"
          or "PDF page indices 4-7/printed pp236-239" not in herman.get("source","")
          or "limiting-condition duty motive" not in herman.get("primary_secondary","")
          or "post-hoc declaration" not in herman.get("real_motivational_role","")
          or "not quantified" not in herman.get("good_will_count","")
          or "philosophical acceptance OPEN" not in herman.get("scholarly_status","")
          or herman.get("original_1785_facsimile_checked") is not False
          or herman.get("original_1785_V008_D3") is not False
          or herman.get("no_new_pass") is not True
          or herman.get("no_Actions_CI") is not True
          or herman.get("independent_philosophy_accepted") is not False):
        errors.append("Herman1983 limiting motive facsimile evidence, Kant print, or moral acceptance falsely promoted")
    herman_g2 = kahn_candidate.get("herman_1983_limit_motive_context") if kahn_candidate else None
    if not herman_g2:
        errors.append("Herman1983 Kahn-motive context for G-B2 missing")
    elif (herman_g2.get("status")!="OPEN_context_not_additional_review"
          or herman_g2.get("source_ref")!="../05-audit/HERMAN-1983-PRIMARY-SECONDARY-MOTIVE-GOOD-WILL-2026.md"
          or "printed pages236-239 visually inspected" not in herman_g2.get("evidence","")
          or "secondary permission-filter duty motive" not in herman_g2.get("research_question","")
          or herman_g2.get("no_automatic_Kahn_or_Bader_resolution") is not True
          or herman_g2.get("no_G2_authority_acceptance") is not True
          or herman_g2.get("no_Actions_CI") is not True):
        errors.append("Herman1983 context mistakenly used to resolve Kahn/Bader value or G2 authority")
    # R-B3: a truth-value counterexample only establishes non-entailment absent a bridge.
    r_b3 = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                 if p.get("id") == "R-B3"), {})
    if r_b3.get("second_pass"):
        r = r_b3["second_pass"]
        fixture = r.get("formal_fixture", {})
        cv = fixture.get("countervaluation", {})
        senses = r.get("three_necessity_senses", {})
        if (r.get("status") != "open"
                or r.get("philosophy_acceptance") != "not_passed"
                or r.get("no_pilot_scope_expansion") is not True
                or len(r.get("primary_anchors", [])) != 3
                or len(r.get("context_only_anchors", [])) < 2
                or set(senses) != {"N1", "N2", "N3"}
                or (cv.get("R"), cv.get("F"), cv.get("N")) != (True, True, False)
                or fixture.get("result") != "invalid_without_additional_bridge"
                or fixture.get("evidence_type") != "propositional_non_entailment_only_not_historical_Kant_case"
                or len(r.get("missing_bridges", [])) < 4):
            errors.append("R-B3 necessity or formal non-entailment overstated")
    # R-B3 third pass records the actual printed 285 three-stage deduction.
    # Conditional propositional validity does NOT close normative law, typing or definition bridges.
    r_b3 = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                 if p.get("id") == "R-B3"), {})
    if r_b3.get("third_pass"):
        third = r_b3["third_pass"]
        if (third.get("status") != "open"
                or third.get("philosophy_acceptance") != "not_passed"
                or third.get("typed_premise_register_ref") != "R-B3-SCHOENECKER-DEDUCTION.json"
                or third.get("no_pilot_scope_expansion") is not True
                or third.get("stage_ids") != ["subjective", "objective", "conjunction", "definition"]
                or third.get("premise_ids") != ["S1", "S2", "O1", "O2", "M1"]
                or not {3, 4, 14}.issubset(set(third.get("verified_pdf_page_indices", [])))
                or len(third.get("missing_bridges", [])) < 5
                or "still not directly read" not in third.get("source_limit", "")
                or not third.get("audit_ref") or not third.get("checker_ref")):
            errors.append("R-B3 third pass falsely credits Schonecker conditional validity as Kant proof")
    # Kahn 2026's AA4:393 unnumbered 'first proposition' is a
    # contestable reconstruction, not Kant's labeled original argument.
    gb2 = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                if p.get("id")=="G-B2"), {})
    candidate = gb2.get("fourth_pass", {}).get("kahn_2026_first_proposition_candidate")
    if not candidate:
        errors.append("Kahn 2026's unnumbered-first-proposition candidate unexpectedly absent")
    elif (candidate.get("status")!="context_only_OPEN"
          or candidate.get("scope")!="main_P002_4:393_398_400_plus_later_6:401"
          or candidate.get("scholar_url")!="https://onlinelibrary.wiley.com/doi/full/10.1111/phin.70036"
          or "NOT PDF" not in candidate.get("reading","")
          or "may be Kant's unnumbered first proposition" not in candidate.get("proposal","")
          or "not author-numbered" not in candidate.get("warning","")
          or candidate.get("independent_acceptance") is not False):
        errors.append("Kahn 2026 interpretation asserted as Kant author's original numbered proposition or accepted proof")
    # G-B2 author/scholar must stay distinct. Kahn iff is the scholar's
    # explicit 2026 endnote 3 thesis, Di Giulio 2024 is a separate full HTML
    # interpretation of conscience, and 1793/1797 are NOT 1785 first print.
    gproof = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                   if p.get("id")=="G-B2"), {})
    kc = gproof.get("fourth_pass", {}).get("kahn_2026_first_proposition_candidate", {}).get("conscience_di_giulio_2024")
    if not kc:
        errors.append("Di Giulio 2024 conscience cross-work bridge missing under G-B2")
    elif (kc.get("status")!="OPEN"
          or kc.get("scope")!="Kant_AA4:390_393_398_400_with_1793_Religion_AA6:185_186_and_1797_MoM_AA6:401"
          or "Cambridge publisher full open HTML Sections 1-5" not in kc.get("source_scholarly","")
          or "endnote 3" not in kc.get("author_scholar","")
          or kc.get("logic_cases")!=8
          or kc.get("case_matrix_ref")!="INDIVIDUAL-REASONS-CONTRACT-VIRTUE-MORAL-WORTH-2026.json#conscience_subreview_2024"
          or kc.get("independent_moral_acceptance") is not False
          or kc.get("no_subjective_conscience_as_objective_correctness") is not True
          or kc.get("no_blame_waiver_as_moral_worth") is not True
          or kc.get("no_good_will_as_G2_deduction") is not True
          or kc.get("no_1793_1797_as_1785_edition_image") is not True
          or kc.get("no_CI_or_Github_Actions") is not True):
        errors.append("G-B2 conscience and Kahn source tiers/ethical status overclaimed")
    # G-B2 is audited separately from value and formal-law inference bridges.
    if data.get("respect_causality_ref"):
        proof = next((p for h in hypotheses for p in h.get("proof_obligations", [])
                      if p.get("id") == "G-B2"), {})
        follow = proof.get("second_pass", {})
        if (follow.get("status") != "open"
                or follow.get("philosophy_acceptance") != "not_passed"
                or follow.get("causal_model_ref") != data["respect_causality_ref"]
                or len(follow.get("scholarly_alternatives", [])) < 3
                or len(follow.get("missing_bridges", [])) < 4):
            errors.append("G-B2 respect mechanism misclassified as proven")
    premise = data.get("kahn_2026_necessary_condition", {})
    if premise.get("formula") != "W -> (C and D)" or premise.get("status") != "projection_of_explicit_scholar_biconditional_not_complete_position":
        errors.append("necessary projection does not capture Kahn full thesis")
    # Kahn 2026 explicitly asserts IFF in endnote 3; do not downgrade to one-way necessity.
    whole = data.get("kahn_2026_explicit_biconditional_claim", {})
    if (whole.get("formula") != "W <-> (C and D)" or
        whole.get("claim_status") != "explicit_scholar_position_not_independent_kant_proof" or
        "endnote 3" not in whole.get("exact_location", "").lower()):
        errors.append("missing/overstated Kahn 2026 explicit iff in endnote 3")
    witnesses = {x.get("role"): x for x in data.get("countermodels", [])}
    mistaken = witnesses.get("refutes_D_implies_C", {})
    suff = witnesses.get("illustrates_necessity_alone_does_not_entail_sufficiency", {})
    if not (mistaken.get("D") is True and mistaken.get("C") is False and mistaken.get("W") is False):
        errors.append("CM1 is not a countermodel for D implies C")
    if not (suff.get("C") is True and suff.get("D") is True and suff.get("W") is False
            and suff.get("compatible_with_kahn_explicit_biconditional") is False
            and suff.get("valid_for") == "one_way_projection_only_not_counterexample_to_kahn_author_claim"):
        errors.append("CM2 must be labeled as a formal projection test that violates Kahn full iff")
    for case in data.get("illustrative_cases", []) + data.get("countermodels", []):
        if any(type(case.get(k)) is not bool for k in ("C", "D", "W")):
            errors.append(f"{case.get('id')}: non-Boolean logical variables")
        elif case["W"] and not (case["C"] and case["D"]):
            errors.append(f"{case.get('id')}: contradicts assumed Kahn necessary-condition model")
    return errors


def self_test():
    example = {
        "schema_version": "0.2", "unit_id": "KG-P002",
        "first_edition_facsimile_checked": False,
        "verification": {"independent_philosophy_review": "not_checked"},
        "hypotheses": [
            {"id": "P1-R", "source_id": "S1", "proof_obligations": [{"id": "R1", "question": "?", "status": "open"}]},
            {"id": "P1-G", "source_ids": ["S2"], "proof_obligations": [{"id": "G1", "question": "?", "status": "open"}]}
        ],
        "kahn_2026_necessary_condition": {"formula": "W -> (C and D)", "status": "projection_of_explicit_scholar_biconditional_not_complete_position"},
        "kahn_2026_explicit_biconditional_claim": {"formula": "W <-> (C and D)", "claim_status": "explicit_scholar_position_not_independent_kant_proof", "exact_location": "Wiley endnote 3"},
        "countermodels": [
            {"id": "CM1", "role": "refutes_D_implies_C", "C": False, "D": True, "W": False},
            {"id": "CM2", "role": "illustrates_necessity_alone_does_not_entail_sufficiency", "C": True, "D": True, "W": False, "compatible_with_kahn_explicit_biconditional": False, "valid_for": "one_way_projection_only_not_counterexample_to_kahn_author_claim"}
        ],
        "illustrative_cases": []
    }
    assert inspect(example) == []
    bad = json.loads(json.dumps(example))
    bad["countermodels"][0]["C"] = True
    assert inspect(bad)
    bad = json.loads(json.dumps(example))
    bad["hypotheses"][0]["proof_obligations"][0]["status"] = "accepted"
    assert inspect(bad)
    bad = json.loads(json.dumps(example))
    bad["cross_scope_evidence"] = [{"AA_url": "https://example.org", "facsimile_1785": "not_checked"}]
    assert inspect(bad), "evidence-backed model without seven source checks must fail"
    bad = json.loads(json.dumps(example))
    bad["hypotheses"][0]["proof_obligations"][0]["second_pass"] = {
        "status": "accepted", "philosophy_acceptance": "passed",
        "audit_ref": "imagined.md", "missing_bridges": []}
    assert inspect(bad), "premature second-pass acceptance must fail"
    bad = json.loads(json.dumps(example))
    bad["kahn_2026_explicit_biconditional_claim"]["formula"] = "W -> (C and D)"
    assert inspect(bad), "removing Kahn's iff must fail"
    bad = json.loads(json.dumps(example))
    bad["countermodels"][1]["compatible_with_kahn_explicit_biconditional"] = True
    assert inspect(bad), "mislabeling CM2 as Kahn-compatible must fail"
    bad = json.loads(json.dumps(example))
    bad["respect_causality_ref"] = "G-B2-RESPECT-CAUSAL-MODEL.json"
    assert inspect(bad), "G-B2 causality graph without open second-pass review must fail"
    bad = json.loads(json.dumps(example))
    bad["cross_scope_evidence"] = [{"AA_url": "https://example.org", "facsimile_1785": "not_checked"}]
    bad["hypotheses"] = [
        {"id": "P1-R", "source_id": "S1", "proof_obligations": [
            {"id": "R-B1", "question": "?", "status": "open", "first_pass": {"finding":"textual_anchor_located_not_proof", "anchors":"aa", "unresolved_bridge":"?"}},
            {"id": "R-B2", "question": "?", "status": "open", "first_pass": {"finding":"textual_anchor_located_not_proof", "anchors":"aa", "unresolved_bridge":"?"}},
            {"id": "R-B3", "question": "?", "status": "open", "first_pass": {"finding":"textual_anchor_located_not_proof", "anchors":"aa", "unresolved_bridge":"?"}}
        ]},
        {"id": "P1-G", "source_ids": ["S2"], "proof_obligations": [
            {"id": k, "question": "?", "status": "open", "first_pass": {"finding":"textual_anchor_located_not_proof", "anchors":"aa", "unresolved_bridge":"?"}}
            for k in ("G-B1","G-B2","G-B3","G-B4")
        ]}
    ]
    bad["logical_vocabulary"] = {k: "separate variable" for k in ("B","D","L","C","W")}
    bad["semantic_warning"] = "distinguish subjective motive from law"
    bad["hypotheses"][1]["proof_obligations"][1]["third_pass"] = {
        "status": "accepted", "philosophy_acceptance": "passed",
        "cross_work_anchors": ["AA5:76"] * 3,
        "missing_bridges": ["a", "b", "c"],
        "noller_reading_level": "not the full monograph"}
    assert inspect(bad), "premature G-B2 third pass acceptance must fail"
    bad = json.loads(json.dumps(example))
    bad["respect_causality_ref"] = "G-B2-RESPECT-CAUSAL-MODEL.json"
    bad["hypotheses"][1]["proof_obligations"][0]["id"] = "G-B2"
    bad["hypotheses"][1]["proof_obligations"][0]["fourth_pass"] = {
        "status": "accepted", "philosophy_acceptance": "passed"}
    assert inspect(bad), "G-B2 fourth-pass premature acceptance must fail"
    print("PASS: valid fixture + nine deliberate logical/evidence failures rejected")


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
        return 0
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        problems = inspect(data)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2
    if problems:
        for problem in problems:
            print("FAIL:", problem, file=sys.stderr)
        return 1
    print("PASS: hypotheses, open proof obligations and countermodel structure (not philosophy)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
