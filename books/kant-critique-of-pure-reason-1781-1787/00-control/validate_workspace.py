#!/usr/bin/env python3
"""Non-mutating structural preflight for the Kant A/B research workspace.

Run from any directory:
    python3 books/kant-critique-of-pure-reason-1781-1787/00-control/validate_workspace.py

This validates structural consistency only. It does NOT certify a critical edition,
facsimile collation, scholarly arguments, PR mergeability, or GitHub Actions status.
No network access or third-party dependencies are required.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "01-sources"
CHECKED_CSVS = (
    "source-register.csv",
    "b1787-original-print-candidate-ledger.csv",
    "pilot-b-section26-premise-bridge-audit.csv",
    "pilot-b-recognition-b16-b20-crosswalk.csv",
    "pilot-b-section26-three-route-comparison.csv",
    "d22-decomposing-synthesis-hypothesis-ledger.csv",
    "d23-infinity-decomposition-necessity-ledger.csv",
    "d24-bounded-space-domain-transfer-ledger.csv",
    "d25-priority-and-decomposition-countermodel-ledger.csv",
    "d26-world-unity-and-composing-synthesis-ledger.csv",
    "d27-world-unity-quantifier-countermodels.csv",
    "d28-givenness-objective-unity-category-bridge-ledger.csv",
    "d29-object-givenness-cognition-judgment-ledger.csv",
    "d30-section20-21-givenness-scope-ledger.csv",
    "d31-figurative-synthesis-necessity-preformation-ledger.csv",
    "d31-figurative-synthesis-category-necessity-ledger.csv",
    "d32-preformation-objective-necessity-ledger.csv",
    "d33-objective-necessity-license-ledger.csv",
    "d34-a-b-lawfulness-necessity-ledger.csv",
    "d35-schematism-second-analogy-license-ledger.csv",
    "d36-a-b-second-analogy-objective-order-countermodels.csv",
    "d37-a-b-causal-necessity-induction-countermodels.csv",
    "d38-objective-time-causality-countermodels.csv",
    "d39-action-force-substance-dependency-ledger.csv",
    "d40-first-analogy-continuity-ledger.csv",
    "d41-permanence-quantifier-proof-gates-ledger.csv",
    "d42-time-standard-bearer-ledger.csv",
    "d43-third-analogy-dependency-ledger.csv",
    "d44-a-b-reciprocity-license-ledger.csv",
    "d45-reciprocity-exclusivity-ledger.csv",
    "d46-causal-uniqueness-echo-ledger.csv",
    "d47-mfns-premise-import-ledger.csv",
    "d48-matter-quantification-proof-ledger.csv",
    "d49-weighing-inner-sense-quantum-ledger.csv",
    "d50-a-b-mass-balance-bridge-ledger.csv",
    "d51-combustion-reality-criteria-ledger.csv",
    "d52-actual-experience-criteria-ledger.csv",
    "d53-object-reference-actuality-ledger.csv",
    "d54-material-dependence-casewise-criteria-ledger.csv",
    "d55-actuality-casewise-analogies-ledger.csv",
    "d56-first-analogy-refutation-proof-audit.csv",
    "d56-persistence-externality-proof-ledger.csv",
    "d57-permanence-empirical-criterion-ledger.csv",
    "d58-action-actuality-criteria-ledger.csv",
    "d59-objective-event-actuality-ledger.csv",
    "d60-inner-sense-temporal-determination-ledger.csv",
    "d61-outer-intuition-inner-clock-ledger.csv",
    "d62-category-actuality-proof-licenses-ledger.csv",
    "d63-outer-sense-imagination-reality-ledger.csv",
    "d64-material-origin-present-reality-audit-ledger.csv",
    "d65-sensibility-outer-actuality-evidence-ledger.csv",
)
GRAPH = ROOT / "04-visuals" / "pilot-b-d8-argument-map.json"
D55_GRAPH = ROOT / "04-visuals" / "d55-actuality-dependency-argument-map.json"
D56_GRAPH = ROOT / "04-visuals" / "d56-p1-refutation-proof-dependency-map.json"
D56X_GRAPH = ROOT / "04-visuals" / "d56-first-analogy-refutation-map.json"
D57_GRAPH = ROOT / "04-visuals" / "d57-empirical-criterion-outer-reference-map.json"
D58_GRAPH = ROOT / "04-visuals" / "d58-criterion-gates-argument-map.json"
D59_GRAPH = ROOT / "04-visuals" / "d59-objective-event-actuality-proof-gates-map.json"
D60_GRAPH = ROOT / "04-visuals" / "d60-inner-time-externality-proof-gates-map.json"
D61_GRAPH = ROOT / "04-visuals" / "d61-outer-intuition-inner-clock-proof-map.json"
D62_GRAPH = ROOT / "04-visuals" / "d62-category-objectivity-actuality-proof-map.json"
D63_GRAPH = ROOT / "04-visuals" / "d63-outer-sense-imagination-reality-proof-map.json"
D64_GRAPH = ROOT / "04-visuals" / "d64-material-dependence-time-indexed-proof-map.json"
D65_GRAPH = ROOT / "04-visuals" / "d65-sensible-givenness-outer-reality-gates.json"
TODO = ROOT / "00-control" / "TODO.md"


def read_csv(filename: str, errors: list[str]) -> tuple[list[dict[str, str]], list[str]]:
    path = SOURCE_DIR / filename
    if not path.is_file():
        errors.append(f"missing CSV: {path.relative_to(ROOT)}")
        return [], []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.reader(fh, strict=True)
            rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"{filename}: cannot parse CSV: {exc}")
        return [], []
    if not rows:
        errors.append(f"{filename}: empty CSV")
        return [], []
    header = rows[0]
    if not header or not header[0].strip():
        errors.append(f"{filename}: no valid first header")
        return [], []
    if len(header) != len(set(header)):
        errors.append(f"{filename}: duplicate column names")
    result = []
    seen: set[str] = set()
    for line, row in enumerate(rows[1:], 2):
        if not row or (len(row) == 1 and not row[0]):
            continue
        if len(row) != len(header):
            errors.append(
                f"{filename}, row {line}: {len(row)} columns; expected {len(header)}"
            )
            continue
        record = dict(zip(header, row))
        primary = row[0].strip()
        if not primary:
            errors.append(f"{filename}, row {line}: blank primary ID")
        elif primary in seen:
            errors.append(f"{filename}, row {line}: duplicate ID {primary}")
        seen.add(primary)
        result.append(record)
    return result, header


def validate_graph(graph_path: Path, source_ids: set[str], errors: list[str], label: str) -> dict[str, int]:
    if not graph_path.is_file():
        errors.append(f"missing {label} JSON: {graph_path.relative_to(ROOT)}")
        return {"nodes": 0, "edges": 0}
    try:
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"{label} invalid JSON: {exc}")
        return {"nodes": 0, "edges": 0}
    if not isinstance(graph, dict):
        errors.append("argument map root must be an object")
        return {"nodes": 0, "edges": 0}
    nodes, edges = graph.get("nodes"), graph.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        errors.append("argument map nodes and edges must both be arrays")
        return {"nodes": 0, "edges": 0}
    node_ids: set[str] = set()
    for idx, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"node #{idx}: not an object")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id:
            errors.append(f"node #{idx}: missing ID")
            continue
        if node_id in node_ids:
            errors.append(f"duplicate graph node ID {node_id}")
        node_ids.add(node_id)
        refs = node.get("source_refs", [])
        if not isinstance(refs, list):
            errors.append(f"{node_id}: source_refs must be an array")
            continue
        for ref in refs:
            if ref not in source_ids:
                errors.append(f"{node_id}: unregistered source ref {ref}")
    edge_ids: set[str] = set()
    allowed_relations = {
        "SUPPORTS", "REQUIRES", "INFERRED_BY", "QUALIFIES",
        "CONTRADICTS", "REPLIES_TO", "INTERPRETS",
        "ANCHORED_IN", "VARIANT_OF", "DEPENDS_ON",
    }
    for idx, edge in enumerate(edges):
        if not isinstance(edge, dict):
            errors.append(f"edge #{idx}: not an object")
            continue
        edge_id = edge.get("id")
        if not isinstance(edge_id, str) or not edge_id:
            errors.append(f"edge #{idx}: missing ID")
            continue
        if edge_id in edge_ids:
            errors.append(f"duplicate graph edge ID {edge_id}")
        edge_ids.add(edge_id)
        for endpoint in ("from", "to"):
            if edge.get(endpoint) not in node_ids:
                errors.append(f"{edge_id}: unknown {endpoint} endpoint {edge.get(endpoint)}")
        if edge.get("relation") not in allowed_relations:
            errors.append(f"{edge_id}: unknown relation {edge.get('relation')}")
    return {"nodes": len(nodes), "edges": len(edges)}


def validate_todo(errors: list[str]) -> int:
    if not TODO.is_file():
        errors.append("missing canonical TODO.md")
        return 0
    lines = TODO.read_text(encoding="utf-8").splitlines()
    ids = re.findall(r"^\|\s*(K[0-9]+)\s*\|", "\n".join(lines), re.M)
    seen: set[str] = set()
    for key in ids:
        if key in seen:
            errors.append(f"duplicate TODO key {key}")
        seen.add(key)
    return len(ids)


def main() -> int:
    errors: list[str] = []
    csv_counts: dict[str, int] = {}
    source_ids: set[str] = set()
    for filename in CHECKED_CSVS:
        records, header = read_csv(filename, errors)
        csv_counts[filename] = len(records)
        if filename == "source-register.csv" and header:
            source_ids = {r[header[0]] for r in records}
    graph_count = validate_graph(GRAPH, source_ids, errors, "pilot argument map")
    d55_graph_count = validate_graph(D55_GRAPH, source_ids, errors, "D55 argument map")
    d56_graph_count = validate_graph(D56_GRAPH, source_ids, errors, "D56 argument map")
    d57_graph_count = validate_graph(D57_GRAPH, source_ids, errors, "D57 argument map")
    d58_graph_count = validate_graph(D58_GRAPH, source_ids, errors, "D58 argument map")
    d59_graph_count = validate_graph(D59_GRAPH, source_ids, errors, "D59 argument map")
    d60_graph_count = validate_graph(D60_GRAPH, source_ids, errors, "D60 argument map")
    d61_graph_count = validate_graph(D61_GRAPH, source_ids, errors, "D61 argument map")
    d62_graph_count = validate_graph(D62_GRAPH, source_ids, errors, "D62 argument map")
    d63_graph_count = validate_graph(D63_GRAPH, source_ids, errors, "D63 argument map")
    d64_graph_count = validate_graph(D64_GRAPH, source_ids, errors, "D64 argument map")
    d65_graph_count = validate_graph(D65_GRAPH, source_ids, errors, "D65 argument map")
    d56x_graph_count = validate_graph(D56X_GRAPH, source_ids, errors, "D56X supplemental argument map")
    todo_count = validate_todo(errors)
    print(json.dumps(
        {"ok": not errors, "csv_records": csv_counts,
         "graphs": {"pilot": graph_count, "d55": d55_graph_count, "d56": d56_graph_count, "d56x": d56x_graph_count, "d57": d57_graph_count, "d58": d58_graph_count, "d59": d59_graph_count, "d60": d60_graph_count, "d61": d61_graph_count, "d62": d62_graph_count, "d63": d63_graph_count, "d64": d64_graph_count, "d65": d65_graph_count},
         "todo_tasks": todo_count, "errors": errors},
        indent=2, ensure_ascii=False
    ))
    if errors:
        print("Structural preflight FAILED (no repository files were changed).", file=sys.stderr)
        return 1
    print("Structural preflight passed. This is NOT CI or scholarly acceptance.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
