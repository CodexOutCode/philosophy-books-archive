#!/usr/bin/env python3
"""Fail-closed JSON/SVG alignment check. Does not audit Kant's arguments or page images."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "{http://www.w3.org/2000/svg}"
FILES = (
    ("KG-P001", "KG-P001-argument-network.json", "KG-P001-argument-network.svg"),
    ("KG-P002", "KG-P002-duty-argument-network.json", "KG-P002-duty-argument-network.svg"),
)


def inspect_graph(data, svg):
    issues = []
    unit = data.get("unit_id", "unknown")
    nodes, edges = data.get("nodes", []), data.get("edges", [])
    ids = [n.get("id") for n in nodes]
    eids = [e.get("id") for e in edges]
    if not nodes or not edges:
        issues.append(f"{unit}: empty graph")
    if len(ids) != len(set(ids)) or len(eids) != len(set(eids)):
        issues.append(f"{unit}: duplicate IDs")
    for node in nodes:
        if not node.get("source_anchors") or not node.get("statement"):
            issues.append(f"{unit}: node missing evidence or statement {node.get('id')}")
    for edge in edges:
        if edge.get("from") not in ids or edge.get("to") not in ids:
            issues.append(f"{unit}: dangling edge {edge.get('id')}")
        if not edge.get("source_anchors") or not edge.get("rationale"):
            issues.append(f"{unit}: undocumented edge {edge.get('id')}")
        if edge.get("type") == "entails" and edge.get("status") != "accepted_bounded":
            issues.append(f"{unit}: unreviewed strict entailment {edge.get('id')}")
    if svg.tag != SVG + "svg":
        return issues + [f"{unit}: invalid SVG root"]
    labels = " ".join("".join(t.itertext()) for t in svg.iter(SVG + "text"))
    for node in nodes:
        suffix = node.get("id", "").split("-")[-1]
        if suffix + "｜" not in labels:
            issues.append(f"{unit}: SVG node label missing {suffix}")
    edge_map = {e["id"]: e for e in edges}
    found = []
    for group in svg.iter(SVG + "g"):
        if "marker-end" not in group.attrib:
            continue
        for path in group.findall(SVG + "path"):
            code = path.get("data-edge-id")
            found.append(code)
            if code not in edge_map:
                issues.append(f"{unit}: unregistered arrow {code}")
            elif edge_map[code].get("type") != path.get("data-edge-type"):
                issues.append(f"{unit}: wrong type for {code}")
    if len(found) != len(set(found)):
        issues.append(f"{unit}: duplicate arrow ID")
    if set(found) != set(eids):
        issues.append(f"{unit}: JSON/SVG edge mismatch {set(eids) ^ set(found)}")
    return issues


def inspect_version(data, registry):
    if data.get("unit_id") != "KG-P002":
        return []
    n = next((n for n in data["nodes"] if n["id"] == "KG-P002-N5"), {})
    v = next((v for v in registry["records"] if v["id"] == "V-003"), {})
    result = []
    if "K-PRI-10:1786:printed-page-13" not in n.get("source_anchors", []):
        result.append("KG-P002: missing 1786 image anchor")
    if v.get("verification", {}).get("facsimile_1786") != "checked":
        result.append("KG-P002: unverified 1786 image citation")
    if v.get("verification", {}).get("facsimile_1785") != "not_checked":
        result.append("KG-P002: unsupported 1785 image claim")
    if registry.get("two_edition_facsimile_collation_completed") is not False:
        result.append("KG-P002: premature two-edition collation claim")
    return result


def self_test():
    data = {"unit_id": "X",
            "nodes": [{"id": "X-N1", "statement": "A", "source_anchors": ["S"]},
                      {"id": "X-N2", "statement": "B", "source_anchors": ["S"]}],
            "edges": [{"id": "X-E1", "from": "X-N1", "to": "X-N2", "type": "supports",
                       "status": "draft", "rationale": "R", "source_anchors": ["S"]}]}
    start = '<svg xmlns="http://www.w3.org/2000/svg"><text>N1｜A</text><text>N2｜B</text><g marker-end="url(#a)">'
    good = ET.fromstring(start + '<path d="M0 0 L1 1" data-edge-id="X-E1" data-edge-type="supports"/></g></svg>')
    bad = ET.fromstring(start + '<path d="M0 0 L1 1"/></g></svg>')
    assert inspect_graph(data, good) == []
    assert inspect_graph(data, bad)
    print("PASS: valid fixture, missing-edge-ID fixture correctly rejected")


def main():
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
        return 0
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    registry = json.loads((root / "01-sources" / "variant-register.json").read_text(encoding="utf-8"))
    errors = []
    for unit, json_name, svg_name in FILES:
        folder = root / "04-visuals" / "pilot"
        data = json.loads((folder / json_name).read_text(encoding="utf-8"))
        svg = ET.parse(folder / svg_name).getroot()
        if data.get("unit_id") != unit:
            errors.append(f"{unit}: wrong unit ID")
        errors += inspect_graph(data, svg) + inspect_version(data, registry)
        print(f"CHECKED {unit}: {len(data['nodes'])} nodes, {len(data['edges'])} edges")
    if errors:
        for e in errors:
            print("FAIL", e, file=sys.stderr)
        return 1
    print("PASS: registered arrows match across JSON/SVG (not philosophy or visual QA)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
