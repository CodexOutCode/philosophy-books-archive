"""N18 independent read-only audit; JSON report goes to stdout only.

Adapted from the N17 read-only harness, with fresh N18 expectations and direct
HTML extraction, all-213 span/hash checks, exact frozen-file reconciliation,
and an optional --artifacts manifest check. Semantic and visual judgments are
recorded separately in AUDIT.md. No repository file is written by this script.
"""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import argparse
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pypdf import PdfReader


def sha(data):
    return hashlib.sha256(data).hexdigest()


def gitblob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def norm(value):
    return " ".join(value.split())


class ParagraphParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.active = None
        self.paragraphs = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "p":
            assert self.active is None, "Unexpected nested paragraph"
            self.active = []

    def handle_endtag(self, tag):
        if tag.lower() == "p" and self.active is not None:
            self.paragraphs.append(norm("".join(self.active)))
            self.active = None

    def handle_data(self, data):
        if self.active is not None:
            self.active.append(data)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book-root", type=Path, required=True)
    ap.add_argument("--source-html", type=Path, required=True)
    ap.add_argument("--paragraphs", type=Path, required=True)
    ap.add_argument("--baseline", type=Path, required=True)
    ap.add_argument("--artifacts", type=Path)
    args = ap.parse_args()
    B = args.book_root.resolve()
    repo = B.parents[1]
    read = lambda rel: json.loads((B / rel).read_text())
    D = read("02-annotations/sentence-samples/N18-belief-decline-units.json")
    units = D["dossiers"][0]["sentences"]
    context = {p["id"]: p for p in D["complete_context_paragraphs"]}
    index = {p["id"]: p for p in read("01-sources/paragraph-index.json")}
    source_paras = {p["id"]: p["text"] for p in json.loads(args.paragraphs.read_text())}
    html_bytes = args.source_html.read_bytes()
    charset = re.search(br"charset\s*=\s*([A-Za-z0-9_-]+)", html_bytes).group(1).decode()
    hp = ParagraphParser()
    hp.feed(html_bytes.decode(charset))
    expected_context = [f"B2C4-P{i:03}" for i in range(5, 11)]
    assert list(context) == expected_context
    context_results = []
    positions = []
    for a in expected_context:
        p = context[a]
        assert p["text"] == source_paras[a]
        assert sha(p["text"].encode()) == p["sha256"] == index[a]["sha256"]
        hits = [i for i, t in enumerate(hp.paragraphs) if t == p["text"]]
        assert len(hits) == 1, (a, hits)
        positions.append(hits[0])
        context_results.append({"anchor": a, "sha256": p["sha256"], "codepoints": len(p["text"]), "html_p_index_zero_based": hits[0], "exact_match": True})
    assert positions == list(range(positions[0], positions[0] + 6))
    assert D["dossiers"][0]["paragraph_anchors"] == expected_context[2:5]
    assert D["dossiers"][0]["parent_annotation_id"] == "LB-24"
    assert D["dossiers"][0]["related_annotation_ids"] == ["LB-13"]
    assert "condamnée" in context["B2C4-P009"]["text"]
    assert "[p. 130]" in context["B2C4-P007"]["text"]
    expected_dimensions = {"translation_zh", "referents_zh", "quantifiers_connectives_zh", "inference_and_hidden_bridge_zh", "descriptive_to_normative_zh", "context_and_counterevidence_zh", "modern_testability_zh"}
    sentence_results = []
    assert len(units) == D["dossiers"][0]["sentence_count"] == 11
    for u in units:
        p = context[u["paragraph_anchor"]]["text"]
        sp = u["span_codepoints"]
        text = u["exact_text_fr"]
        assert p[sp["start_inclusive"]:sp["end_exclusive"]] == text
        assert sha(text.encode()) == u["sha256"]
        assert u["sentence_id"] == f'{u["paragraph_anchor"]}-S{u["ordinal_in_paragraph"]:02}-{u["sha256"][:12]}'
        assert {k for k in u if k.endswith("_zh")} == expected_dimensions
        assert all(isinstance(u[k], str) and u[k].strip() for k in expected_dimensions)
        sentence_results.append({"id": u["sentence_id"], "sha256": u["sha256"], "span": sp, "seven_dimensions": True})
    for a, count in [("B2C4-P007", 6), ("B2C4-P008", 2), ("B2C4-P009", 3)]:
        selected = [u for u in units if u["paragraph_anchor"] == a]
        assert len(selected) == count
        assert [u["ordinal_in_paragraph"] for u in selected] == list(range(1, count + 1))
        assert " ".join(u["exact_text_fr"] for u in selected) == context[a]["text"]
        cursor = 0
        for u in selected:
            assert u["span_codepoints"]["start_inclusive"] == cursor
            cursor = u["span_codepoints"]["end_exclusive"] + 1
        assert cursor - 1 == len(context[a]["text"])
        masked = re.sub(r"\[p\.\s*\d+\]", "[page]", context[a]["text"])
        assert len(re.findall(r"\.(?=\s|$)", masked)) == count
    md = (B / "02-annotations/sentence-samples/N18-belief-decline-reading.md").read_text()
    for u in units:
        assert md.count("## " + u["sentence_id"]) == 1
        for key in expected_dimensions:
            assert u[key] in md
        assert "原句：" + u["exact_text_fr"] in md
    for a, p in context.items():
        assert f'### {a}\n{p["text"]}' in md

    registry = read("02-annotations/sentence-samples/ALL-SAMPLES.json")
    all_results = []
    old_hashes = []
    n12_excerpts = []
    set_results = []
    total_dossiers = 0
    checked_source_paragraphs = set()
    for entry in registry["sets"]:
        f = B / "02-annotations/sentence-samples" / entry["path"]
        assert sha(f.read_bytes()) == entry["sha256"]
        ds = json.loads(f.read_text())["dossiers"]
        ss = [u for d in ds for u in d["sentences"]]
        assert len(ds) == entry["dossiers"]
        assert len(ss) == entry["complete_sentences"]
        total_dossiers += len(ds)
        for u in ss:
            a = u["paragraph_anchor"]
            sp = u["span_codepoints"]
            assert source_paras[a][sp["start_inclusive"]:sp["end_exclusive"]] == u["exact_text_fr"], u["sentence_id"]
            assert sha(u["exact_text_fr"].encode()) == u["sha256"]
            if a not in checked_source_paragraphs:
                assert sha(source_paras[a].encode()) == index[a]["sha256"]
                assert source_paras[a] in hp.paragraphs, a
                checked_source_paragraphs.add(a)
            all_results.append({"stage": entry["stage"], "id": u["sentence_id"], "sha256": u["sha256"], "source_span_match": True})
        if entry["stage"] != "N18":
            old_hashes.extend(u["sha256"] for u in ss)
        if entry["stage"] == "N12":
            n12_excerpts = [u for d in ds for u in d["quoted_excerpt_units"]]
            assert len(n12_excerpts) == entry["quoted_excerpt_segments_not_counted"] == 3
            assert not {u["sentence_id"] for u in n12_excerpts}.intersection(u["sentence_id"] for u in ss)
        set_results.append({"stage": entry["stage"], "sentences": len(ss), "dossiers": len(ds), "file_sha256": entry["sha256"], "file_sha256_matches": True})
    all_hashes = [u["sha256"] for u in all_results]
    assert len(old_hashes) == len(set(old_hashes)) == 202
    assert not set(old_hashes).intersection(u["sha256"] for u in units)
    assert len(all_hashes) == len(set(all_hashes)) == registry["complete_sentence_count"] == 213
    assert total_dossiers == registry["dossier_count"] == 18
    assert not registry["full_book_sentence_coverage"]
    assert D["coverage"] == {"new_complete_sentences": 11, "previous_complete_sentences": 202, "total_selected_complete_sentences": 213, "full_book_coverage": False}

    G = read("04-visuals/N18-argument-controls.json")
    C = read("04-visuals/N18-argument-controls.canvas")
    nodes = {n["id"]: n for n in G["nodes"]}
    edges = {e["id"]: (e["source"], e["target"]) for e in G["edges"]}
    assert len(G["nodes"]) == len(nodes) == len(C["nodes"]) == 10
    assert len(G["edges"]) == len(edges) == len(C["edges"]) == 11
    assert set(nodes) == {n["id"] for n in C["nodes"]}
    assert edges == {e["id"]: (e["fromNode"], e["toNode"]) for e in C["edges"]}
    for n in C["nodes"]:
        assert nodes[n["id"]]["label"] in n["text"]
        assert n["width"] > 0 and n["height"] > 0 and n["type"] == "text"
        assert all(a in n["text"] for a in nodes[n["id"]]["anchors"])
    for e in C["edges"]:
        ge = next(v for v in G["edges"] if v["id"] == e["id"])
        assert ge["relation"] in e["label"]
    for x in G["nodes"] + G["edges"]:
        assert x["anchors"] and all(a in context for a in x["anchors"])
        assert x["source_id"] == "S01" and x["revision_trigger"]
    assert G["not_causal_estimates"]
    dot = (B / "04-visuals/N18-argument-controls.dot").read_text()
    dot_nodes = {a: json.loads('"' + label + '"') for a, label in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$', dot, re.M)}
    dot_edges = {eid: (s, t) for s, t, eid in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$', dot, re.M)}
    assert set(dot_nodes) == set(nodes) and dot_edges == edges
    for nid, label in dot_nodes.items():
        assert nodes[nid]["label"] in label
        assert all(a in label for a in nodes[nid]["anchors"])
    svg = ET.parse(B / "04-visuals/N18-argument-controls.svg")
    ns = {"s": "http://www.w3.org/2000/svg"}
    svg_nodes, svg_edges = {}, {}
    for el in svg.findall('.//s:g', ns):
        if el.attrib.get("class") == "node":
            svg_nodes[el.find("s:title", ns).text] = [t.text for t in el.findall("s:text", ns)]
        elif el.attrib.get("class") == "edge":
            pair = tuple(el.find("s:title", ns).text.split("->"))
            texts = [t.text for t in el.findall("s:text", ns)]
            assert len(texts) == 1
            svg_edges[texts[0]] = pair
    assert set(svg_nodes) == set(nodes) and svg_edges == edges
    for nid, labels in svg_nodes.items():
        assert nodes[nid]["label"] in labels
        assert all(a in labels for a in nodes[nid]["anchors"])

    main_graph = read("04-visuals/argument-network-complete.json")
    main_canvas = read("04-visuals/claim-workbench.canvas")
    assert len(main_graph["nodes"]) == len(main_canvas["nodes"]) == 55
    assert len(main_graph["edges"]) == len(main_canvas["edges"]) == 102
    assert len({n["id"] for n in main_graph["nodes"]}) == 55
    assert len({n["id"] for n in main_canvas["nodes"]}) == 55
    assert {n["id"] for n in main_graph["nodes"]} == {n["id"] for n in main_canvas["nodes"]}
    assert Counter((e["source"], e["target"]) for e in main_graph["edges"]) == Counter((e["fromNode"], e["toNode"]) for e in main_canvas["edges"])
    for e in main_graph["edges"]:
        if "id" in e:
            matches = [c for c in main_canvas["edges"] if c["id"] == e["id"]]
            assert len(matches) == 1
            assert (matches[0]["fromNode"], matches[0]["toNode"]) == (e["source"], e["target"])

    baseline = json.loads(args.baseline.read_text())
    assert len(baseline) == 332
    historical = [x for x in baseline if "/05-audit/" in x["path"] or x["path"].endswith(".pdf") or ("/sentence-samples/" in x["path"] and Path(x["path"]).name not in {"ALL-SAMPLES.json", "ALL-SAMPLES.md"})]
    changed = []
    for x in baseline:
        p = repo / x["path"]
        assert p.is_file(), x["path"]
        if gitblob(p.read_bytes()) != x["sha"]:
            changed.append(x["path"])
    assert len(historical) == 155
    assert not set(changed).intersection(x["path"] for x in historical)
    declared_guard = read("05-audit/N18/HISTORICAL-GUARD.json")
    assert declared_guard["checked"] == len(declared_guard["files"]) and declared_guard["all_unchanged"]
    historical_map = {x["path"]: x["sha"] for x in historical}
    assert historical_map == {x["path"]: x["sha"] for x in declared_guard["files"]}

    pdf = B / "04-visuals/N18-belief-decline-reading.pdf"
    P = PdfReader(pdf)
    assert len(P.pages) == 13
    squash = lambda v: re.sub(r"\s+", "", v)
    for page, u in zip(P.pages[1:12], units):
        text = page.extract_text()
        assert u["sentence_id"] in text
        assert squash(u["exact_text_fr"]) in squash(text)
        for dim in expected_dimensions:
            assert squash(u[dim]) in squash(text), (u["sentence_id"], dim)
    validators = {}
    # Compare the entire book tree, not only historical reports, before/after.
    before = {str(p.relative_to(B)): sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    for name in ["validate.py", "validate_n18.py"]:
        result = subprocess.run([sys.executable, str(B / "tools" / name)], capture_output=True, text=True, check=True)
        validators[name] = json.loads(result.stdout)
    after = {str(p.relative_to(B)): sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    assert before == after
    artifact_results = None
    if args.artifacts:
        manifest = json.loads(args.artifacts.read_text())
        assert len(manifest) == 19
        artifact_results = {p: sha((B / p).read_bytes()) == h for p, h in manifest.items()}
        assert all(artifact_results.values())
    print(json.dumps({
        "status": "pass",
        "scope": "N18 source, sentence, all-213 registry/hash/span, graph, PDF text and frozen-history audit; semantic and rendered visual review recorded separately in AUDIT.md",
        "source_html": {"sha256": sha(html_bytes), "encoding_from_meta": charset, "normalization": "HTML entities decoded; visible paragraph text retained including page spans; whitespace runs collapsed", "six_consecutive_paragraphs_match": True, "condamnee_original_spelling_preserved": True},
        "contexts": context_results,
        "sentences": sentence_results,
        "new_complete_sentences": 11,
        "old_complete_sentences": 202,
        "total_unique_complete_sentences": 213,
        "dossiers": 18,
        "all_sample_source_paragraphs_checked": len(checked_source_paragraphs),
        "n12_omitted_excerpt_segments_not_counted": len(n12_excerpts),
        "sample_registry": set_results,
        "all_sentence_hashes": all_results,
        "main_graph": {"nodes": 55, "edges": 102, "json_canvas_endpoint_multiplicity_parity": True},
        "module_graph": {"nodes": 10, "edges": 11, "json_canvas_dot_svg_id_endpoint_node_label_parity": True, "canvas_relation_labels_match_json": True, "dot_svg_edge_labels_are_ids_with_relations_in_json_canvas": True},
        "pdf": {"pages": 13, "sha256": sha(pdf.read_bytes()), "all_eleven_units_and_seven_dimensions_present": True},
        "baseline": {"files": 332, "historical_frozen_files": len(historical), "author_guard_files": declared_guard["checked"], "all_historical_unchanged": True, "historical_checks": [{"path": x["path"], "git_blob_sha1": x["sha"], "unchanged": True} for x in historical], "baseline_changed_paths": changed, "entire_book_tree_unchanged_by_validator_runs": True},
        "validators_read_only_stdout": validators,
        "nineteen_audited_artifact_hashes_match": artifact_results,
        "limits": ["Not a scan collation of the 1895 edition", "No independent historical revolution or cross-civilization verification; no invented quantitative death threshold", "Canvas structural interoperability only; no third-party app import test", "No publication, merge, GitHub CI or main-tree acceptance claimed"]
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
