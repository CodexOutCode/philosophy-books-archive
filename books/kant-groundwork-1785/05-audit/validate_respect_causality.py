#!/usr/bin/env python3
"""Validate Kant G-B2 argument annotation provenance, NOT the truth of a theory."""
import json
import sys
from pathlib import Path

MODEL = Path(__file__).resolve().parents[1] / "03-comparisons" / "G-B2-RESPECT-CAUSAL-MODEL.json"
ATT = {"T1": ("J", "D"), "T2": ("N", "R"), "T3": ("J", "R")}
HYP = {"H1": ("D", "R"), "H2": ("R", "D")}


def inspect(m):
    problems = []
    if m.get("unit_id") != "KG-P002-G-B2" or m.get("schema_version") != "0.1":
        problems.append("unexpected schema/unit")
    ed = m.get("editions", {})
    if ed.get("first_edition_original_image") != "not_checked":
        problems.append("1785 original image evidence overstated")
    if m.get("independent_review") is not False:
        problems.append("independent acceptance falsely asserted")
    nodes = {n.get("id") for n in m.get("nodes", [])}
    if nodes != {"J", "N", "R", "D", "A"} or len(m.get("nodes", [])) != 5:
        problems.append("five causal-layer nodes required")
    edges = m.get("edges", [])
    if len(edges) != 5 or len({x.get("id") for x in edges}) != 5:
        problems.append("unexpected edge count or duplicate ids")
    byid = {x.get("id"): x for x in edges}
    if set(byid) != set(ATT) | set(HYP):
        problems.append("missing/foreign causal edges")
    for eid, (fr, to) in ATT.items():
        e = byid.get(eid, {})
        if (e.get("from"), e.get("to"), e.get("kind")) != (fr, to, "textual_claim"):
            problems.append(f"{eid} original textual direction incorrect")
        if not e.get("anchor"):
            problems.append(f"{eid} source anchor missing")
    for eid, (fr, to) in HYP.items():
        e = byid.get(eid, {})
        if (e.get("from"), e.get("to"), e.get("kind")) != (fr, to, "interpretive_hypothesis"):
            problems.append(f"{eid} scholarly hypothesis misclassified")
        if e.get("status") != "disputed":
            problems.append(f"{eid} unresolved interpretation prematurely accepted")
    forbidden = m.get("forbidden_inferences", [])
    if {x.get("id") for x in forbidden} != {"F1", "F2", "F3"} or len(forbidden) != 3:
        problems.append("missing forbidden inferences")
    if not any(x.get("from") == "R" and x.get("to") == "J" for x in forbidden):
        problems.append("respect must not create normative validity")
    if any(x.get("from") == "R" and x.get("to") == "J" for x in edges):
        problems.append("respect incorrectly encoded as cause of normative law")
    readings = m.get("alternative_readings", [])
    if {x.get("id") for x in readings} != {"intellectualist", "affectivist", "compatibilist_Noller"}:
        problems.append("three alternative positions required")
    if any(x.get("validated") is not False for x in readings):
        problems.append("philosophical alternatives prematurely accepted")
    noller = next((x for x in readings if x.get("id") == "compatibilist_Noller"), {})
    if "abstract_only" not in noller.get("evidence_level", ""):
        problems.append("Noller not read as full text")
    return problems


def self_test():
    base = {
        "unit_id": "KG-P002-G-B2", "schema_version": "0.1",
        "editions": {"first_edition_original_image": "not_checked"},
        "independent_review": False,
        "nodes": [{"id": x} for x in ("J", "N", "R", "D", "A")],
        "edges": [
            {"id": k, "from": a, "to": b, "kind": "textual_claim", "anchor": "AA4:400-401"}
            for k, (a, b) in ATT.items()
        ] + [
            {"id": k, "from": a, "to": b, "kind": "interpretive_hypothesis", "status": "disputed"}
            for k, (a, b) in HYP.items()
        ],
        "forbidden_inferences": [
            {"id": "F1", "from": "R", "to": "J"},
            {"id": "F2", "from": "J", "to": "A"},
            {"id": "F3", "from": "R", "to": "A"}
        ],
        "alternative_readings": [
            {"id": x, "validated": False, "evidence_level": (
                "Noller publisher abstract_only" if x == "compatibilist_Noller" else "SEP discussion"
            )}
            for x in ("intellectualist", "affectivist", "compatibilist_Noller")
        ],
    }
    assert not inspect(base), inspect(base)
    def faulty(change):
        wrong = json.loads(json.dumps(base))
        change(wrong)
        assert inspect(wrong), "deliberately invalid example was accepted"
    faulty(lambda x: x["edges"][4].update(kind="textual_claim"))
    faulty(lambda x: x["edges"][2].update(from_="R", to="J", **{"from": "R"}))
    faulty(lambda x: x["editions"].update(first_edition_original_image="checked"))
    faulty(lambda x: x["alternative_readings"][2].update(evidence_level="full_paper_read"))
    print("PASS: valid fixture and 4 distinct forbidden-claim fixtures")


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
        return 0
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else MODEL
    try:
        issues = inspect(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print("FAIL:", exc, file=sys.stderr)
        return 2
    if issues:
        for x in issues:
            print("FAIL:", x, file=sys.stderr)
        return 1
    print("PASS: G-B2 causality annotations and evidence boundaries (not philosophical proof)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
