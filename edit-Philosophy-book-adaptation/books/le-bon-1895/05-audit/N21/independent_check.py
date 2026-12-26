"""N21 independent read-only checks; JSON to stdout only.

Run with explicit --book-root, --source-root and --baseline input paths.
These checks do not replace the semantic or pixel-level review. No authoring
command is run, no input tree is changed, and no absolute workspace is assumed.
"""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import argparse, hashlib, json, re, subprocess, sys
import xml.etree.ElementTree as ET
from pypdf import PdfReader

sha = lambda b: hashlib.sha256(b).hexdigest()
blob = lambda b: hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
norm = lambda t: ' '.join(t.split())
squash = lambda t: re.sub(r'\s+', '', t)
read = lambda p: json.loads(p.read_text())
DIMS = {'translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh'}

class VisibleParagraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pending=None; self.paragraphs=[]
    def handle_starttag(self, tag, attrs):
        if tag=='p':
            assert self.pending is None, 'Nested paragraph'
            self.pending=[]
    def handle_endtag(self, tag):
        if tag=='p' and self.pending is not None:
            self.paragraphs.append(norm(''.join(self.pending))); self.pending=None
    def handle_data(self, text):
        if self.pending is not None: self.pending.append(text)

def baseline_tree(entries):
    root={}
    for entry in entries:
        branch=root
        for part in entry['path'].split('/')[:-1]: branch=branch.setdefault(part,{})
        branch[entry['path'].split('/')[-1]]=(entry['mode'],entry['sha'])
    def digest(directory):
        chunks=[]
        for name,value in sorted(directory.items(),key=lambda pair:(pair[0]+('/' if isinstance(pair[1],dict) else '')).encode()):
            mode,h=('40000',digest(value)) if isinstance(value,dict) else value
            chunks.append(mode.encode()+b' '+name.encode()+b'\0'+bytes.fromhex(h))
        payload=b''.join(chunks)
        return hashlib.sha1(b'tree '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
    return digest(root)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--book-root', type=Path, required=True)
    ap.add_argument('--source-root', type=Path, required=True)
    ap.add_argument('--baseline', type=Path, required=True)
    ap.add_argument('--render-audit', type=Path)
    ap.add_argument('--artifacts', type=Path)
    args=ap.parse_args()
    B=args.book_root.resolve(); R=B.parents[1]; S=args.source_root.resolve()
    raw=(S/'primary-fr.html').read_bytes()
    enc=re.search(br'charset\s*=\s*([A-Za-z0-9_-]+)',raw).group(1).decode()
    assert enc.lower()=='iso-8859-1'
    html=VisibleParagraphs(); html.feed(raw.decode(enc))
    paragraphs={p['id']:p['text'] for p in read(S/'paragraphs.json')}
    index={p['id']:p for p in read(B/'01-sources/paragraph-index.json')}
    d=read(B/'02-annotations/sentence-samples/N21-leader-feedback-units.json')
    contexts={p['id']:p for p in d['complete_context_paragraphs']}
    assert list(contexts)==[f'B3C5-P{i:03d}' for i in range(18,24)]
    context_checks=[]
    for ident,p in contexts.items():
        assert p['text']==paragraphs[ident]
        assert sha(p['text'].encode())==p['sha256']==index[ident]['sha256']
        assert html.paragraphs.count(p['text'])==1
        context_checks.append({'anchor':ident,'sha256':p['sha256'],'html_paragraph_index':html.paragraphs.index(p['text'])})
    positions=[p['html_paragraph_index'] for p in context_checks]
    assert positions==list(range(positions[0],positions[0]+6))
    assert len(d['dossiers'])==2
    units=[]
    for ds,anchor,count in zip(d['dossiers'],['B3C5-P019','B3C5-P022'],[4,3]):
        assert ds['id']=='N21-'+anchor
        assert ds['parent_annotation_id']=='LB-29'
        assert ds['related_annotation_ids']==['LB-21']
        assert ds['paragraph_anchors']==[anchor]
        assert ds['paragraph_sha256_by_anchor']=={anchor:contexts[anchor]['sha256']}
        ss=ds['sentences']; assert len(ss)==ds['sentence_count']==count
        assert [u['ordinal_in_paragraph'] for u in ss]==list(range(1,count+1))
        assert ' '.join(u['exact_text_fr'] for u in ss)==paragraphs[anchor]
        cursor=0
        for u in ss:
            text=u['exact_text_fr']; sp=u['span_codepoints']
            assert u['paragraph_anchor']==anchor and sp['start_inclusive']==cursor
            assert text==paragraphs[anchor][sp['start_inclusive']:sp['end_exclusive']]
            assert sha(text.encode())==u['sha256']
            assert u['sentence_id']==f'{anchor}-S{u["ordinal_in_paragraph"]:02d}-{u["sha256"][:12]}'
            assert {k for k in u if k.endswith('_zh')}==DIMS
            assert all(isinstance(u[k],str) and u[k].strip() for k in DIMS)
            assert u['source_id']=='S01'
            cursor=sp['end_exclusive']+1
        assert cursor-1==len(paragraphs[anchor])
        masked=re.sub(r'\[p\.\s*\d+\]','[page]',paragraphs[anchor])
        assert len(re.findall(r'\.(?=\s|$)',masked))==count
        units.extend(ss)
    assert len(units)==7
    assert '[p. 176]' in units[2]['exact_text_fr']
    assert contexts['B3C5-P020']['text'].endswith(':')
    assert 'M. X...' in contexts['B3C5-P021']['text']
    assert d['coverage']=={'new_complete_sentences':7,'previous_complete_sentences':236,'total_selected_complete_sentences':243,'full_book_coverage':False,'separate_selected_paragraph_blocks':2}
    md=(B/'02-annotations/sentence-samples/N21-leader-feedback-reading.md').read_text()
    for u in units:
        assert md.count('## '+u['sentence_id'])==1
        assert '原句：'+u['exact_text_fr'] in md
        for k in DIMS: assert u[k] in md
    for p in contexts.values(): assert f'### {p["id"]}\n{p["text"]}' in md
    assert '公众意见全部错误' not in md
    assert '接受其中的所有错误' in units[-1]['translation_zh']
    assert '不等公众意见的全部内容皆错' in units[-1]['descriptive_to_normative_zh']
    registry=read(B/'02-annotations/sentence-samples/ALL-SAMPLES.json')
    all_units=[]; old_units=[]; set_checks=[]; all_contexts=set(); dossier_count=0; excerpt_count=0
    for entry in registry['sets']:
        path=B/'02-annotations/sentence-samples'/entry['path']
        assert sha(path.read_bytes())==entry['sha256']
        data=read(path); ds=data['dossiers']; ss=[u for g in ds for u in g['sentences']]
        assert len(ds)==entry['dossiers'] and len(ss)==entry['complete_sentences']
        dossier_count+=len(ds); all_units.extend(ss)
        if entry['stage']!='N21': old_units.extend(ss)
        for u in ss:
            a=u['paragraph_anchor']; sp=u['span_codepoints']; t=u['exact_text_fr']
            assert paragraphs[a][sp['start_inclusive']:sp['end_exclusive']]==t
            assert sha(t.encode())==u['sha256']
            assert sha(paragraphs[a].encode())==index[a]['sha256']
            assert paragraphs[a] in html.paragraphs
            all_contexts.add(a)
        if entry['stage']=='N12':
            xs=[x for g in ds for x in g['quoted_excerpt_units']]
            excerpt_count=len(xs)
            assert excerpt_count==entry['quoted_excerpt_segments_not_counted']==3
            assert not {u['sentence_id'] for u in ss}&{x['sentence_id'] for x in xs}
        set_checks.append({'stage':entry['stage'],'sentences':len(ss),'dossiers':len(ds),'file_sha256':sha(path.read_bytes())})
    assert len(old_units)==len({u['sha256'] for u in old_units})==236
    assert not {u['sha256'] for u in old_units}&{u['sha256'] for u in units}
    assert len(all_units)==len({u['sentence_id'] for u in all_units})==len({u['sha256'] for u in all_units})==registry['complete_sentence_count']==243
    assert dossier_count==registry['dossier_count']==22
    assert len(registry['sets'])==18 and not registry['full_book_sentence_coverage']
    graph=read(B/'04-visuals/N21-argument-controls.json')
    canvas=read(B/'04-visuals/N21-argument-controls.canvas')
    nodes={n['id']:n for n in graph['nodes']}; edges={e['id']:(e['source'],e['target']) for e in graph['edges']}
    assert len(nodes)==len(graph['nodes'])==len(canvas['nodes'])==8
    assert len(edges)==len(graph['edges'])==len(canvas['edges'])==9
    assert set(nodes)=={n['id'] for n in canvas['nodes']}
    assert edges=={e['id']:(e['fromNode'],e['toNode']) for e in canvas['edges']}
    assert all(s in nodes and t in nodes for s,t in edges.values())
    for n in canvas['nodes']:
        assert nodes[n['id']]['label'] in n['text']
        assert all(a in n['text'] for a in nodes[n['id']]['anchors'])
        assert n['type']=='text' and n['width']>0 and n['height']>0
    for e in canvas['edges']: assert next(x['relation'] for x in graph['edges'] if x['id']==e['id']) in e['label']
    for obj in graph['nodes']+graph['edges']:
        assert obj['anchors'] and set(obj['anchors'])<=set(contexts)
        assert obj['source_id']=='S01' and obj['revision_trigger']
    assert graph['not_causal_estimates']
    dot=(B/'04-visuals/N21-argument-controls.dot').read_text()
    dot_nodes={i:json.loads('"'+l+'"') for i,l in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$',dot,re.M)}
    dot_edges={i:(s,t) for s,t,i in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$',dot,re.M)}
    assert set(dot_nodes)==set(nodes) and dot_edges==edges
    for ident,label in dot_nodes.items():
        assert nodes[ident]['label'] in label and all(a in label for a in nodes[ident]['anchors'])
    svg=ET.parse(B/'04-visuals/N21-argument-controls.svg'); ns={'s':'http://www.w3.org/2000/svg'}
    svg_nodes={}; svg_edges={}
    for element in svg.findall('.//s:g',ns):
        kind=element.attrib.get('class')
        if kind not in {'node','edge'}: continue
        title=element.find('s:title',ns).text; labels=[x.text for x in element.findall('s:text',ns)]
        if kind=='node': svg_nodes[title]=labels
        else:
            assert len(labels)==1
            svg_edges[labels[0]]=tuple(title.split('->'))
    assert set(svg_nodes)==set(nodes) and svg_edges==edges
    for ident,labels in svg_nodes.items():
        assert nodes[ident]['label'] in labels and all(a in labels for a in nodes[ident]['anchors'])
    mg=read(B/'04-visuals/argument-network-complete.json'); mc=read(B/'04-visuals/claim-workbench.canvas')
    assert len(mg['nodes'])==len(mc['nodes'])==len({n['id'] for n in mg['nodes']})==len({n['id'] for n in mc['nodes']})==58
    assert len(mg['edges'])==len(mc['edges'])==105
    assert {n['id'] for n in mg['nodes']}=={n['id'] for n in mc['nodes']}
    assert Counter((e['source'],e['target']) for e in mg['edges'])==Counter((e['fromNode'],e['toNode']) for e in mc['edges'])
    anns={x['id']:x for x in read(B/'02-annotations/annotations.json')}
    assert set(anns)=={f'LB-{i:02d}' for i in range(1,31)}
    gn={n['id']:n for n in mg['nodes'] if n['kind']=='annotation'}
    cn={n['id']:n for n in mc['nodes'] if n['id'].startswith('LB-')}
    assert set(gn)==set(cn)==set(anns)
    for ident,a in anns.items():
        assert gn[ident]['label']==a['title'] and gn[ident]['anchors']==a['anchors'] and gn[ident]['verdict']==a['verdict']
        assert a['title'] in cn[ident]['text'] and a['verdict'] in cn[ident]['text']
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}',cn[ident]['text'])==a['anchors']
        for p in a['primary_context']:
            assert p['text']==paragraphs[p['id']]
            assert sha(p['text'].encode())==p['sha256']==index[p['id']]['sha256']
            assert p['text'] in html.paragraphs
    pdf=B/'04-visuals/N21-leader-feedback-reading.pdf'; pages=PdfReader(pdf).pages
    assert len(pages)==9
    for page,u in zip(pages[1:8],units):
        t=page.extract_text(); assert u['sentence_id'] in t and squash(u['exact_text_fr']) in squash(t)
        for k in DIMS: assert squash(u[k]) in squash(t),(u['sentence_id'],k)
    assert '243' in pages[0].extract_text() and '22组' in pages[0].extract_text()
    render_verified=False; render_evidence=None
    if args.render_audit:
        rm=read(args.render_audit/'RENDER-MANIFEST.json')
        assert rm['pdf_sha256']==sha(pdf.read_bytes()) and rm['rendered_pages']==9
        assert len(rm['page_image_sha256'])==9
        for name,h in rm['page_image_sha256'].items(): assert sha((args.render_audit/name).read_bytes())==h
        sm=read(args.render_audit/'SVG-RENDER.json')
        assert sm['svg_sha256']==sha((B/'04-visuals/N21-argument-controls.svg').read_bytes())
        assert sm['png_sha256']==sha((args.render_audit/'N21-argument-controls.png').read_bytes())
        render_verified=True
        render_evidence={'pdf_pages':rm,'svg':sm}
    baseline=read(args.baseline); base_map={x['path']:x['sha'] for x in baseline}
    assert len(base_map)==len(baseline)==388
    assert baseline_tree(baseline)=='5df425233c0975e21fbe9445694bae65124824fa'
    mutable={'README.md'}|{'books/le-bon-1895/'+p for p in ['READING-ROUTE.md','00-control/ACCEPTANCE-LOG.md','00-control/HANDOFF.md','00-control/TODO.md','tools/validate.py','04-visuals/claim-workbench.canvas','04-visuals/argument-network-complete.json','04-visuals/README.md','02-annotations/sentence-samples/ALL-SAMPLES.json','02-annotations/sentence-samples/ALL-SAMPLES.md']}
    base_checks=[]; changed=[]
    for x in baseline:
        p=R/x['path']; assert p.is_file(),x['path']
        actual=blob(p.read_bytes()); same=actual==x['sha']
        if not same: changed.append(x['path'])
        if x['path'] not in mutable: assert same,('Unexpected baseline mutation',x['path'])
        base_checks.append({'path':x['path'],'expected_git_blob':x['sha'],'actual_git_blob':actual,'unchanged':same,'frozen':x['path'] not in mutable})
    assert set(changed)==mutable
    historical=[x for x in base_checks if '/05-audit/' in x['path'] or x['path'].endswith('.pdf') or ('/sentence-samples/' in x['path'] and Path(x['path']).name not in {'ALL-SAMPLES.json','ALL-SAMPLES.md'})]
    assert all(x['unchanged'] for x in historical)
    guard=read(B/'05-audit/N21/HISTORICAL-GUARD.json')
    assert guard['baseline_main']=='772a0bea25271145e1e1fdb0f0666c7e41d30a9c'
    assert guard['checked']==len(guard['files'])==172 and guard['all_equal']
    for path,v in guard['files'].items(): assert base_map[path]==v['expected_git_blob']==v['actual_git_blob']==blob((R/path).read_bytes())
    validators={}; before={str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    for filename in ['validate.py','validate_n20.py','validate_n21.py']:
        proc=subprocess.run([sys.executable,str(B/'tools'/filename)],check=True,capture_output=True,text=True)
        validators[filename]=json.loads(proc.stdout)
    after={str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    assert before==after, 'Validator wrote to book tree'
    assert validators['validate.py']==read(B/'05-audit/N21/INTEGRITY.json')
    assert validators['validate_n21.py']==read(B/'05-audit/N21/SENTENCE-INTEGRITY.json')
    for filename in ['render_leader_feedback_reader.py','validate_n21.py']:
        script=(B/'tools'/filename).read_text()
        assert '/workspace/' not in script and '/home/agent/' not in script
    results={'status':'pass','source_html':{'sha256':sha(raw),'encoding':enc,'direct_visible_paragraph_parser':True},'contexts':context_checks,'new_sentences':7,'separate_selected_paragraph_blocks':2,'paragraph_sentence_counts':{'B3C5-P019':4,'B3C5-P022':3},'auxiliary_colon_and_anonymous_quotation_not_counted':True,'new_sentence_checks':[{'id':u['sentence_id'],'sha256':u['sha256'],'span':u['span_codepoints']} for u in units],'registry':{'old_unique_sentences':236,'new_unique_sentences':7,'total_unique_sentences':243,'dossiers':22,'sets':set_checks,'source_paragraphs_directly_checked':len(all_contexts),'n12_unfinished_excerpts_excluded':excerpt_count},'module_graph':{'nodes':len(nodes),'edges':len(edges),'json_canvas_dot_svg_ids_endpoints_labels_anchors_match':True,'edge_ids_not_full_relation_text_in_dot_svg':True},'main_graph':{'nodes':len(mg['nodes']),'edges':len(mg['edges']),'json_canvas_endpoints_multiplicity_match':True,'all_thirty_current_claims_match':True,'all_thirty_primary_contexts_checked_against_html':True},'pdf':{'pages':len(pages),'sha256':sha(pdf.read_bytes()),'all_seven_original_sentences_and_seven_dimensions_present':True,'fresh_render_manifest_matches':render_verified},'baseline':{'file_count':len(baseline),'baseline_main':guard['baseline_main'],'baseline_tree_reconstructed':baseline_tree(baseline),'intentionally_changed_paths':sorted(changed),'frozen_files':len(baseline)-len(mutable),'historical_audits_pdf_sentence_files':len(historical),'all_frozen_files_unchanged':True,'annotations_blob_unchanged':blob((B/'02-annotations/annotations.json').read_bytes()),'author_guard_verified_files':len(guard['files']),'entire_book_tree_unchanged_by_validators':True,'files':base_checks},'validators_read_only_stdout':validators}
    visual_intro=(B/'04-visuals/README.md').read_text().split('## 首批可视化')[0]
    assert '当前入口（N21）' in visual_intro and '58节点/105边' in visual_intro
    assert 'N21-argument-controls.svg' in visual_intro and 'N21-leader-feedback-reading.pdf' in visual_intro
    assert '上一阶段原注25' not in visual_intro
    todo=(B/'00-control/TODO.md').read_text()
    row=next(line for line in todo.splitlines() if line.startswith('|N21 '))
    assert '90' in row and '待合并' in row and '100' not in row
    assert '90' in (B/'00-control/HANDOFF.md').read_text()
    assert '本地90' in (B/'00-control/ACCEPTANCE-LOG.md').read_text()
    if args.artifacts:
        artifacts=read(args.artifacts)
        assert all(sha((B/p).read_bytes())==h for p,h in artifacts.items())
        results['audited_artifact_manifest']={'files':len(artifacts),'all_sha256_match':True}
    results['render_evidence']=render_evidence
    results['limitations']=['Independent local audit, not external scholarly peer review','No 1895 printed-scan collation or fresh modern/historical empirical verification','Canvas structure only, not application import validation','No new PR, CI success, merge, or remote main-tree acceptance claimed']
    print(json.dumps(results,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
