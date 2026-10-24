"""N26 independent, read-only verification of the final local deliverables.

Every input location is explicit. This script prints JSON to stdout and never
writes the project. Semantic judgments and pixel inspection are separate from
mechanical checks. Run from any working directory with the required arguments.
"""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit
from pypdf import PdfReader

DIMS = {
    'translation_zh', 'referents_zh', 'quantifiers_connectives_zh',
    'inference_and_hidden_bridge_zh', 'descriptive_to_normative_zh',
    'context_and_counterevidence_zh', 'modern_testability_zh',
}
MUTABLE = {'README.md'} | {'books/le-bon-1895/' + p for p in (
    'READING-ROUTE.md', '00-control/ACCEPTANCE-LOG.md', '00-control/HANDOFF.md',
    '00-control/TODO.md', 'tools/validate.py', '04-visuals/claim-workbench.canvas',
    '04-visuals/argument-network-complete.json', '04-visuals/README.md',
    '02-annotations/sentence-samples/ALL-SAMPLES.json',
    '02-annotations/sentence-samples/ALL-SAMPLES.md',
)}

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()

def norm(text):
    return ' '.join(text.split())

def squash(text):
    return ''.join(text.split())

class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.buffer = None
        self.values = []

    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            assert self.buffer is None
            self.buffer = []

    def handle_endtag(self, tag):
        if tag == 'p' and self.buffer is not None:
            self.values.append(norm(''.join(self.buffer)))
            self.buffer = None

    def handle_data(self, text):
        if self.buffer is not None:
            self.buffer.append(text)

def tree_sha(entries):
    root = {}
    for entry in entries:
        branch = root
        parts = entry['path'].split('/')
        for part in parts[:-1]:
            branch = branch.setdefault(part, {})
        branch[parts[-1]] = (entry['mode'], entry['sha'])
    def recurse(branch):
        payload = b''
        for name, value in sorted(branch.items(), key=lambda p: (p[0] + ('/' if isinstance(p[1], dict) else '')).encode()):
            mode, digest = ('40000', recurse(value)) if isinstance(value, dict) else value
            payload += mode.encode() + b' ' + name.encode() + b'\0' + bytes.fromhex(digest)
        return hashlib.sha1(b'tree ' + str(len(payload)).encode() + b'\0' + payload).hexdigest()
    return recurse(root)

def sentence_spans(paragraph):
    # Preserve codepoint offsets, excluding page markers from sentence stops.
    # The three N26 selected paragraphs have etc., not a sentence-ending abbreviation.
    # Closing quotation marks belong to the complete sentence.
    masked = re.sub(r'\[p\.\s*\d+\]', lambda m: ' ' * len(m.group()), paragraph)
    stops = list(re.finditer(r'[.!?][»”\"]?(?=\s|$)', masked))
    spans = []
    start = 0
    for stop in stops:
        end = stop.end()
        spans.append((start, end))
        start = end
        while start < len(paragraph) and paragraph[start].isspace():
            start += 1
    assert start == len(paragraph), 'Uncovered paragraph tail'
    return spans

def github_heading_id(text):
    return re.sub(r'[^\w\- ]', '', text.strip().lower()).replace(' ', '-')

def local_links(path):
    text = path.read_text(encoding='utf-8')
    links = []
    for label, href in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', text):
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc:
            continue
        target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
        assert target.exists(), (str(path), href, 'Missing local link target')
        if parsed.fragment and target.suffix.lower() == '.md':
            headings = re.findall(r'^#+\s+(.+)$', target.read_text(encoding='utf-8'), re.M)
            ids = {github_heading_id(h) for h in headings}
            assert unquote(parsed.fragment) in ids, (str(path), href, 'Missing heading target')
        links.append({'label': label, 'href': href})
    return links

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book-root', type=Path, required=True)
    parser.add_argument('--source-root', type=Path, required=True)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--baseline-main', required=True)
    parser.add_argument('--baseline-tree', required=True)
    parser.add_argument('--render-audit', type=Path)
    parser.add_argument('--artifacts', type=Path)
    args = parser.parse_args()
    B, S = args.book_root.resolve(), args.source_root.resolve()
    R = B.parents[1]
    raw = (S / 'primary-fr.html').read_bytes()
    encoding = re.search(br'charset\s*=\s*([A-Za-z0-9_-]+)', raw).group(1).decode().lower()
    assert encoding == 'iso-8859-1'
    html = Paragraphs()
    html.feed(raw.decode(encoding))
    source = {p['id']: p['text'] for p in read(S / 'paragraphs.json')}
    index = {p['id']: p for p in read(B / '01-sources/paragraph-index.json')}
    data = read(B / '02-annotations/sentence-samples/N26-unconscious-heredity-units.json')
    contexts = {p['id']: p for p in data['complete_context_paragraphs']}
    assert list(contexts) == ['B1C1-P015', 'B1C1-P016', 'B1C1-P017', 'B1C1-P018', 'B1C1-P019', 'B1C1-P020']
    context_checks = []
    for anchor, p in contexts.items():
        assert p['text'] == source[anchor]
        assert sha(p['text'].encode()) == p['sha256'] == index[anchor]['sha256']
        assert html.values.count(p['text']) == 1
        context_checks.append({'anchor': anchor, 'sha256': p['sha256'], 'html_paragraph_index': html.values.index(p['text'])})
    positions = [p['html_paragraph_index'] for p in context_checks]
    assert positions == list(range(positions[0], positions[0] + 6))
    assert len(data['dossiers']) == 1
    dossier = data['dossiers'][0]
    assert dossier['id'] == 'N26-UNCONSCIOUS-HEREDITY'
    assert dossier['parent_annotation_id'] == 'LB-08'
    assert set(dossier['related_annotation_ids']) == {'LB-06', 'LB-07', 'LB-11', 'LB-13'}
    anchors = ['B1C1-P016', 'B1C1-P017', 'B1C1-P018']
    assert dossier['paragraph_anchors'] == anchors
    assert dossier['paragraph_sha256_by_anchor'] == {a: contexts[a]['sha256'] for a in anchors}
    units = dossier['sentences']
    assert len(units) == dossier['sentence_count'] == 14
    boundary_checks = []
    for anchor, count in zip(anchors, (7, 4, 3)):
        group = [u for u in units if u['paragraph_anchor'] == anchor]
        assert len(group) == count
        assert [u['ordinal_in_paragraph'] for u in group] == list(range(1, count + 1))
        assert ' '.join(u['exact_text_fr'] for u in group) == source[anchor]
        independently_split = sentence_spans(source[anchor])
        actual = [(u['span_codepoints']['start_inclusive'], u['span_codepoints']['end_exclusive']) for u in group]
        assert actual == independently_split
        boundary_checks.append({'anchor': anchor, 'complete_sentences': count, 'independent_spans': independently_split})
    for u in units:
        span = u['span_codepoints']
        assert source[u['paragraph_anchor']][span['start_inclusive']:span['end_exclusive']] == u['exact_text_fr']
        assert sha(u['exact_text_fr'].encode()) == u['sha256']
        assert u['sentence_id'] == f'{u["paragraph_anchor"]}-S{u["ordinal_in_paragraph"]:02d}-{u["sha256"][:12]}'
        assert u['source_id'] == 'S01'
        assert {k for k in u if k.endswith('_zh')} == DIMS
        assert all(isinstance(u[k], str) and u[k].strip() for k in DIMS)
    assert data['coverage'] == {'new_complete_sentences': 14, 'previous_complete_sentences': 287, 'total_selected_complete_sentences': 301, 'full_book_coverage': False}
    markdown = (B / '02-annotations/sentence-samples/N26-unconscious-heredity-reading.md').read_text()
    for u in units:
        assert markdown.count('## ' + u['sentence_id']) == 1
        assert '原句：' + u['exact_text_fr'] in markdown
        for key in DIMS:
            assert u[key] in markdown
    for p in contexts.values():
        assert f'### {p["id"]}\n{p["text"]}' in markdown

    registry = read(B / '02-annotations/sentence-samples/ALL-SAMPLES.json')
    all_units, old_units, all_contexts, set_checks = [], [], set(), []
    dossiers = 0
    excerpts = 0
    for entry in registry['sets']:
        path = B / '02-annotations/sentence-samples' / entry['path']
        assert sha(path.read_bytes()) == entry['sha256']
        sample = read(path)
        ss = [u for ds in sample['dossiers'] for u in ds['sentences']]
        assert len(ss) == entry['complete_sentences'] and len(sample['dossiers']) == entry['dossiers']
        dossiers += len(sample['dossiers'])
        all_units.extend(ss)
        if entry['stage'] != 'N26':
            old_units.extend(ss)
        for u in ss:
            a, sp = u['paragraph_anchor'], u['span_codepoints']
            assert source[a][sp['start_inclusive']:sp['end_exclusive']] == u['exact_text_fr']
            assert sha(u['exact_text_fr'].encode()) == u['sha256']
            assert sha(source[a].encode()) == index[a]['sha256']
            assert source[a] in html.values
            all_contexts.add(a)
        if entry['stage'] == 'N12':
            qs = [q for ds in sample['dossiers'] for q in ds['quoted_excerpt_units']]
            excerpts = len(qs)
            assert excerpts == entry['quoted_excerpt_segments_not_counted'] == 3
            assert not {q['sentence_id'] for q in qs} & {u['sentence_id'] for u in ss}
            for q in qs:
                a, sp = q['paragraph_anchor'], q['span_codepoints']
                assert source[a][sp['start_inclusive']:sp['end_exclusive']] == q['exact_text_fr']
                assert sha(q['exact_text_fr'].encode()) == q['sha256']
                assert source[a] in html.values
        set_checks.append({'stage': entry['stage'], 'sentences': len(ss), 'dossiers': len(sample['dossiers']), 'sha256': sha(path.read_bytes())})
    assert len(old_units) == len({u['sha256'] for u in old_units}) == 287
    assert not {u['sha256'] for u in units} & {u['sha256'] for u in old_units}
    assert len(all_units) == len({u['sentence_id'] for u in all_units}) == len({u['sha256'] for u in all_units}) == registry['complete_sentence_count'] == 301
    assert dossiers == registry['dossier_count'] == 27
    assert len(registry['sets']) == 23 and not registry['full_book_sentence_coverage']

    graph = read(B / '04-visuals/N26-argument-controls.json')
    canvas = read(B / '04-visuals/N26-argument-controls.canvas')
    nodes = {n['id']: n for n in graph['nodes']}
    edges = {e['id']: (e['source'], e['target']) for e in graph['edges']}
    assert len(nodes) == len(graph['nodes']) == len(canvas['nodes']) == 10
    assert len(edges) == len(graph['edges']) == len(canvas['edges']) == 11
    assert set(nodes) == {n['id'] for n in canvas['nodes']}
    assert edges == {e['id']: (e['fromNode'], e['toNode']) for e in canvas['edges']}
    assert all(s in nodes and t in nodes for s, t in edges.values())
    for n in canvas['nodes']:
        assert nodes[n['id']]['label'] in n['text']
        assert all(a in n['text'] for a in nodes[n['id']]['anchors'])
        assert n['type'] == 'text' and n['height'] > 0 and n['width'] > 0
    relations = {e['id']: e['relation'] for e in graph['edges']}
    assert all(relations[e['id']] in e['label'] for e in canvas['edges'])
    for item in graph['nodes'] + graph['edges']:
        assert item['anchors'] and set(item['anchors']) <= set(contexts)
        assert item['source_id'] == 'S01' and item['revision_trigger']
    assert graph['not_causal_estimates']
    assert nodes['N26-LIMIT']['label'] == '无意识主导不等有意识活动全无'
    assert 'B1C1-P020' in next(e for e in graph['edges'] if e['id'] == 'N26-E11')['anchors']
    assert all(n['revision_trigger'] != '保主要/多数/近似/罕见限定，不将缺桥冒称现代经验反证' for n in graph['nodes'])
    assert all(e['revision_trigger'] != '可撤销编辑关系，不是新因果实证' for e in graph['edges'])
    dot = (B / '04-visuals/N26-argument-controls.dot').read_text()
    dn = {i: json.loads('"' + label + '"') for i, label in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$', dot, re.M)}
    de = {i: (s, t) for s, t, i in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$', dot, re.M)}
    assert set(dn) == set(nodes) and de == edges
    for ident, label in dn.items():
        assert nodes[ident]['label'] in label and all(a in label for a in nodes[ident]['anchors'])
    svg = ET.parse(B / '04-visuals/N26-argument-controls.svg')
    ns = {'s': 'http://www.w3.org/2000/svg'}
    sn, se = {}, {}
    for group in svg.findall('.//s:g', ns):
        kind = group.attrib.get('class')
        if kind not in {'node', 'edge'}:
            continue
        title = group.find('s:title', ns).text
        labels = [t.text for t in group.findall('s:text', ns)]
        if kind == 'node':
            sn[title] = labels
        else:
            assert len(labels) == 1
            se[labels[0]] = tuple(title.split('->'))
    assert set(sn) == set(nodes) and se == edges
    for ident, labels in sn.items():
        assert nodes[ident]['label'] in labels and all(a in labels for a in nodes[ident]['anchors'])

    mg = read(B / '04-visuals/argument-network-complete.json')
    mc = read(B / '04-visuals/claim-workbench.canvas')
    assert len(mg['nodes']) == len(mc['nodes']) == len({n['id'] for n in mg['nodes']}) == len({n['id'] for n in mc['nodes']})
    assert {n['id'] for n in mg['nodes']} == {n['id'] for n in mc['nodes']}
    assert len(mg['nodes']) == 63 and len(mg['edges']) == len(mc['edges']) == 110
    new_nodes = [n for n in mg['nodes'] if n['id'].startswith('D-N26-')]
    assert len(new_nodes) == 1 and new_nodes[0]['id'] == 'D-N26-UNCONSCIOUS'
    assert new_nodes[0]['anchors'] == anchors and new_nodes[0]['kind'] == 'sentence_dossier'
    new_edges = [e for e in mg['edges'] if 'N26' in e.get('id', '')]
    assert len(new_edges) == 1 and new_edges[0]['id'] == 'E-N26-LB08' and new_edges[0]['source'] == 'D-N26-UNCONSCIOUS' and new_edges[0]['target'] == 'LB-08'
    assert Counter((e['source'], e['target']) for e in mg['edges']) == Counter((e['fromNode'], e['toNode']) for e in mc['edges'])
    assert (B / '04-visuals' / new_nodes[0]['path']).resolve().is_file()
    annotations = {a['id']: a for a in read(B / '02-annotations/annotations.json')}
    main_body = '\n'.join((B / ('02-annotations/' + f)).read_text() for f in ('01-foundations.md', '02-beliefs-and-institutions.md'))
    assert set(annotations) == {f'LB-{i:02d}' for i in range(1, 31)}
    gn = {n['id']: n for n in mg['nodes'] if n['kind'] == 'annotation'}
    cn = {n['id']: n for n in mc['nodes'] if n['id'].startswith('LB-')}
    assert set(gn) == set(cn) == set(annotations)
    for ident, a in annotations.items():
        assert a['title'] in main_body
        for key in ('critical_annotation', 'conditions_and_alternative', 'verdict', 'revision_trigger'):
            assert a[key] in main_body, (ident, key, 'Main prose out of sync')
        assert gn[ident]['label'] == a['title'] and gn[ident]['anchors'] == a['anchors'] and gn[ident]['verdict'] == a['verdict']
        assert a['title'] in cn[ident]['text'] and a['verdict'] in cn[ident]['text']
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}', cn[ident]['text']) == a['anchors']
        for p in a['primary_context']:
            assert p['text'] == source[p['id']]
            assert sha(p['text'].encode()) == p['sha256'] == index[p['id']]['sha256']
            assert p['text'] in html.values

    pdf = B / '04-visuals/N26-unconscious-heredity-reading.pdf'
    pages = PdfReader(pdf).pages
    assert len(pages) == 16
    for page, u in zip(pages[1:15], units):
        text = page.extract_text()
        assert u['sentence_id'] in text and squash(u['exact_text_fr']) in squash(text)
        for key in DIMS:
            assert squash(u[key]) in squash(text), (u['sentence_id'], key)
    assert '301' in pages[0].extract_text() and '27组' in pages[0].extract_text()
    render, svg_render = None, None
    if args.render_audit:
        render = read(args.render_audit / 'RENDER-MANIFEST.json')
        assert render['pdf_sha256'] == sha(pdf.read_bytes()) and render['rendered_pages'] == 16
        assert len(render['page_image_sha256']) == 16 and render['all_pages_visually_inspected']
        for name, digest in render['page_image_sha256'].items():
            assert sha((args.render_audit / name).read_bytes()) == digest
        svg_render = read(args.render_audit / 'SVG-RENDER.json')
        assert svg_render['svg_sha256'] == sha((B / '04-visuals/N26-argument-controls.svg').read_bytes())
        assert svg_render['png_sha256'] == sha((args.render_audit / 'N26-argument-controls.png').read_bytes())
        assert svg_render['visually_inspected']

    baseline = read(args.baseline)
    base_map = {x['path']: x['sha'] for x in baseline}
    assert len(base_map) == len(baseline) == 479
    assert tree_sha(baseline) == args.baseline_tree
    retained_graph_checks = {}
    for filename, graph_data in (('argument-network-complete.json', mg), ('claim-workbench.canvas', mc)):
        retained = dict(graph_data)
        retained['nodes'] = [n for n in graph_data['nodes'] if not n['id'].startswith('D-N26-')]
        retained['edges'] = [e for e in graph_data['edges'] if 'N26' not in e.get('id', '')]
        baseline_path = 'books/le-bon-1895/04-visuals/' + filename
        restored_blob = blob(json.dumps(retained, ensure_ascii=False, indent=2).encode())
        assert restored_blob == base_map[baseline_path]
        retained_graph_checks[filename] = {'retained_nodes': len(retained['nodes']), 'retained_edges': len(retained['edges']), 'restored_baseline_git_blob': restored_blob}
    retained_registry = dict(registry)
    retained_registry['dossier_count'] = 26
    retained_registry['complete_sentence_count'] = 287
    retained_registry['sets'] = [entry for entry in registry['sets'] if entry['stage'] != 'N26']
    registry_baseline_blob = blob(json.dumps(retained_registry, ensure_ascii=False, indent=2).encode())
    assert registry_baseline_blob == base_map['books/le-bon-1895/02-annotations/sentence-samples/ALL-SAMPLES.json']
    checks, changed = [], []
    for entry in baseline:
        p = R / entry['path']
        assert p.is_file(), entry['path']
        actual = blob(p.read_bytes())
        unchanged = actual == entry['sha']
        if not unchanged:
            changed.append(entry['path'])
        if entry['path'] not in MUTABLE:
            assert unchanged, ('Unexpected historical mutation', entry['path'])
        checks.append({'path': entry['path'], 'expected_git_blob': entry['sha'], 'actual_git_blob': actual, 'unchanged': unchanged, 'frozen': entry['path'] not in MUTABLE})
    assert set(changed) == MUTABLE
    historical = [c for c in checks if '/05-audit/' in c['path'] or c['path'].endswith('.pdf') or ('/sentence-samples/' in c['path'] and Path(c['path']).name not in {'ALL-SAMPLES.json', 'ALL-SAMPLES.md'})]
    assert all(c['unchanged'] for c in historical)
    guard = read(B / '05-audit/N26/HISTORICAL-GUARD.json')
    assert guard['baseline_main'] == args.baseline_main
    assert guard['checked'] == len(guard['files']) and guard['all_equal']
    for path, v in guard['files'].items():
        assert base_map[path] == v['expected_git_blob'] == v['actual_git_blob'] == blob((R / path).read_bytes())
    before = {str(p.relative_to(B)): sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    validators = {}
    for filename in ('validate.py', 'validate_n24.py', 'validate_n25.py', 'validate_n26.py'):
        result = subprocess.run([sys.executable, str(B / 'tools' / filename)], capture_output=True, text=True, check=True)
        validators[filename] = json.loads(result.stdout)
    after = {str(p.relative_to(B)): sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    assert before == after, 'A validator changed the book tree'
    assert validators['validate.py'] == read(B / '05-audit/N26/INTEGRITY.json')
    assert validators['validate_n26.py'] == read(B / '05-audit/N26/SENTENCE-INTEGRITY.json')
    script_check = {}
    for name in ('render_unconscious_heredity_reader.py', 'validate_n26.py'):
        script = (B / 'tools' / name).read_text()
        assert '/workspace/' not in script and '/home/agent/' not in script
        script_check[name] = 'Uses project-relative locations, not an absolute workspace'
    visual_intro = (B / '04-visuals/README.md').read_text().split('## 首批可视化')[0]
    assert '当前入口（N26）' in visual_intro
    assert 'N26-argument-controls.svg' in visual_intro and 'N26-unconscious-heredity-reading.pdf' in visual_intro
    todo = (B / '00-control/TODO.md').read_text()
    row = next(line for line in todo.splitlines() if line.startswith('|N26 '))
    assert ('待验证' in row or ('90' in row and '待合并' in row)) and '100' not in row
    local_stage_state = 'awaiting_final_review' if '待验证' in row else 'locally_accepted_90_awaiting_merge'
    if local_stage_state == 'locally_accepted_90_awaiting_merge':
        assert '90' in (B / '00-control/HANDOFF.md').read_text()
        assert '本地90' in (B / '00-control/ACCEPTANCE-LOG.md').read_text()
    assert 'N32' in todo and '不默认N34' in todo
    assert all(f'|N{i} P1|' in todo for i in range(27,33))
    assert 'N03' in todo and 'N05' in todo and 'T02' in todo
    navigation = {}
    for path in (R / 'README.md', B / 'READING-ROUTE.md', B / '04-visuals/README.md'):
        navigation[str(path.relative_to(R))] = local_links(path)
    route = (B / 'READING-ROUTE.md').read_text()
    assert 'N26-unconscious-heredity-reading.md' in route
    assert all(x in route for x in ('序言', '第一卷', '第二卷', '第三卷', 'LB02', 'LB13', 'LB17'))
    assert '02-annotations/01-foundations.md' in route and '02-annotations/02-beliefs-and-institutions.md' in route
    assert 'READING-ROUTE.md' in (R / 'README.md').read_text()
    assert 'N26-unconscious-heredity-reading.pdf' in (R / 'README.md').read_text()
    assert '领袖反馈可跨读第三卷第五章的第十七问' in route
    assert '二十二问' in next(line for line in route.splitlines() if line.startswith('- 第一卷：'))
    assert '## 二十二、无意识重要，是否已解释群体为什么改变？' in route
    first_volume_route = next(line for line in route.splitlines() if line.startswith('- 第一卷：'))
    assert '二十二问' in first_volume_route.split('第二章')[0]
    assert '反映当前修订，前后记录见第十五问' in route
    stage_chapters = {}
    for entry in registry['sets']:
        sample = read(B / '02-annotations/sentence-samples' / entry['path'])
        stage_chapters[entry['stage']] = sorted({u['paragraph_anchor'].split('-')[0] for d in sample['dossiers'] for u in d['sentences']})
    assert stage_chapters['R03'] == ['B1C1', 'PREF']
    assert stage_chapters['N21'] == ['B3C5'] and stage_chapters['N23'] == ['B2C1'] and stage_chapters['N24'] == ['B1C2'] and stage_chapters['N25'] == ['B1C1'] and stage_chapters['N26'] == ['B1C1']

    # Independently reconstruct the immutable N25 closure-planning snapshot.
    coverage = read(B / '03-comparisons/ENHANCEMENT-COVERAGE.json')
    assert coverage['main'] == args.baseline_main
    assert coverage['selected_sentences'] == 287 and coverage['dossiers'] == 26
    assert coverage['not_full_book_sentence_coverage'] and coverage['not_all_claims_modern_empirical_review']
    assert 'N25' in coverage['snapshot'] and 'not N26' in coverage['snapshot']
    assert len(coverage['rows']) == 30
    old_main_dossiers, old_paragraphs = {}, set()
    for entry in registry['sets']:
        if entry['stage'] == 'N26':
            continue
        sample = read(B / '02-annotations/sentence-samples' / entry['path'])
        for ds in sample['dossiers']:
            old_main_dossiers.setdefault(ds['parent_annotation_id'], []).append(entry['stage'])
            old_paragraphs.update(u['paragraph_anchor'] for u in ds['sentences'])
    plan_map = {'LB-01':'N32', 'LB-03':'N32', 'LB-04':'N31/N32', 'LB-05':'N32', 'LB-08':'N26',
                'LB-16':'N27', 'LB-21':'N28', 'LB-28':'N29', 'LB-30':'N30/N31'}
    coverage_md = (B / '03-comparisons/ENHANCEMENT-COVERAGE.md').read_text()
    coverage_svg = ET.parse(B / '04-visuals/enhancement-coverage.svg')
    coverage_texts = coverage_svg.findall('.//s:text', ns)
    for number, row in enumerate(coverage['rows']):
        ann = annotations[row['id']]
        assert row['id'] == f'LB-{number+1:02d}' and row['title'] == ann['title']
        assert row['primary_annotation_present'] == bool(ann['primary_context'])
        assert row['conditions_present'] == bool(ann['conditions_and_alternative'])
        assert row['direct_sentence_dossiers'] == list(dict.fromkeys(old_main_dossiers.get(row['id'], [])))
        assert row['anchor_overlap_with_selected_paragraphs'] == [a for a in ann['anchors'] if a in old_paragraphs]
        assert row['modern_source_ids'] == ann.get('modern_sources', [])
        assert row['remaining_core_batch'] == plan_map.get(row['id'])
        direct = ','.join(row['direct_sentence_dossiers']) or '无主句册'
        overlap = ','.join(row['anchor_overlap_with_selected_paragraphs']) or '无'
        modern = ','.join(row['modern_source_ids']) or '未配置'
        plan = row['remaining_core_batch'] or '整合复核'
        expected_row = '|' + row['id'] + ' ' + row['title'] + '|' + direct + '|' + overlap + '|' + modern + '|' + (row['remaining_core_batch'] or '已有范围进入整合复核') + '|'
        assert expected_row in coverage_md
        y = str(192 + number*45)
        row_texts = [t.text for t in coverage_texts if t.attrib.get('y') == y]
        assert row_texts == [row['id'] + ' ' + row['title'], direct, modern, plan]
    direct_claims = sum(bool(r['direct_sentence_dossiers']) for r in coverage['rows'])
    modern_claims = sum(bool(r['modern_source_ids']) for r in coverage['rows'])
    assert direct_claims == 22 and modern_claims == 9
    assert [x['id'] for x in coverage['remaining_batches']] == [f'N{i}' for i in range(26,33)]
    assert coverage['remaining_batches'][0]['state'] == 'draft_not_yet_accepted'
    assert all(x['state'] == 'not_started' for x in coverage['remaining_batches'][1:])
    assert len(coverage['completion_gate']) == 5 and len(coverage['exclusions']) == 7
    coverage_render = None
    if args.render_audit:
        coverage_render = read(args.render_audit / 'COVERAGE-RENDER.json')
        assert coverage_render['svg_sha256'] == sha((B / '04-visuals/enhancement-coverage.svg').read_bytes())
        assert coverage_render['png_sha256'] == sha((args.render_audit / 'enhancement-coverage.png').read_bytes())
        assert coverage_render['visually_inspected']

    results = {
        'status': 'pass',
        'local_stage_state': local_stage_state,
        'source_html': {'sha256': sha(raw), 'encoding': encoding, 'direct_visible_paragraph_parser': True},
        'contexts': context_checks,
        'complete_sentence_boundaries': boundary_checks,
        'new_sentence_checks': [{'id': u['sentence_id'], 'sha256': u['sha256'], 'span': u['span_codepoints']} for u in units],
        'single_contiguous_three_paragraph_dossier': True,
        'registry': {'old_unique_sentences': 287, 'new_unique_sentences': 14, 'total_unique_sentences': 301, 'dossiers': 27, 'sets': set_checks, 'source_paragraphs_directly_checked': len(all_contexts), 'n12_unfinished_excerpts_excluded': excerpts, 'retained_registry_restores_baseline_blob': registry_baseline_blob},
        'module_graph': {'nodes': len(nodes), 'edges': len(edges), 'json_canvas_dot_svg_nodes_edges_labels_anchors_match': True, 'dot_svg_show_edge_ids_not_full_relation_text': True},
        'main_graph': {'nodes': len(mg['nodes']), 'edges': len(mg['edges']), 'canvas_multisets_match': True, 'all_thirty_claims_match_current_annotations': True, 'all_primary_contexts_match_html': True, 'all_thirty_claims_match_main_prose': True, 'retained_graphs_restore_baseline_blobs': retained_graph_checks},
        'pdf': {'pages': len(pages), 'sha256': sha(pdf.read_bytes()), 'all_fourteen_original_sentences_and_seven_dimensions_present': True, 'supplied_render_evidence_matches': bool(args.render_audit), 'visual_review_repeated_by_this_script': False},
        'baseline': {'main': args.baseline_main, 'tree_reconstructed': tree_sha(baseline), 'file_count': len(baseline), 'intentionally_changed_paths': sorted(changed), 'frozen_files': len(baseline) - len(MUTABLE), 'historical_audits_pdf_sentence_files': len(historical), 'all_frozen_files_unchanged': True, 'annotations_blob_unchanged': blob((B / '02-annotations/annotations.json').read_bytes()), 'author_guard_verified_files': len(guard['files']), 'validators_did_not_modify_book_tree': True, 'files': checks},
        'validators_read_only_stdout': validators,
        'new_script_portability': script_check,
        'navigation_local_links_and_fragments': navigation,
        'new_navigation': {'question': 22, 'chapter': 'B1C1', 'linked_from_original_book_order': True},
        'sample_stage_chapter_locations': stage_chapters,
        'previous_navigation_corrections_retained': ['N21 question seventeen is located in B3C5; its B2C3 mention is now explicitly a cross-reference', 'Current annotations.json is distinguished from the before/after revision record linked at question fifteen'],
        'closure_coverage_snapshot': {'basis': 'N25 baseline, not the newer N26 registry total', 'rows': 30, 'direct_dossier_claims': direct_claims, 'claims_with_modern_source_ids': modern_claims, 'row_content_md_svg_checked': True, 'target': coverage['current_round_target'], 'not_a_quality_or_completion_percentage': True},
        'render_evidence': {'pdf_pages': render, 'svg': svg_render, 'coverage_svg': coverage_render} if args.render_audit else None,
        'limits': ['Independent local review, not external academic peer review', 'Historical unconscious, heredity, and race concepts not independently validated as modern mechanisms', 'No new print-scan collation, Guillot search, or modern empirical experiment', 'Canvas structure checked, not imported into a third-party application', 'No new PR, CI, merge, or remote main acceptance claimed'],
    }
    if args.artifacts:
        artifacts = read(args.artifacts)
        for path, digest in artifacts.items():
            assert sha((B / path).read_bytes()) == digest, path
        results['audited_artifact_manifest'] = {'files': len(artifacts), 'all_sha256_match': True}
    print(json.dumps(results, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
