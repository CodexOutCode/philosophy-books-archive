"""N27 independent read-only verification. Every input location is explicit.

This script verifies source, boundaries, graph and retained history mechanically.
It does not impersonate semantic reading or repeat pixel-level visual inspection.
The optional render cache is evidence from an actual prior visual inspection.
"""
import argparse
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit
from pypdf import PdfReader

DIMS = ('translation_zh', 'referents_zh', 'quantifiers_connectives_zh',
        'inference_and_hidden_bridge_zh', 'descriptive_to_normative_zh',
        'context_and_counterevidence_zh', 'modern_testability_zh')
STAGE = 'N27'
STEM = 'N27-remote-immediate'
ANCHORS = [f'B2C1-P{i:03d}' for i in range(4, 12)]
CONTEXTS = [f'B2C1-P{i:03d}' for i in range(3, 13)] + ['B2C1-P047', 'B3C5-P065']
COUNTS = [1, 4, 2, 3, 1, 1, 6, 1]
MUTABLE = {'README.md'} | {'books/le-bon-1895/' + p for p in (
    'READING-ROUTE.md', '00-control/ACCEPTANCE-LOG.md', '00-control/HANDOFF.md',
    '00-control/TODO.md', 'tools/validate.py', '04-visuals/claim-workbench.canvas',
    '04-visuals/argument-network-complete.json', '04-visuals/README.md',
    '02-annotations/sentence-samples/ALL-SAMPLES.json',
    '02-annotations/sentence-samples/ALL-SAMPLES.md')}


def sha(data): return hashlib.sha256(data).hexdigest()
def blob(data): return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def norm(text): return ' '.join(text.split())
def squash(text): return ''.join(text.split())


class VisibleParagraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.current = None
        self.paragraphs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            assert self.current is None
            self.current = []

    def handle_endtag(self, tag):
        if tag == 'p' and self.current is not None:
            self.paragraphs.append(norm(''.join(self.current)))
            self.current = None

    def handle_data(self, text):
        if self.current is not None:
            self.current.append(text)


def tree_sha(entries):
    root = {}
    for entry in entries:
        branch = root
        parts = entry['path'].split('/')
        for part in parts[:-1]: branch = branch.setdefault(part, {})
        branch[parts[-1]] = entry['mode'], entry['sha']
    def digest(branch):
        payload = b''
        for name, value in sorted(branch.items(), key=lambda p: (p[0] + ('/' if isinstance(p[1], dict) else '')).encode()):
            mode, h = ('40000', digest(value)) if isinstance(value, dict) else value
            payload += mode.encode() + b' ' + name.encode() + b'\0' + bytes.fromhex(h)
        return hashlib.sha1(b'tree ' + str(len(payload)).encode() + b'\0' + payload).hexdigest()
    return digest(root)


def independent_spans(text):
    # N27 has no sentence-ending abbreviation except the bracketed page markers.
    masked = re.sub(r'\[p\.\s*\d+\]', lambda m: ' ' * len(m.group()), text)
    spans, start = [], 0
    for stop in re.finditer(r'[.!?][»”\"]?(?=\s|$)', masked):
        spans.append((start, stop.end()))
        start = stop.end()
        while start < len(text) and text[start].isspace(): start += 1
    assert start == len(text), 'Uncovered paragraph tail'
    return spans


def local_links(path):
    links = []
    for label, href in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc: continue
        target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
        assert target.exists(), (str(path), href, 'Missing local target')
        if parsed.fragment and target.suffix.lower() == '.md':
            headings = re.findall(r'^#+\s+(.+)$', target.read_text(encoding='utf-8'), re.M)
            ids = {re.sub(r'[^\w\- ]', '', h.strip().lower()).replace(' ', '-') for h in headings}
            assert unquote(parsed.fragment) in ids, (str(path), href, 'Missing Markdown heading')
        links.append({'label': label, 'href': href})
    return links


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('book-root', 'source-root', 'baseline'): parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--baseline-main', required=True)
    parser.add_argument('--baseline-tree', required=True)
    parser.add_argument('--render-cache', type=Path)
    parser.add_argument('--artifacts', type=Path)
    args = parser.parse_args()
    B, S = args.book_root.resolve(), args.source_root.resolve()
    R = B.parents[1]
    raw = (S / 'primary-fr.html').read_bytes()
    encoding = re.search(br'charset\s*=\s*([A-Za-z0-9_-]+)', raw).group(1).decode().lower()
    assert encoding == 'iso-8859-1'
    assert sha(raw) == '46a176c2bb9bd69e058bc793fa83041d0a88dbd510854d78b5816ff07a7a4442'
    html = VisibleParagraphs(); html.feed(raw.decode(encoding))
    source = {p['id']: p['text'] for p in read(S / 'paragraphs.json')}
    index = {p['id']: p for p in read(B / '01-sources/paragraph-index.json')}
    data = read(B / f'02-annotations/sentence-samples/{STEM}-units.json')
    contexts = {p['id']: p for p in data['complete_context_paragraphs']}
    assert list(contexts) == CONTEXTS
    context_checks = []
    for anchor, p in contexts.items():
        assert p['text'] == source[anchor]
        assert sha(p['text'].encode()) == p['sha256'] == index[anchor]['sha256']
        assert html.paragraphs.count(p['text']) == 1
        context_checks.append({'anchor': anchor, 'sha256': p['sha256'], 'html_paragraph_index': html.paragraphs.index(p['text'])})
    positions = [x['html_paragraph_index'] for x in context_checks]
    assert positions[:10] == list(range(197, 207))
    assert positions[10:] == [241, 542]
    assert len(data['dossiers']) == 1
    dossier = data['dossiers'][0]
    assert dossier['id'] == 'N27-REMOTE-IMMEDIATE-FACTORS' and dossier['parent_annotation_id'] == 'LB-16'
    assert set(dossier['related_annotation_ids']) == {'LB-03', 'LB-11', 'LB-13', 'LB-17', 'LB-30'}
    assert dossier['paragraph_anchors'] == ANCHORS
    assert dossier['paragraph_sha256_by_anchor'] == {a: contexts[a]['sha256'] for a in ANCHORS}
    units = dossier['sentences']
    assert len(units) == dossier['sentence_count'] == 19
    boundaries = []
    for anchor, count in zip(ANCHORS, COUNTS):
        group = [u for u in units if u['paragraph_anchor'] == anchor]
        assert len(group) == count and [u['ordinal_in_paragraph'] for u in group] == list(range(1, count+1))
        assert ' '.join(u['exact_text_fr'] for u in group) == source[anchor]
        spans = independent_spans(source[anchor])
        actual = [(u['span_codepoints']['start_inclusive'], u['span_codepoints']['end_exclusive']) for u in group]
        assert actual == spans
        boundaries.append({'anchor': anchor, 'complete_sentences': count, 'independent_spans': spans})
    for u in units:
        span = u['span_codepoints']
        assert source[u['paragraph_anchor']][span['start_inclusive']:span['end_exclusive']] == u['exact_text_fr']
        assert sha(u['exact_text_fr'].encode()) == u['sha256']
        assert u['sentence_id'] == f'{u["paragraph_anchor"]}-S{u["ordinal_in_paragraph"]:02d}-{u["sha256"][:12]}'
        assert u['source_id'] == 'S01'
        assert {k for k in u if k.endswith('_zh')} == set(DIMS)
        assert all(isinstance(u[k], str) and u[k].strip() for k in DIMS)
    assert data['coverage'] == {'new_complete_sentences':19, 'previous_complete_sentences':301, 'total_selected_complete_sentences':320, 'full_book_coverage':False}
    md = (B / f'02-annotations/sentence-samples/{STEM}-reading.md').read_text()
    for u in units:
        assert md.count('## ' + u['sentence_id']) == 1
        assert '原句：' + u['exact_text_fr'] in md
        assert all(u[k] in md for k in DIMS)
    for p in contexts.values(): assert f'### {p["id"]}\n{p["text"]}' in md

    registry = read(B / '02-annotations/sentence-samples/ALL-SAMPLES.json')
    all_units, old_units, set_checks, selected_contexts = [], [], [], set()
    dossier_count, excerpt_count = 0, 0
    for entry in registry['sets']:
        path = B / '02-annotations/sentence-samples' / entry['path']
        assert sha(path.read_bytes()) == entry['sha256']
        sample = read(path)
        selected = [u for d in sample['dossiers'] for u in d['sentences']]
        assert len(selected) == entry['complete_sentences'] and len(sample['dossiers']) == entry['dossiers']
        dossier_count += len(sample['dossiers']); all_units.extend(selected)
        if entry['stage'] != STAGE: old_units.extend(selected)
        for u in selected:
            a, span = u['paragraph_anchor'], u['span_codepoints']
            assert source[a][span['start_inclusive']:span['end_exclusive']] == u['exact_text_fr']
            assert sha(u['exact_text_fr'].encode()) == u['sha256']
            assert sha(source[a].encode()) == index[a]['sha256'] and source[a] in html.paragraphs
            selected_contexts.add(a)
        if entry['stage'] == 'N12':
            excerpts = [q for d in sample['dossiers'] for q in d['quoted_excerpt_units']]
            excerpt_count = len(excerpts)
            assert excerpt_count == entry['quoted_excerpt_segments_not_counted'] == 3
            assert not {q['sentence_id'] for q in excerpts} & {u['sentence_id'] for u in selected}
            for q in excerpts:
                a, sp = q['paragraph_anchor'], q['span_codepoints']
                assert source[a][sp['start_inclusive']:sp['end_exclusive']] == q['exact_text_fr']
                assert sha(q['exact_text_fr'].encode()) == q['sha256'] and source[a] in html.paragraphs
        set_checks.append({'stage':entry['stage'], 'sentences':len(selected), 'dossiers':len(sample['dossiers']), 'sha256':sha(path.read_bytes())})
    assert len(old_units) == len({u['sha256'] for u in old_units}) == 301
    assert not {u['sha256'] for u in units} & {u['sha256'] for u in old_units}
    assert len(all_units) == len({u['sentence_id'] for u in all_units}) == len({u['sha256'] for u in all_units}) == registry['complete_sentence_count'] == 320
    assert dossier_count == registry['dossier_count'] == 28
    assert len(registry['sets']) == 24 and not registry['full_book_sentence_coverage']

    graph = read(B / '04-visuals/N27-argument-controls.json')
    canvas = read(B / '04-visuals/N27-argument-controls.canvas')
    nodes = {n['id']: n for n in graph['nodes']}
    edges = {e['id']: (e['source'], e['target']) for e in graph['edges']}
    assert len(nodes) == len(graph['nodes']) == len(canvas['nodes'])
    assert len(edges) == len(graph['edges']) == len(canvas['edges'])
    assert set(nodes) == {n['id'] for n in canvas['nodes']}
    assert edges == {e['id']: (e['fromNode'], e['toNode']) for e in canvas['edges']}
    assert all(s in nodes and t in nodes for s, t in edges.values())
    for n in canvas['nodes']:
        assert nodes[n['id']]['label'] in n['text'] and all(a in n['text'] for a in nodes[n['id']]['anchors'])
        assert n['type'] == 'text' and n['height'] > 0 and n['width'] > 0
    for e in canvas['edges']: assert next(x for x in graph['edges'] if x['id']==e['id'])['relation'] in e['label']
    for item in graph['nodes'] + graph['edges']:
        assert item['anchors'] and set(item['anchors']) <= set(contexts)
        assert item['source_id'] == 'S01' and item['revision_trigger']
    assert graph['not_causal_estimates']
    assert len(nodes) == 10 and len(edges) == 11
    assert 'B2C1-P004' in nodes['N27-RANK']['anchors']
    for edge in graph['edges']:
        assert set(nodes[edge['source']]['anchors'] + nodes[edge['target']]['anchors']) <= set(edge['anchors'])
    dot = (B / '04-visuals/N27-argument-controls.dot').read_text()
    dn = {i: json.loads('"' + label + '"') for i, label in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$', dot, re.M)}
    de = {i: (s, t) for s, t, i in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$', dot, re.M)}
    assert set(dn) == set(nodes) and de == edges
    for ident, label in dn.items(): assert nodes[ident]['label'] in label and all(a in label for a in nodes[ident]['anchors'])
    svg = ET.parse(B / '04-visuals/N27-argument-controls.svg'); ns = {'s':'http://www.w3.org/2000/svg'}
    sn, se = {}, {}
    for group in svg.findall('.//s:g', ns):
        kind = group.attrib.get('class')
        if kind not in {'node','edge'}: continue
        title = group.find('s:title',ns).text
        labels = [t.text for t in group.findall('s:text',ns)]
        if kind == 'node': sn[title] = labels
        else:
            assert len(labels) == 1
            se[labels[0]] = tuple(title.split('->'))
    assert set(sn) == set(nodes) and se == edges
    for ident, labels in sn.items():
        assert nodes[ident]['label'] in labels
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}', '\n'.join(labels)) == nodes[ident]['anchors']

    mg = read(B / '04-visuals/argument-network-complete.json')
    mc = read(B / '04-visuals/claim-workbench.canvas')
    assert len(mg['nodes']) == len(mc['nodes']) == len({n['id'] for n in mg['nodes']}) == len({n['id'] for n in mc['nodes']}) == 64
    assert {n['id'] for n in mg['nodes']} == {n['id'] for n in mc['nodes']}
    assert len(mg['edges']) == len(mc['edges']) == 111
    new_nodes = [n for n in mg['nodes'] if n['id'].startswith('D-N27-')]
    new_edges = [e for e in mg['edges'] if 'N27' in e.get('id','')]
    assert len(new_nodes) == len(new_edges) == 1
    assert new_nodes[0]['anchors'] == ANCHORS and new_nodes[0]['kind'] == 'sentence_dossier'
    assert new_edges[0]['source'] == new_nodes[0]['id'] and new_edges[0]['target'] == 'LB-16'
    assert (B / '04-visuals' / new_nodes[0]['path']).resolve().is_file()
    assert Counter((e['source'],e['target']) for e in mg['edges']) == Counter((e['fromNode'],e['toNode']) for e in mc['edges'])
    annotations = {a['id']:a for a in read(B / '02-annotations/annotations.json')}
    body = '\n'.join((B / ('02-annotations/' + f)).read_text() for f in ('01-foundations.md','02-beliefs-and-institutions.md'))
    assert set(annotations) == {f'LB-{i:02d}' for i in range(1,31)}
    gn = {n['id']:n for n in mg['nodes'] if n['kind']=='annotation'}
    cn = {n['id']:n for n in mc['nodes'] if n['id'].startswith('LB-')}
    assert set(gn) == set(cn) == set(annotations)
    for ident,a in annotations.items():
        assert a['title'] in body
        for key in ('critical_annotation','conditions_and_alternative','verdict','revision_trigger'): assert a[key] in body
        assert gn[ident]['label']==a['title'] and gn[ident]['anchors']==a['anchors'] and gn[ident]['verdict']==a['verdict']
        assert a['title'] in cn[ident]['text'] and a['verdict'] in cn[ident]['text']
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}',cn[ident]['text'])==a['anchors']
        for p in a['primary_context']:
            assert p['text']==source[p['id']] and sha(p['text'].encode())==p['sha256']==index[p['id']]['sha256'] and p['text'] in html.paragraphs

    pdf = B / f'04-visuals/{STEM}-reading.pdf'; pages = PdfReader(pdf).pages
    assert len(pages)==21
    for page,u in zip(pages[1:20],units):
        text = page.extract_text()
        assert u['sentence_id'] in text and squash(u['exact_text_fr']) in squash(text)
        for key in DIMS: assert squash(u[key]) in squash(text),(u['sentence_id'],key)
    assert '320' in pages[0].extract_text() and '28组' in pages[0].extract_text()
    render, svg_render = None, None
    if args.render_cache:
        render = read(args.render_cache / 'RENDER-MANIFEST.json')
        assert render['pdf_sha256']==sha(pdf.read_bytes()) and render['rendered_pages']==21
        assert len(render['page_image_sha256'])==21 and render['all_pages_visually_inspected']
        for name,digest in render['page_image_sha256'].items(): assert sha((args.render_cache/name).read_bytes())==digest
        svg_render = read(args.render_cache / 'SVG-RENDER.json')
        assert svg_render['svg_sha256']==sha((B/'04-visuals/N27-argument-controls.svg').read_bytes())
        assert svg_render['png_sha256']==sha((args.render_cache/'N27-argument-controls.png').read_bytes()) and svg_render['visually_inspected']

    baseline = read(args.baseline); base_map = {x['path']:x['sha'] for x in baseline}
    assert len(base_map)==len(baseline)==500 and tree_sha(baseline)==args.baseline_tree
    retained_graphs = {}
    for filename,graph_data in (('argument-network-complete.json',mg),('claim-workbench.canvas',mc)):
        retained = dict(graph_data)
        retained['nodes'] = [n for n in graph_data['nodes'] if not n['id'].startswith('D-N27-')]
        retained['edges'] = [e for e in graph_data['edges'] if 'N27' not in e.get('id','')]
        restored = blob(json.dumps(retained,ensure_ascii=False,indent=2).encode())
        assert restored==base_map['books/le-bon-1895/04-visuals/'+filename]
        retained_graphs[filename] = {'retained_nodes':len(retained['nodes']),'retained_edges':len(retained['edges']),'restored_baseline_git_blob':restored}
    retained = dict(registry); retained['dossier_count']=27; retained['complete_sentence_count']=301
    retained['sets'] = [e for e in registry['sets'] if e['stage']!=STAGE]
    registry_blob = blob(json.dumps(retained,ensure_ascii=False,indent=2).encode())
    assert registry_blob==base_map['books/le-bon-1895/02-annotations/sentence-samples/ALL-SAMPLES.json']
    checks, changed = [], []
    for entry in baseline:
        path = R/entry['path']; assert path.is_file(),entry['path']
        actual = blob(path.read_bytes()); unchanged=actual==entry['sha']
        if not unchanged: changed.append(entry['path'])
        if entry['path'] not in MUTABLE: assert unchanged,('Unexpected historical mutation',entry['path'])
        checks.append({'path':entry['path'],'expected_git_blob':entry['sha'],'actual_git_blob':actual,'unchanged':unchanged,'frozen':entry['path'] not in MUTABLE})
    assert set(changed)==MUTABLE
    history = [c for c in checks if '/05-audit/' in c['path'] or c['path'].endswith('.pdf') or ('/sentence-samples/' in c['path'] and Path(c['path']).name not in {'ALL-SAMPLES.json','ALL-SAMPLES.md'})]
    assert all(c['unchanged'] for c in history)
    guard = read(B/'05-audit/N27/HISTORICAL-GUARD.json')
    assert guard['baseline_main']==args.baseline_main and guard['checked']==len(guard['files']) and guard['all_equal']
    for path,v in guard['files'].items(): assert base_map[path]==v['expected_git_blob']==v['actual_git_blob']==blob((R/path).read_bytes())
    before = {str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    validators = {}
    for filename in ('validate.py','validate_n25.py','validate_n26.py','validate_n27.py'):
        result = subprocess.run([sys.executable,str(B/'tools'/filename)],capture_output=True,text=True,check=True)
        validators[filename] = json.loads(result.stdout)
    after = {str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    assert before==after,'Validator mutated the book tree'
    assert validators['validate.py']==read(B/'05-audit/N27/INTEGRITY.json')
    assert validators['validate_n27.py']==read(B/'05-audit/N27/SENTENCE-INTEGRITY.json')
    portability = {}
    for filename in ('render_remote_immediate_reader.py','validate_n27.py'):
        text=(B/'tools'/filename).read_text(); assert '/workspace/' not in text and '/home/agent/' not in text
        portability[filename] = 'Project-relative paths; no machine-specific workspace'
    visual_intro = (B/'04-visuals/README.md').read_text().split('## 首批可视化')[0]
    assert '当前入口（N27）' in visual_intro and 'N27-argument-controls.svg' in visual_intro and f'{STEM}-reading.pdf' in visual_intro
    todo=(B/'00-control/TODO.md').read_text(); row=next(l for l in todo.splitlines() if l.startswith('|N27 '))
    assert ('待验证' in row or ('90' in row and '待合并' in row)) and '100' not in row
    state = 'awaiting_final_review' if '待验证' in row else 'locally_accepted_90_awaiting_merge'
    if state=='locally_accepted_90_awaiting_merge':
        assert '90' in (B/'00-control/HANDOFF.md').read_text() and '本地90' in (B/'00-control/ACCEPTANCE-LOG.md').read_text()
    assert 'N32' in todo and '不默认N34' in todo and all(f'|N{i} P1|' in todo for i in range(28,33))
    assert all(x in todo for x in ('N03','N05','T02'))
    navigation={str(p.relative_to(R)):local_links(p) for p in (R/'README.md',B/'READING-ROUTE.md',B/'04-visuals/README.md')}
    route=(B/'READING-ROUTE.md').read_text()
    assert f'{STEM}-reading.md' in route and all(x in route for x in ('序言','第一卷','第二卷','第三卷','LB02','LB13','LB17'))
    assert '02-annotations/01-foundations.md' in route and '02-annotations/02-beliefs-and-institutions.md' in route
    assert 'READING-ROUTE.md' in (R/'README.md').read_text() and f'{STEM}-reading.pdf' in (R/'README.md').read_text()
    assert '领袖反馈可跨读第三卷第五章的第十七问' in route and '反映当前修订，前后记录见第十五问' in route
    stage_chapters={}
    for entry in registry['sets']:
        sample=read(B/'02-annotations/sentence-samples'/entry['path'])
        stage_chapters[entry['stage']]=sorted({u['paragraph_anchor'].split('-')[0] for d in sample['dossiers'] for u in d['sentences']})
    assert stage_chapters[STAGE]==['B2C1']
    assert new_nodes[0]['id'] == 'D-N27-FACTORS' and new_edges[0]['id'] == 'E-N27-LB16'
    assert '## 二十三、背景与触发分层，是否已证明某个因素凌驾一切？' in route
    second_volume_row = next(line for line in route.splitlines() if line.startswith('- 第二卷：'))
    assert '二十三问' in second_volume_row.split('第二章')[0]
    coverage=read(B/'03-comparisons/ENHANCEMENT-COVERAGE.json')
    assert coverage['selected_sentences']==287 and coverage['dossiers']==26 and 'N25' in coverage['snapshot']
    assert coverage['not_full_book_sentence_coverage'] and coverage['not_all_claims_modern_empirical_review']
    assert len(coverage['rows'])==30
    old_dossiers,old_paragraphs={},set()
    for entry in registry['sets']:
        if entry['stage'] in {'N26','N27'}: continue
        sample=read(B/'02-annotations/sentence-samples'/entry['path'])
        for ds in sample['dossiers']:
            old_dossiers.setdefault(ds['parent_annotation_id'],[]).append(entry['stage'])
            old_paragraphs.update(u['paragraph_anchor'] for u in ds['sentences'])
    for row in coverage['rows']:
        ann=annotations[row['id']]
        assert row['title']==ann['title'] and row['direct_sentence_dossiers']==list(dict.fromkeys(old_dossiers.get(row['id'],[])))
        assert row['anchor_overlap_with_selected_paragraphs']==[a for a in ann['anchors'] if a in old_paragraphs]
        assert row['modern_source_ids']==ann.get('modern_sources',[])
    assert sum(bool(r['direct_sentence_dossiers']) for r in coverage['rows'])==22
    assert sum(bool(r['modern_source_ids']) for r in coverage['rows'])==9
    results={
        'status':'pass','local_stage_state':state,
        'source_html':{'sha256':sha(raw),'encoding':encoding,'direct_visible_paragraph_parser':True,'paragraphs_json_sha256':sha((S/'paragraphs.json').read_bytes())},
        'contexts':context_checks,'complete_sentence_boundaries':boundaries,
        'new_sentence_checks':[{'id':u['sentence_id'],'sha256':u['sha256'],'span':u['span_codepoints']} for u in units],
        'single_contiguous_eight_paragraph_dossier':True,
        'semantic_assessment_in_report_not_generated_by_structural_checks':True,
        'registry':{'old_unique_sentences':301,'new_unique_sentences':19,'total_unique_sentences':320,'dossiers':28,'sets':set_checks,'source_paragraphs_directly_checked':len(selected_contexts),'n12_unfinished_excerpts_excluded':excerpt_count,'retained_registry_restores_baseline_blob':registry_blob},
        'module_graph':{'nodes':len(nodes),'edges':len(edges),'json_canvas_dot_svg_nodes_edges_labels_anchors_match':True,'dot_svg_show_edge_ids_not_full_relation_text':True},
        'main_graph':{'nodes':64,'edges':111,'canvas_multisets_match':True,'all_thirty_claims_match_current_annotations_and_main_prose':True,'all_primary_contexts_match_html':True,'retained_graphs_restore_baseline_blobs':retained_graphs},
        'pdf':{'pages':len(pages),'sha256':sha(pdf.read_bytes()),'all_nineteen_original_sentences_and_seven_dimensions_present':True,'supplied_render_evidence_matches':bool(args.render_cache),'visual_review_repeated_by_this_script':False},
        'baseline':{'main_supplied_by_parent_not_remotely_rechecked':args.baseline_main,'tree_reconstructed':tree_sha(baseline),'file_count':len(baseline),'intentionally_changed_paths':sorted(changed),'frozen_files':len(baseline)-len(MUTABLE),'historical_audits_pdf_sentence_files':len(history),'all_frozen_files_unchanged':True,'annotations_blob_unchanged':blob((B/'02-annotations/annotations.json').read_bytes()),'author_guard_verified_files':len(guard['files']),'validators_did_not_modify_book_tree':True,'files':checks},
        'validators_read_only_stdout':validators,'new_script_portability':portability,
        'navigation_local_links_and_fragments':navigation,'sample_stage_chapter_locations':stage_chapters,
        'closure_coverage_snapshot':{'basis':'Unchanged N25 closure snapshot; not N27 current totals','rows':30,'direct_dossier_claims':22,'claims_with_modern_source_ids':9,'not_a_quality_or_completion_percentage':True,'current_round_target':coverage['current_round_target']},
        'render_evidence':{'pdf_pages':render,'svg':svg_render} if args.render_cache else None,
        'limits':['Independent local review, not external scholarly peer review','French Revolution claims reviewed as author narrative, not independently verified history','The earlier book and its four cited chapters not independently read','No modern empirical validation or refutation of historical race/heredity claims','Canvas structure checked, not imported in a third-party application','No PR, CI, merge, or remote main acceptance performed by this audit']}
    if args.artifacts:
        artifacts=read(args.artifacts)
        for path,digest in artifacts.items(): assert sha((B/path).read_bytes())==digest,path
        results['audited_artifact_manifest']={'files':len(artifacts),'all_sha256_match':True}
    print(json.dumps(results,ensure_ascii=False,indent=2))


if __name__=='__main__': main()
