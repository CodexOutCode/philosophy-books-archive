#!/usr/bin/env python3
"""Offline structural guard for the BK3 same-compound-maxim study. No CI/actions."""
import json
import pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "03-comparisons" / "FRIENDSHIP-COMPOUND-MAXIM-BASING-STRESS-2026.json"

def validate(doc):
    assert doc["status"] == "AUTHOR_SIDE_OPEN_NOT_INDEPENDENTLY_ACCEPTED"
    scope = doc["scope"]
    assert scope["primary_pilot"] == "AA4:393-400 / KG-P002 AA4:397-400"
    assert scope["facsimile_1785_new_evidence"] is False
    assert scope["variant_v008_two_sided_d3"] is False
    assert scope["independent_proof_obligations_accepted"] == "0/7"
    assert scope["ci_or_actions_executed"] is False
    cases = doc["scenarios"]
    assert len(cases) == 8
    assert len({x["id"] for x in cases}) == len(cases)
    ids = [x["actual_maxim_id"] for x in cases]
    assert len(set(ids)) == len(ids)
    assert len({x["maxim_template_id"] for x in cases}) == 1
    for x in cases:
        m = x["actual_maxim_id"]
        assert x["normative_review"]["maxim_id"] == m
        assert x["motive_review"]["maxim_id"] == m
        assert x["action_token_id"]
        assert x["epistemic_level"] == "STIPULATED_THEORY_CASE_NOT_EMPIRICAL"
        assert x["philosophical_independent_acceptance"] is False
        for field in ("gate", "second_order_reason_uptake", "kant_aa400_determining_ground"):
            assert x["motive_review"][field], (x["id"], field)
        assert set(x["theory_verdicts"]) == {"kahn_2026", "herman_1981", "bader_2026"}
    by = {x["id"]: x for x in cases}
    assert by["F02"]["motive_review"]["gate"] == "NONE_STIPULATED"
    assert by["F03"]["motive_review"]["gate"] == "UNKNOWN"
    assert by["F06"]["normative_review"]["objective_conformity"] == "C_FALSE_STIPULATED"
    assert "NO_W_KAHN" in by["F06"]["theory_verdicts"]["kahn_2026"]
    assert by["F08"]["motive_review"]["kant_aa400_determining_ground"] == "MICRO_UNKNOWN"
    bad = doc["invalid_inferences"]
    assert len(bad) == 12 and len(set(x["id"] for x in bad)) == 12
    assert all(x["must_reject"] is True for x in bad)
    assert len(doc["open_bridges"]) == 4
    assert all(x["status"] == "OPEN" for x in doc["open_bridges"])

def test_negative():
    import copy
    original = json.loads(DATA.read_text(encoding="utf-8"))
    tampered = copy.deepcopy(original)
    tampered["scenarios"][0]["motive_review"]["maxim_id"] = "UNRELATED_MAXIM"
    try: validate(tampered)
    except AssertionError: pass
    else: raise AssertionError("cross-maxim join was accepted")
    tampered = copy.deepcopy(original)
    tampered["scope"]["facsimile_1785_new_evidence"] = True
    try: validate(tampered)
    except AssertionError: pass
    else: raise AssertionError("unearned original facsimile gate was accepted")
    tampered = copy.deepcopy(original)
    tampered["scenarios"][5]["theory_verdicts"]["kahn_2026"] = "YES_W_KAHN"
    try: validate(tampered)
    except AssertionError: pass
    else: raise AssertionError("false C was allowed to imply Kahn W")
    tampered = copy.deepcopy(original)
    tampered["scenarios"][7]["motive_review"]["kant_aa400_determining_ground"] = ""
    try: validate(tampered)
    except AssertionError: pass
    else: raise AssertionError("missing micro-level ground passed")

if __name__ == "__main__":
    validate(json.loads(DATA.read_text(encoding="utf-8")))
    test_negative()
    print("Author-side structural checks passed; NOT independent philosophy/edition/CI acceptance")
