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
    assert d["research_status"] == "AUTHOR_STUDY_OPEN"
    assert (s["primary_pilot"],s["main_card"]) == ("AA4:393-400","KG-P002 AA4:397-400")
    assert s["kant_1785_facsimile_newly_checked"] is False
    assert s["v008_both_editions_imaged"] is False
    assert s["github_actions_ci_executed"] is False
    assert s["independent_philosophical_proofs_passed"] == 0
    assert s["proof_obligations_total"] == 7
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
        lambda z:z["new_open_bridges"][0].update(status="PASS")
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
