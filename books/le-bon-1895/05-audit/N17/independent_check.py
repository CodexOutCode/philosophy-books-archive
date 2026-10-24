"""N17 independent read-only checks. No repository file is modified.

Run with --book-root, --source-html, --paragraphs and --baseline.
The JSON report is written to stdout, never to an earlier audit report.
PDF/SVG visual judgments are recorded in AUDIT.md, not inferred by this script.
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
    """Extract paragraph text independently; keep visible page-number spans."""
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
    args = ap.parse_args()
    B = args.book_root.resolve()
    repo = B.parents[1]
    read = lambda rel: json.loads((B / rel).read_text())
    D = read("02-annotations/sentence-samples/N17-theatre-recognition-units.json")
    units = D["dossiers"][0]["sentences"]
    context = {p["id"]: p for p in D["complete_context_paragraphs"]}
    index = {p["id"]: p for p in read("01-sources/paragraph-index.json")}
    source_paras = {p["id"]: p["text"] for p in json.loads(args.paragraphs.read_text())}
    html_bytes = args.source_html.read_bytes()
    charset = re.search(br"charset\s*=\s*([A-Za-z0-9_-]+)", html_bytes).group(1).decode()
    hp = ParagraphParser()
    hp.feed(html_bytes.decode(charset))
    expected_context = [f"B1C3-P{i:03}" for i in range(20, 25)]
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
        context_results.append({"anchor": a, "sha256": p["sha256"], "html_p_index_zero_based": hits[0], "exact_match": True})
    assert positions == list(range(positions[0], positions[0] + 5)), "Context not contiguous in HTML"
    expected_dimensions = {"translation_zh", "referents_zh", "quantifiers_connectives_zh", "inference_and_hidden_bridge_zh", "descriptive_to_normative_zh", "context_and_counterevidence_zh", "modern_testability_zh"}
    sentence_results = []
    assert len(units) == 12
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
    for a, count in [("B1C3-P022", 2), ("B1C3-P023", 10)]:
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
    md = (B / "02-annotations/sentence-samples/N17-theatre-recognition-reading.md").read_text()
    for u in units:
        assert md.count("## " + u["sentence_id"]) == 1
        for key in expected_dimensions:
            assert u[key] in md
        assert "原句：" + u["exact_text_fr"] in md
    for a, p in context.items():
        assert f'### {a}\n{p["text"]}' in md

    registry = read("02-annotations/sentence-samples/ALL-SAMPLES.json")
    actual_units = []
    old_hashes = []
    n12_excerpts = []
    set_results = []
    total_dossiers = 0
    for entry in registry["sets"]:
        f = B / "02-annotations/sentence-samples" / entry["path"]
        assert sha(f.read_bytes()) == entry["sha256"]
        ds = json.loads(f.read_text())["dossiers"]
        ss = [u for d in ds for u in d["sentences"]]
        assert len(ds) == entry["dossiers"]
        assert len(ss) == entry["complete_sentences"]
        total_dossiers += len(ds)
        for u in ss:
            assert sha(u["exact_text_fr"].encode()) == u["sha256"]
            actual_units.append(u)
        if entry["stage"] != "N17":
            old_hashes.extend(u["sha256"] for u in ss)
        if entry["stage"] == "N12":
            n12_excerpts = [u for d in ds for u in d["quoted_excerpt_units"]]
            assert len(n12_excerpts) == entry["quoted_excerpt_segments_not_counted"] == 3
        set_results.append({"stage": entry["stage"], "sentences": len(ss), "dossiers": len(ds), "file_sha256_matches": True})
    all_hashes = [u["sha256"] for u in actual_units]
    assert len(old_hashes) == len(set(old_hashes)) == 190
    assert not set(old_hashes).intersection(u["sha256"] for u in units)
    assert len(all_hashes) == len(set(all_hashes)) == registry["complete_sentence_count"] == 202
    assert total_dossiers == registry["dossier_count"] == 17
    assert not registry["full_book_sentence_coverage"]

    G = read("04-visuals/N17-argument-controls.json")
    C = read("04-visuals/N17-argument-controls.canvas")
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
    dot = (B / "04-visuals/N17-argument-controls.dot").read_text()
    dot_nodes = {a: json.loads('"' + label + '"') for a, label in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$', dot, re.M)}
    dot_edges = {eid: (s, t) for s, t, eid in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$', dot, re.M)}
    assert set(dot_nodes) == set(nodes) and dot_edges == edges
    for nid, label in dot_nodes.items():
        assert nodes[nid]["label"] in label
        assert all(a in label for a in nodes[nid]["anchors"])
    svg = ET.parse(B / "04-visuals/N17-argument-controls.svg")
    ns = {"s": "http://www.w3.org/2000/svg"}
    svg_nodes = {}
    svg_edges = {}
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
    assert len(main_graph["nodes"]) == len(main_canvas["nodes"]) == 54
    assert len(main_graph["edges"]) == len(main_canvas["edges"]) == 101
    assert len({n["id"] for n in main_graph["nodes"]}) == 54
    assert {n["id"] for n in main_graph["nodes"]} == {n["id"] for n in main_canvas["nodes"]}
    assert Counter((e["source"], e["target"]) for e in main_graph["edges"]) == Counter((e["fromNode"], e["toNode"]) for e in main_canvas["edges"])
    # Earlier main-network edges did not carry IDs; retain endpoint multiplicity.
    for e in main_graph["edges"]:
        if "id" in e:
            matches = [c for c in main_canvas["edges"] if c["id"] == e["id"]]
            assert len(matches) == 1
            assert (matches[0]["fromNode"], matches[0]["toNode"]) == (e["source"], e["target"])

    baseline = json.loads(args.baseline.read_text())
    assert len(baseline) == 314
    historical = [x for x in baseline if "/05-audit/" in x["path"] or x["path"].endswith(".pdf") or ("/sentence-samples/" in x["path"] and Path(x["path"]).name not in {"ALL-SAMPLES.json", "ALL-SAMPLES.md"})]
    changed = []
    for x in baseline:
        p = repo / x["path"]
        assert p.is_file(), x["path"]
        if gitblob(p.read_bytes()) != x["sha"]:
            changed.append(x["path"])
    assert len(historical) == 145
    assert not set(changed).intersection(x["path"] for x in historical)
    declared_guard = read("05-audit/N17/HISTORICAL-GUARD.json")
    assert declared_guard["checked"] == len(declared_guard["files"]) and declared_guard["all_unchanged"]
    historical_map = {x["path"]: x["sha"] for x in historical}
    assert all(historical_map[x["path"]] == x["sha"] for x in declared_guard["files"])

    pdf = B / "04-visuals/N17-theatre-recognition-reading.pdf"
    P = PdfReader(pdf)
    assert len(P.pages) == 14
    for page, u in zip(P.pages[1:13], units):
        text = page.extract_text()
        assert u["sentence_id"] in text
        squash = lambda v: re.sub(r"\s+", "", v)
        assert squash(u["exact_text_fr"]) in squash(text)
        for dim in expected_dimensions:
            assert squash(u[dim]) in squash(text), (u["sentence_id"], dim)
    validators = {}
    before = {x["path"]: gitblob((repo / x["path"]).read_bytes()) for x in historical}
    for name in ["validate.py", "validate_n17.py"]:
        result = subprocess.run([sys.executable, str(B / "tools" / name)], capture_output=True, text=True, check=True)
        validators[name] = json.loads(result.stdout)
    after = {x["path"]: gitblob((repo / x["path"]).read_bytes()) for x in historical}
    assert before == after
    print(json.dumps({
        "status": "pass",
        "scope": "N17 source, sentence, registry, four-format graph, PDF text and historical immutability checks; semantic and rendered visual review separately recorded in AUDIT.md",
        "source_html": {"sha256": sha(html_bytes), "encoding_from_meta": charset, "normalization": "HTML entities decoded; paragraph text content retained including page spans; whitespace runs collapsed", "five_consecutive_paragraphs_match": True},
        "contexts": context_results,
        "sentences": sentence_results,
        "new_complete_sentences": 12,
        "old_complete_sentences": 190,
        "total_unique_complete_sentences": 202,
        "dossiers": 17,
        "n12_omitted_excerpt_segments_not_counted": len(n12_excerpts),
        "sample_registry": set_results,
        "main_graph": {"nodes": 54, "edges": 101, "json_canvas_endpoint_parity": True},
        "module_graph": {"nodes": 10, "edges": 11, "json_canvas_dot_svg_id_endpoint_label_parity": True},
        "pdf": {"pages": 14, "sha256": sha(pdf.read_bytes()), "all_twelve_units_and_seven_dimensions_present": True},
        "baseline": {"files": 314, "historical_frozen_files": len(historical), "author_guard_files": declared_guard["checked"], "all_historical_unchanged": True, "baseline_changed_paths": changed, "no_historical_mutation_from_validator_runs": True},
        "validators_read_only_stdout": validators,
        "limits": ["Not a scan collation of the 1895 edition", "No new empirical experiment or independent historical theatre verification", "Canvas structural interoperability only; no third-party app import test", "No publication, merge, GitHub CI or main-tree acceptance claimed"]
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
