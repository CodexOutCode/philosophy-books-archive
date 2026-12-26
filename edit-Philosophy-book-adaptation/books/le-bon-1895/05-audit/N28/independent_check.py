"""N28 independent read-only audit. Explicit inputs; JSON results go only to stdout.
Mechanical checks do not certify semantics or repeat a human visual inspection.
Optional render-cache evidence is hash-bound to an inspection already performed.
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

STEM = 'N28-leadership-dependence'
SELECTED = [f'B2C3-P{i:03d}' for i in range(8, 14)]
CONTEXT = [f'B2C3-P{i:03d}' for i in range(4, 15)] + ['B3C5-P022']
COUNTS = [5, 5, 2, 5, 3, 6]
DIMENSIONS = ('translation_zh', 'referents_zh', 'quantifiers_connectives_zh', 'inference_and_hidden_bridge_zh', 'descriptive_to_normative_zh', 'context_and_counterevidence_zh', 'modern_testability_zh')
MUTABLE = {'README.md'} | {'books/le-bon-1895/' + s for s in ('READING-ROUTE.md', '00-control/ACCEPTANCE-LOG.md', '00-control/HANDOFF.md', '00-control/TODO.md', 'tools/validate.py', '04-visuals/claim-workbench.canvas', '04-visuals/argument-network-complete.json', '04-visuals/README.md', '02-annotations/sentence-samples/ALL-SAMPLES.json', '02-annotations/sentence-samples/ALL-SAMPLES.md')}
def sha(x): return hashlib.sha256(x).hexdigest()
def blob(x): return hashlib.sha1(b'blob ' + str(len(x)).encode() + b'\0' + x).hexdigest()
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def serial(x): return json.dumps(x, ensure_ascii=False, indent=2).encode()
def compact(x): return ''.join(x.split())

class RawParagraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.active = None
        self.texts = []
    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            assert self.active is None
            self.active = []
    def handle_endtag(self, tag):
        if tag == 'p' and self.active is not None:
            self.texts.append(' '.join(''.join(self.active).split()))
            self.active = None
    def handle_data(self, data):
        if self.active is not None: self.active.append(data)

def sentence_spans(text):
    # Independent punctuation scan. Page numbers are not sentence boundaries.
    # The six N28 paragraphs contain no other full-stop abbreviations.
    masked = re.sub(r'\[p\.\s*\d+\]', lambda m: ' ' * len(m[0]), text)
    result, start = [], 0
    for end in re.finditer(r'[.!?](?=\s|$)', masked):
        result.append((start, end.end()))
        start = end.end()
        while start < len(text) and text[start].isspace(): start += 1
    assert start == len(text)
    return result

def tree_digest(entries):
    root = {}
    for entry in entries:
        d = root
        parts = entry['path'].split('/')
        for part in parts[:-1]: d = d.setdefault(part, {})
        d[parts[-1]] = (entry['mode'], entry['sha'])
    def rec(d):
        payload = b''
        for name, v in sorted(d.items(), key=lambda x: (x[0] + ('/' if isinstance(x[1],dict) else '')).encode()):
            mode, digest = ('40000', rec(v)) if isinstance(v,dict) else v
            payload += mode.encode() + b' ' + name.encode() + b'\0' + bytes.fromhex(digest)
        return hashlib.sha1(b'tree ' + str(len(payload)).encode() + b'\0' + payload).hexdigest()
    return rec(root)

def navigation(path):
    links = []
    for label, href in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', path.read_text()):
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc: continue
        target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
        assert target.exists(), (path.name, href)
        if parsed.fragment and target.suffix == '.md':
            headings = re.findall(r'^#+\s+(.+)$', target.read_text(), re.M)
            ids = {re.sub(r'[^\w\- ]', '', h.strip().lower()).replace(' ', '-') for h in headings}
            assert unquote(parsed.fragment) in ids, (path.name, href)
        links.append({'label': label, 'href': href})
    return links

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for name in ('book-root','source-root','baseline'): ap.add_argument('--'+name, type=Path, required=True)
    for name in ('baseline-main','baseline-tree'): ap.add_argument('--'+name, required=True)
    ap.add_argument('--render-cache', type=Path)
    ap.add_argument('--artifacts', type=Path)
    a = ap.parse_args()
    B, S = a.book_root.resolve(), a.source_root.resolve()
    R = B.parents[1]
    raw = (S/'primary-fr.html').read_bytes()
    assert sha(raw) == '46a176c2bb9bd69e058bc793fa83041d0a88dbd510854d78b5816ff07a7a4442'
    encoding = re.search(br'charset\s*=\s*([\w-]+)',raw)[1].decode().lower()
    assert encoding == 'iso-8859-1'
    parsed = RawParagraphs(); parsed.feed(raw.decode(encoding))
    source = {p['id']: p['text'] for p in load(S/'paragraphs.json')}
    index = {p['id']: p for p in load(B/'01-sources/paragraph-index.json')}
    D = load(B/f'02-annotations/sentence-samples/{STEM}-units.json')
    ctx = {p['id']: p for p in D['complete_context_paragraphs']}
    assert list(ctx) == CONTEXT
    contexts = []
    for anchor,p in ctx.items():
        assert p['text'] == source[anchor]
        assert sha(p['text'].encode()) == p['sha256'] == index[anchor]['sha256']
        assert parsed.texts.count(p['text']) == 1
        contexts.append({'anchor':anchor,'sha256':p['sha256'],'html_paragraph_index':parsed.texts.index(p['text'])})
    assert [x['html_paragraph_index'] for x in contexts] == list(range(288,299)) + [499]
    assert len(D['dossiers']) == 1
    ds = D['dossiers'][0]; units = ds['sentences']
    assert ds['id'] == 'N28-LEADERSHIP-DEPENDENCE' and ds['parent_annotation_id'] == 'LB-21'
    assert set(ds['related_annotation_ids']) == {'LB-15','LB-22','LB-23','LB-29'}
    assert ds['paragraph_anchors'] == SELECTED
    assert ds['paragraph_sha256_by_anchor'] == {k:ctx[k]['sha256'] for k in SELECTED}
    assert len(units) == ds['sentence_count'] == 26
    bounds = []
    for anchor,count in zip(SELECTED,COUNTS):
        group = [u for u in units if u['paragraph_anchor'] == anchor]
        spans = sentence_spans(source[anchor])
        assert len(group) == len(spans) == count
        assert [u['ordinal_in_paragraph'] for u in group] == list(range(1,count+1))
        assert ' '.join(u['exact_text_fr'] for u in group) == source[anchor]
        assert spans == [(u['span_codepoints']['start_inclusive'],u['span_codepoints']['end_exclusive']) for u in group]
        bounds.append({'anchor':anchor,'complete_sentences':count,'independent_spans':spans})
    md = (B/f'02-annotations/sentence-samples/{STEM}-reading.md').read_text()
    for u in units:
        sp = u['span_codepoints']
        assert source[u['paragraph_anchor']][sp['start_inclusive']:sp['end_exclusive']] == u['exact_text_fr']
        assert sha(u['exact_text_fr'].encode()) == u['sha256']
        assert u['sentence_id'] == f'{u["paragraph_anchor"]}-S{u["ordinal_in_paragraph"]:02d}-{u["sha256"][:12]}'
        assert u['source_id'] == 'S01' and {k for k in u if k.endswith('_zh')} == set(DIMENSIONS)
        assert md.count('## '+u['sentence_id']) == 1 and '原句：'+u['exact_text_fr'] in md
        assert all(isinstance(u[k],str) and u[k].strip() and u[k] in md for k in DIMENSIONS)
    for p in ctx.values(): assert '### '+p['id']+'\n'+p['text'] in md
    assert D['coverage'] == {'new_complete_sentences':26,'previous_complete_sentences':320,'total_selected_complete_sentences':346,'full_book_coverage':False}
    # Check accepted corrections as exact text content, not just nonempty fields.
    byid = {(u['paragraph_anchor'],u['ordinal_in_paragraph']):u for u in units}
    assert '增至原来的十倍' in byid[('B2C3-P009',3)]['translation_zh']
    assert '自行指引' in byid[('B2C3-P011',3)]['translation_zh']
    assert '很快而非即刻' in byid[('B2C3-P011',1)]['quantifiers_connectives_zh']
    assert '另一个半球' in byid[('B2C3-P009',5)]['translation_zh']
    assert '当时仅逮捕' in byid[('B2C3-P013',4)]['translation_zh']

    registry = load(B/'02-annotations/sentence-samples/ALL-SAMPLES.json')
    allunits,oldunits,sets,selectedctx = [],[],[],set()
    dossiers,excerpts = 0,0
    for entry in registry['sets']:
        path = B/'02-annotations/sentence-samples'/entry['path']; sample = load(path)
        assert sha(path.read_bytes()) == entry['sha256']
        us = [u for d in sample['dossiers'] for u in d['sentences']]
        assert len(us)==entry['complete_sentences'] and len(sample['dossiers'])==entry['dossiers']
        allunits.extend(us); dossiers += len(sample['dossiers'])
        if entry['stage']!='N28': oldunits.extend(us)
        for u in us:
            sp = u['span_codepoints']; anchor = u['paragraph_anchor']
            assert source[anchor][sp['start_inclusive']:sp['end_exclusive']] == u['exact_text_fr']
            assert sha(u['exact_text_fr'].encode()) == u['sha256']
            assert source[anchor] in parsed.texts and sha(source[anchor].encode())==index[anchor]['sha256']
            selectedctx.add(anchor)
        if entry['stage']=='N12':
            quoted = [u for d in sample['dossiers'] for u in d['quoted_excerpt_units']]
            excerpts = len(quoted); assert excerpts == entry['quoted_excerpt_segments_not_counted'] == 3
            assert not {u['sentence_id'] for u in quoted}&{u['sentence_id'] for u in us}
        sets.append({'stage':entry['stage'],'sentences':len(us),'dossiers':len(sample['dossiers']),'sha256':entry['sha256']})
    assert len(oldunits)==len({u['sha256'] for u in oldunits})==320
    assert len(allunits)==len({u['sha256'] for u in allunits})==len({u['sentence_id'] for u in allunits})==registry['complete_sentence_count']==346
    assert not {u['sha256'] for u in oldunits}&{u['sha256'] for u in units}
    assert dossiers==registry['dossier_count']==29 and len(sets)==25 and registry['full_book_sentence_coverage'] is False

    G=load(B/'04-visuals/N28-argument-controls.json'); C=load(B/'04-visuals/N28-argument-controls.canvas')
    nodes={n['id']:n for n in G['nodes']}; edges={e['id']:(e['source'],e['target']) for e in G['edges']}
    assert len(nodes)==len(G['nodes'])==len(C['nodes'])==10 and len(edges)==len(G['edges'])==len(C['edges'])==11
    assert set(nodes)=={n['id'] for n in C['nodes']} and edges=={e['id']:(e['fromNode'],e['toNode']) for e in C['edges']}
    for n in C['nodes']:
        assert n['type']=='text' and n['width']>0 and n['height']>0
        assert nodes[n['id']]['label'] in n['text'] and all(x in n['text'] for x in nodes[n['id']]['anchors'])
    for e in C['edges']: assert next(x['relation'] for x in G['edges'] if x['id']==e['id']) in e['label']
    for item in G['nodes']+G['edges']:
        assert item['source_id']=='S01' and item['anchors'] and set(item['anchors'])<=set(ctx)
        assert item['revision_trigger'].strip()
    assert len({e['revision_trigger'] for e in G['edges']})==11 and G['not_causal_estimates'] is True
    for e in G['edges']:
        assert e['source'] in nodes and e['target'] in nodes
        assert set(nodes[e['source']]['anchors']+nodes[e['target']]['anchors'])<=set(e['anchors'])
    dot=(B/'04-visuals/N28-argument-controls.dot').read_text()
    dn={i:json.loads('"'+label+'"') for i,label in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$',dot,re.M)}
    de={i:(s,t) for s,t,i in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$',dot,re.M)}
    assert set(dn)==set(nodes) and de==edges
    for i,text in dn.items(): assert nodes[i]['label'] in text and all(x in text for x in nodes[i]['anchors'])
    xml=ET.parse(B/'04-visuals/N28-argument-controls.svg'); ns={'s':'http://www.w3.org/2000/svg'}; sn,se={},{}
    for group in xml.findall('.//s:g',ns):
        kind=group.attrib.get('class')
        if kind not in {'node','edge'}: continue
        title=group.find('s:title',ns).text; labels=[t.text for t in group.findall('s:text',ns)]
        if kind=='node':sn[title]=labels
        else: assert len(labels)==1;se[labels[0]]=tuple(title.split('->'))
    assert set(sn)==set(nodes) and se==edges
    for i,labels in sn.items():
        assert nodes[i]['label'] in labels
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}','\n'.join(labels))==nodes[i]['anchors']

    mg=load(B/'04-visuals/argument-network-complete.json'); mc=load(B/'04-visuals/claim-workbench.canvas')
    assert len(mg['nodes'])==len(mc['nodes'])==len({n['id'] for n in mg['nodes']})==65
    assert len(mg['edges'])==len(mc['edges'])==112
    assert {n['id'] for n in mg['nodes']}=={n['id'] for n in mc['nodes']}
    assert Counter((e['source'],e['target']) for e in mg['edges'])==Counter((e['fromNode'],e['toNode']) for e in mc['edges'])
    newnodes=[n for n in mg['nodes'] if n['id'].startswith('D-N28-')]; newedges=[e for e in mg['edges'] if 'N28' in e.get('id','')]
    assert len(newnodes)==len(newedges)==1 and newnodes[0]['id']=='D-N28-LEADERSHIP'
    assert newnodes[0]['anchors']==SELECTED and newnodes[0]['kind']=='sentence_dossier'
    assert newedges[0]['id']=='E-N28-LB21' and newedges[0]['source']==newnodes[0]['id'] and newedges[0]['target']=='LB-21'
    assert (B/'04-visuals'/newnodes[0]['path']).resolve().is_file()
    assert all(t in newnodes[0]['revision_trigger'] for t in ('独立偏好','及时替代','自主协调','回修'))
    assert all(t in newedges[0]['revision_trigger'] for t in ('威慑','资源中断','自主协调','修订LB21'))
    annotations={x['id']:x for x in load(B/'02-annotations/annotations.json')}
    body='\n'.join((B/'02-annotations'/p).read_text() for p in ('01-foundations.md','02-beliefs-and-institutions.md'))
    assert set(annotations)=={f'LB-{i:02d}' for i in range(1,31)}
    gn={n['id']:n for n in mg['nodes'] if n['kind']=='annotation'}; cn={n['id']:n for n in mc['nodes'] if n['id'].startswith('LB-')}
    assert set(gn)==set(cn)==set(annotations)
    for ident,ann in annotations.items():
        for key in ('title','critical_annotation','conditions_and_alternative','verdict','revision_trigger'): assert ann[key] in body
        assert gn[ident]['label']==ann['title'] and gn[ident]['anchors']==ann['anchors'] and gn[ident]['verdict']==ann['verdict']
        assert ann['title'] in cn[ident]['text'] and ann['verdict'] in cn[ident]['text']
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}',cn[ident]['text'])==ann['anchors']
        for p in ann['primary_context']:
            assert p['text']==source[p['id']] and p['text'] in parsed.texts and sha(p['text'].encode())==p['sha256']==index[p['id']]['sha256']

    pdf=B/f'04-visuals/{STEM}-reading.pdf'; pages=PdfReader(pdf).pages
    assert len(pages)==28
    for page,u in zip(pages[1:27],units):
        t=page.extract_text(); assert u['sentence_id'] in t and compact(u['exact_text_fr']) in compact(t)
        assert all(compact(u[k]) in compact(t) for k in DIMENSIONS)
    assert '346' in pages[0].extract_text() and '29组' in pages[0].extract_text()
    visual=None
    if a.render_cache:
        render=load(a.render_cache/'RENDER-MANIFEST.json'); svg=load(a.render_cache/'SVG-RENDER.json')
        assert render['pdf_sha256']==sha(pdf.read_bytes()) and render['rendered_pages']==28
        assert len(render['page_image_sha256'])==28 and render['all_pages_visually_inspected']
        for name,digest in render['page_image_sha256'].items(): assert sha((a.render_cache/name).read_bytes())==digest
        assert svg['svg_sha256']==sha((B/'04-visuals/N28-argument-controls.svg').read_bytes())
        assert svg['png_sha256']==sha((a.render_cache/'N28-argument-controls.png').read_bytes()) and svg['visually_inspected']
        visual={'pdf_pages':render,'svg':svg,'visual_inspection_repeated_by_this_script':False}

    baseline=load(a.baseline); bm={x['path']:x['sha'] for x in baseline}
    assert len(baseline)==len(bm)==518 and tree_digest(baseline)==a.baseline_tree
    restored={}
    for name,g in (('argument-network-complete.json',mg),('claim-workbench.canvas',mc)):
        old=dict(g); old['nodes']=[n for n in g['nodes'] if not n['id'].startswith('D-N28-')]; old['edges']=[e for e in g['edges'] if 'N28' not in e.get('id','')]
        digest=blob(serial(old));assert digest==bm['books/le-bon-1895/04-visuals/'+name]
        restored[name]={'nodes':len(old['nodes']),'edges':len(old['edges']),'baseline_git_blob':digest}
    oldreg=dict(registry);oldreg['dossier_count']=28;oldreg['complete_sentence_count']=320;oldreg['sets']=[e for e in registry['sets'] if e['stage']!='N28']
    regblob=blob(serial(oldreg));assert regblob==bm['books/le-bon-1895/02-annotations/sentence-samples/ALL-SAMPLES.json']
    frozen,changed=[],[]
    for entry in baseline:
        p=R/entry['path'];assert p.is_file(),entry['path']
        actual=blob(p.read_bytes());equal=actual==entry['sha']
        if not equal: changed.append(entry['path'])
        if entry['path'] not in MUTABLE: assert equal,('Frozen path changed',entry['path'])
        frozen.append({'path':entry['path'],'expected_git_blob':entry['sha'],'actual_git_blob':actual,'unchanged':equal,'frozen':entry['path'] not in MUTABLE})
    assert set(changed)==MUTABLE
    guard=load(B/'05-audit/N28/HISTORICAL-GUARD.json'); assert guard['baseline_main']==a.baseline_main and guard['checked']==len(guard['files']) and guard['all_equal']
    for name,v in guard['files'].items(): assert bm[name]==v['expected_git_blob']==v['actual_git_blob']==blob((R/name).read_bytes())
    snapshot=lambda:{str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    before=snapshot(); validators={}
    for name in ('validate.py','validate_n25.py','validate_n26.py','validate_n27.py','validate_n28.py'):
        out=subprocess.run([sys.executable,str(B/'tools'/name)],capture_output=True,text=True,check=True)
        validators[name]=json.loads(out.stdout)
    assert before==snapshot(),'A validator changed the book tree'
    assert validators['validate.py']==load(B/'05-audit/N28/INTEGRITY.json') and validators['validate_n28.py']==load(B/'05-audit/N28/SENTENCE-INTEGRITY.json')
    for name in ('render_leadership_dependence_reader.py','validate_n28.py'):
        text=(B/'tools'/name).read_text(); assert '/workspace/' not in text and '/home/agent/' not in text
    todo=(B/'00-control/TODO.md').read_text(); row=next(x for x in todo.splitlines() if x.startswith('|N28 '))
    assert '100' not in row and ('待验证' in row or ('90' in row and '待合并' in row))
    state='awaiting_final_review' if '待验证' in row else 'locally_accepted_90_awaiting_merge'
    if state=='locally_accepted_90_awaiting_merge':
        handoff=(B/'00-control/HANDOFF.md').read_text(); acceptance=(B/'00-control/ACCEPTANCE-LOG.md').read_text()
        assert '当前本地90' in handoff and '远端10尚未发生' in handoff
        assert 'N28本地90' in acceptance and '远端10待正常合并/main核验' in acceptance.split('N28本地90')[-1]
    assert all(f'|N{i} P1|' in todo for i in range(29,33)) and '不默认N34' in todo and all(x in todo for x in ('N03','N05','T02'))
    routes={str(p.relative_to(R)):navigation(p) for p in (R/'README.md',B/'READING-ROUTE.md',B/'04-visuals/README.md')}
    route=(B/'READING-ROUTE.md').read_text()
    volume_row=next(line for line in route.splitlines() if line.startswith('- 第二卷：'))
    assert '第三章领袖信念/组织依赖另看第二十四问' in volume_row
    heading='## 二十四、组织需要与信念投入，能否证明群体天性求奴役？'
    assert route.count(heading)==1
    section=route.split(heading,1)[1].split('\n## ',1)[0]
    assert '[N28连续26句](02-annotations/sentence-samples/'+STEM+'-reading.md)' in section
    assert '[28页读本](04-visuals/'+STEM+'-reading.pdf)' in section and 'B2C3-P008–013' in section
    assert all(x in route for x in ('序言','第一卷','第二卷','第三卷','LB02','LB13','LB17'))
    assert '02-annotations/01-foundations.md' in route and '02-annotations/02-beliefs-and-institutions.md' in route
    assert '当前入口（N28）' in (B/'04-visuals/README.md').read_text()
    coverage=load(B/'03-comparisons/ENHANCEMENT-COVERAGE.json')
    assert coverage['selected_sentences']==287 and coverage['dossiers']==26 and 'N25' in coverage['snapshot']
    assert coverage['not_full_book_sentence_coverage'] and coverage['not_all_claims_modern_empirical_review'] and len(coverage['rows'])==30
    assert sum(bool(r['direct_sentence_dossiers']) for r in coverage['rows'])==22 and sum(bool(r['modern_source_ids']) for r in coverage['rows'])==9
    result={'status':'pass','local_stage_state':state,'source_html':{'sha256':sha(raw),'encoding':encoding,'direct_visible_paragraph_parser':True},'contexts':contexts,'complete_sentence_boundaries':bounds,'new_sentence_checks':[{'id':u['sentence_id'],'sha256':u['sha256'],'span':u['span_codepoints']} for u in units],'semantic_assessment':'Manual independent assessment in INDEPENDENT-REVIEW.md; seven nonempty fields do not certify substance.','registry':{'old_unique_sentences':320,'new_unique_sentences':26,'total_unique_sentences':346,'dossiers':29,'sets':sets,'source_paragraphs_directly_checked':len(selectedctx),'n12_unfinished_excerpts_excluded':excerpts,'retained_registry_restores_baseline_blob':regblob},'module_graph':{'nodes':10,'edges':11,'json_canvas_dot_svg_nodes_edges_labels_anchors_match':True,'specific_edge_revision_triggers':{e['id']:e['revision_trigger'] for e in G['edges']},'svg_shows_edge_ids_not_full_relations':True},'main_graph':{'nodes':65,'edges':112,'all_thirty_claims_match_annotations_and_prose':True,'all_primary_contexts_match_html':True,'retained_graphs_restore_baseline_blobs':restored},'pdf':{'pages':28,'sha256':sha(pdf.read_bytes()),'all_twenty_six_sentences_and_seven_dimensions_present':True,'visual_inspection_repeated_by_this_script':False},'baseline':{'main_supplied_by_parent_not_remotely_rechecked':a.baseline_main,'tree_reconstructed':tree_digest(baseline),'file_count':518,'intentionally_changed_paths':sorted(changed),'frozen_files':518-len(MUTABLE),'all_frozen_files_unchanged':True,'author_guard_verified_files':len(guard['files']),'validators_did_not_modify_book_tree':True,'files':frozen},'validators_read_only_stdout':validators,'navigation_local_links_and_fragments':routes,'navigation_summary':{'local_links':sum(len(x) for x in routes.values()),'book_two_chapter_three_question_twenty_four':True},'closure_coverage_snapshot':{'basis':'Unchanged N25 snapshot, not current N28 totals','selected_sentences':287,'dossiers':26,'direct_dossier_claims':22,'claims_with_modern_source_ids':9,'not_completion_percentage':True,'current_round_closes_at':'N32'},'render_evidence':visual,'limits':['Independent local source/content/layout review, not external scholarly peer review.','Named historical figures and the Paris omnibus strike were not independently fact-checked.','M04 scope reviewed from the retained evidence card, not a new empirical replication.','Canvas structure checked, not imported or re-exported in a third-party application.','No PR, CI, merge or remote main acceptance performed by this audit; local maximum is 90/100.']}
    if a.artifacts:
        manifest=load(a.artifacts)
        for name,digest in manifest.items(): assert sha((B/name).read_bytes())==digest,name
        result['audited_artifact_manifest']={'files':len(manifest),'all_sha256_match':True}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
