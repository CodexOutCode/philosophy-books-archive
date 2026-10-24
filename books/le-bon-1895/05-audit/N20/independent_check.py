"""N20 independent read-only mechanical checks. Writes JSON to stdout only.

Semantic and pixel-level judgments are separately recorded in INDEPENDENT-REVIEW.md.
Run from any directory. All source and artifact inputs are read-only.
"""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
from pypdf import PdfReader
import argparse, hashlib, json, re, subprocess, sys
import xml.etree.ElementTree as ET

B=Path('/workspace/shared/lebon_project/repo/books/le-bon-1895')
R=B.parents[1]
S=Path('/workspace/shared/lebon_project')
sha=lambda x:hashlib.sha256(x).hexdigest()
blob=lambda x:hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
norm=lambda x:' '.join(x.split())
squash=lambda x:re.sub(r'\s+','',x)
read=lambda p:json.loads(p.read_text())

class VisibleParagraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pending=None
        self.paragraphs=[]
    def handle_starttag(self,tag,attrs):
        if tag=='p':
            assert self.pending is None, 'Malformed nested paragraph'
            self.pending=[]
    def handle_endtag(self,tag):
        if tag=='p' and self.pending is not None:
            self.paragraphs.append(norm(''.join(self.pending)))
            self.pending=None
    def handle_data(self,text):
        if self.pending is not None:self.pending.append(text)


def main():
    global B, R, S
    ap=argparse.ArgumentParser()
    ap.add_argument('--book-root',type=Path,default=B)
    ap.add_argument('--source-root',type=Path,default=S)
    ap.add_argument('--render-audit',type=Path)
    ap.add_argument('--baseline',type=Path,required=True)
    ap.add_argument('--artifacts',type=Path)
    args=ap.parse_args()
    B=args.book_root.resolve();R=B.parents[1];S=args.source_root.resolve()
    source_bytes=(S/'primary-fr.html').read_bytes()
    encoding=re.search(br'charset\s*=\s*([A-Za-z0-9_-]+)',source_bytes).group(1).decode()
    html=VisibleParagraphs();html.feed(source_bytes.decode(encoding))
    paragraphs={x['id']:x['text'] for x in read(S/'paragraphs.json')}
    index={x['id']:x for x in read(B/'01-sources/paragraph-index.json')}
    d=read(B/'02-annotations/sentence-samples/N20-technical-institutions-units.json')
    contexts={x['id']:x for x in d['complete_context_paragraphs']}
    assert list(contexts)==[f'B3C5-P{i:03d}' for i in [41,47,48,49,50]]
    context_checks=[]
    for ident,p in contexts.items():
        assert p['text']==paragraphs[ident]
        assert p['sha256']==sha(p['text'].encode())==index[ident]['sha256']
        assert html.paragraphs.count(p['text'])==1
        context_checks.append({'anchor':ident,'sha256':p['sha256'],'html_paragraph_index':html.paragraphs.index(p['text'])})
    assert [c['html_paragraph_index'] for c in context_checks[1:]]==list(range(context_checks[1]['html_paragraph_index'],context_checks[1]['html_paragraph_index']+4))
    dossier=d['dossiers'][0]
    assert len(d['dossiers'])==1 and dossier['parent_annotation_id']=='LB-29'
    assert dossier['related_annotation_ids']==['LB-06','LB-21']
    assert dossier['paragraph_anchors']==['B3C5-P048','B3C5-P049']
    assert dossier['paragraph_sha256_by_anchor']=={a:contexts[a]['sha256'] for a in dossier['paragraph_anchors']}
    units=dossier['sentences']
    dimensions={'translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh'}
    assert len(units)==dossier['sentence_count']==12
    for u in units:
        span=u['span_codepoints'];text=u['exact_text_fr'];anchor=u['paragraph_anchor']
        assert text==paragraphs[anchor][span['start_inclusive']:span['end_exclusive']]
        assert sha(text.encode())==u['sha256']
        assert u['sentence_id']==f'{anchor}-S{u["ordinal_in_paragraph"]:02d}-{u["sha256"][:12]}'
        assert {k for k in u if k.endswith('_zh')}==dimensions
        assert all(isinstance(u[k],str) and u[k].strip() for k in dimensions)
    for anchor,count in [('B3C5-P048',10),('B3C5-P049',2)]:
        ss=[u for u in units if u['paragraph_anchor']==anchor]
        assert len(ss)==count
        assert [u['ordinal_in_paragraph'] for u in ss]==list(range(1,count+1))
        assert ' '.join(u['exact_text_fr'] for u in ss)==paragraphs[anchor]
        cursor=0
        for u in ss:
            assert u['span_codepoints']['start_inclusive']==cursor
            cursor=u['span_codepoints']['end_exclusive']+1
        assert cursor-1==len(paragraphs[anchor])
        masked=re.sub(r'\[p\.\s*\d+\]','[page]',paragraphs[anchor])
        assert len(re.findall(r'\.(?=\s|$)',masked))==count
    assert units[8]['exact_text_fr']=='[p. 184] Le spécialiste est alors un meneur momentané.'
    assert units[8]['ordinal_in_paragraph']==9 and units[9]['ordinal_in_paragraph']==10
    assert units[10]['referents_zh'].startswith('leur指议会')
    md=(B/'02-annotations/sentence-samples/N20-technical-institutions-reading.md').read_text()
    for u in units:
        assert md.count('## '+u['sentence_id'])==1
        assert '原句：'+u['exact_text_fr'] in md
        for key in dimensions:assert u[key] in md
    for p in contexts.values():assert f'### {p["id"]}\n{p["text"]}' in md
    registry=read(B/'02-annotations/sentence-samples/ALL-SAMPLES.json')
    all_units=[];set_checks=[];all_contexts=set();all_dossiers=0;old_units=[];n12_excerpts=[]
    for entry in registry['sets']:
        p=B/'02-annotations/sentence-samples'/entry['path']
        assert sha(p.read_bytes())==entry['sha256']
        data=read(p);ds=data['dossiers'];ss=[u for g in ds for u in g['sentences']]
        assert len(ds)==entry['dossiers'] and len(ss)==entry['complete_sentences']
        all_dossiers+=len(ds);all_units.extend(ss)
        if entry['stage']!='N20':old_units.extend(ss)
        for u in ss:
            anchor=u['paragraph_anchor'];span=u['span_codepoints'];text=u['exact_text_fr']
            assert text==paragraphs[anchor][span['start_inclusive']:span['end_exclusive']]
            assert sha(text.encode())==u['sha256']
            assert sha(paragraphs[anchor].encode())==index[anchor]['sha256']
            assert paragraphs[anchor] in html.paragraphs
            all_contexts.add(anchor)
        if entry['stage']=='N12':
            n12_excerpts=[u for g in ds for u in g['quoted_excerpt_units']]
            assert len(n12_excerpts)==entry['quoted_excerpt_segments_not_counted']==3
            assert not {u['sentence_id'] for u in n12_excerpts}&{u['sentence_id'] for u in ss}
        set_checks.append({'stage':entry['stage'],'sentences':len(ss),'dossiers':len(ds),'file_sha256':sha(p.read_bytes())})
    assert len(old_units)==len({u['sha256'] for u in old_units})==224
    assert not {u['sha256'] for u in old_units}&{u['sha256'] for u in units}
    assert len(all_units)==len({u['sentence_id'] for u in all_units})==len({u['sha256'] for u in all_units})==registry['complete_sentence_count']==236
    assert all_dossiers==registry['dossier_count']==20
    assert not registry['full_book_sentence_coverage']
    assert d['coverage']=={'new_complete_sentences':12,'previous_complete_sentences':224,'total_selected_complete_sentences':236,'full_book_coverage':False}
    results={'status':'pass','source_html':{'sha256':sha(source_bytes),'encoding':encoding,'direct_visible_paragraph_parser':True},'contexts':context_checks,'new_sentences':12,'paragraph_sentence_counts':{'B3C5-P048':10,'B3C5-P049':2},'page184_specialist_sentence_independent':True,'new_sentence_checks':[{'id':u['sentence_id'],'sha256':u['sha256'],'span':u['span_codepoints']} for u in units],'registry':{'old_unique_sentences':224,'new_unique_sentences':12,'total_unique_sentences':236,'dossiers':20,'source_paragraphs_directly_checked':len(all_contexts),'n12_unfinished_excerpts_excluded':len(n12_excerpts),'sets':set_checks}}
    graph=read(B/'04-visuals/N20-argument-controls.json')
    canvas=read(B/'04-visuals/N20-argument-controls.canvas')
    nodes={n['id']:n for n in graph['nodes']}
    edges={e['id']:(e['source'],e['target']) for e in graph['edges']}
    assert len(nodes)==len(graph['nodes'])==len(canvas['nodes'])==10
    assert len(edges)==len(graph['edges'])==len(canvas['edges'])==11
    assert set(nodes)=={n['id'] for n in canvas['nodes']}
    assert edges=={e['id']:(e['fromNode'],e['toNode']) for e in canvas['edges']}
    for n in canvas['nodes']:
        assert nodes[n['id']]['label'] in n['text']
        assert all(a in n['text'] for a in nodes[n['id']]['anchors'])
        assert n['type']=='text' and n['width']>0 and n['height']>0
    for e in canvas['edges']:
        assert next(g['relation'] for g in graph['edges'] if g['id']==e['id']) in e['label']
    for obj in graph['nodes']+graph['edges']:
        assert obj['anchors'] and set(obj['anchors'])<=set(contexts)
        assert obj['source_id']=='S01' and obj['revision_trigger']
    assert graph['not_causal_estimates']
    dot=(B/'04-visuals/N20-argument-controls.dot').read_text()
    dot_nodes={i:json.loads('"'+l+'"') for i,l in re.findall(r'^"([^"]+)" \[label="((?:\\.|[^"\\])*)"\];$',dot,re.M)}
    dot_edges={i:(s,t) for s,t,i in re.findall(r'^"([^"]+)" -> "([^"]+)" \[label="([^"]+)"\];$',dot,re.M)}
    assert set(dot_nodes)==set(nodes) and dot_edges==edges
    for ident,label in dot_nodes.items():
        assert nodes[ident]['label'] in label
        assert all(a in label for a in nodes[ident]['anchors'])
    svg=ET.parse(B/'04-visuals/N20-argument-controls.svg');ns={'s':'http://www.w3.org/2000/svg'}
    svg_nodes={};svg_edges={}
    for element in svg.findall('.//s:g',ns):
        kind=element.attrib.get('class')
        if kind not in {'node','edge'}:continue
        title=element.find('s:title',ns).text
        labels=[x.text for x in element.findall('s:text',ns)]
        if kind=='node':svg_nodes[title]=labels
        else:
            assert len(labels)==1
            svg_edges[labels[0]]=tuple(title.split('->'))
    assert set(svg_nodes)==set(nodes) and svg_edges==edges
    for ident,labels in svg_nodes.items():
        assert nodes[ident]['label'] in labels
        assert all(a in labels for a in nodes[ident]['anchors'])
    main_graph=read(B/'04-visuals/argument-network-complete.json')
    main_canvas=read(B/'04-visuals/claim-workbench.canvas')
    assert len(main_graph['nodes'])==len(main_canvas['nodes'])==57
    assert len(main_graph['edges'])==len(main_canvas['edges'])==104
    assert len({n['id'] for n in main_graph['nodes']})==len({n['id'] for n in main_canvas['nodes']})==57
    assert {n['id'] for n in main_graph['nodes']}=={n['id'] for n in main_canvas['nodes']}
    assert Counter((e['source'],e['target']) for e in main_graph['edges'])==Counter((e['fromNode'],e['toNode']) for e in main_canvas['edges'])
    for e in main_graph['edges']:
        if 'id' in e:
            matches=[c for c in main_canvas['edges'] if c['id']==e['id']]
            assert len(matches)==1 and (matches[0]['fromNode'],matches[0]['toNode'])==(e['source'],e['target'])
    assert [e for e in main_graph['edges'] if e.get('id')=='E-N20-LB29'][0]['target']=='LB-29'
    anns={x['id']:x for x in read(B/'02-annotations/annotations.json')}
    assert set(anns)=={f'LB-{i:02d}' for i in range(1,31)}
    mg={n['id']:n for n in main_graph['nodes'] if n['kind']=='annotation'}
    mc={n['id']:n for n in main_canvas['nodes'] if n['id'].startswith('LB-')}
    assert set(mg)==set(mc)==set(anns)
    for ident,a in anns.items():
        assert mg[ident]['label']==a['title'] and mg[ident]['anchors']==a['anchors'] and mg[ident]['verdict']==a['verdict']
        assert a['title'] in mc[ident]['text'] and a['verdict'] in mc[ident]['text']
        assert re.findall(r'(?:B\dC\d|PREF|INTRO)-P\d{3}',mc[ident]['text'])==a['anchors']
        for p in a['primary_context']:
            assert p['text']==paragraphs[p['id']]
            assert sha(p['text'].encode())==p['sha256']==index[p['id']]['sha256']
            assert p['text'] in html.paragraphs
    pdf=B/'04-visuals/N20-technical-institutions-reading.pdf'
    pages=PdfReader(pdf).pages
    assert len(pages)==14
    for page,u in zip(pages[1:13],units):
        text=page.extract_text()
        assert u['sentence_id'] in text
        assert squash(u['exact_text_fr']) in squash(text)
        for k in dimensions:assert squash(u[k]) in squash(text),(u['sentence_id'],k)
    assert '236' in pages[0].extract_text() and '20组' in pages[0].extract_text()
    tail=pages[13].extract_text()
    assert 'LB29与LB06' in tail and '236' in tail and '20组' in tail
    assert '独审非外部专家同行评审' in tail
    if args.render_audit:
        render_manifest=read(args.render_audit/'RENDER-MANIFEST.json')
        assert sha(pdf.read_bytes())==render_manifest['pdf_sha256']
        assert render_manifest['rendered_pages']==14
        for name,h in render_manifest['page_image_sha256'].items():
            assert sha((args.render_audit/name).read_bytes())==h
        svg_manifest=read(args.render_audit/'SVG-RENDER.json')
        assert svg_manifest['svg_sha256']==sha((B/'04-visuals/N20-argument-controls.svg').read_bytes())
        assert svg_manifest['png_sha256']==sha((args.render_audit/'N20-argument-controls.png').read_bytes())
    baseline=read(args.baseline)
    assert len(baseline)==369 and len({x['path'] for x in baseline})==369
    base_map={x['path']:x['sha'] for x in baseline}
    mutable={'README.md'}|{'books/le-bon-1895/'+p for p in ['READING-ROUTE.md','00-control/ACCEPTANCE-LOG.md','00-control/HANDOFF.md','00-control/TODO.md','tools/validate.py','04-visuals/claim-workbench.canvas','04-visuals/argument-network-complete.json','04-visuals/README.md','02-annotations/sentence-samples/ALL-SAMPLES.json','02-annotations/sentence-samples/ALL-SAMPLES.md']}
    baseline_checks=[];changed=[]
    for x in baseline:
        path=R/x['path'];assert path.is_file(),x['path']
        actual=blob(path.read_bytes());same=actual==x['sha']
        if not same:changed.append(x['path'])
        if x['path'] not in mutable:assert same,('Unexpected baseline mutation',x['path'])
        baseline_checks.append({'path':x['path'],'expected_git_blob':x['sha'],'actual_git_blob':actual,'unchanged':same,'frozen':x['path'] not in mutable})
    assert set(changed)==mutable
    assert blob((B/'02-annotations/annotations.json').read_bytes())==base_map['books/le-bon-1895/02-annotations/annotations.json']=='b4ed716df513054d629d26f408fd8f478b72ea9b'
    historical=[x for x in baseline_checks if '/05-audit/' in x['path'] or x['path'].endswith('.pdf') or ('/sentence-samples/' in x['path'] and Path(x['path']).name not in {'ALL-SAMPLES.json','ALL-SAMPLES.md'})]
    assert all(x['unchanged'] for x in historical)
    author_guard=read(B/'05-audit/N20/HISTORICAL-GUARD.json')
    assert author_guard['baseline_main']=='bdc2605881833c9bd8591eaa7ba4ccdf9d1db526'
    assert author_guard['checked']==len(author_guard['files'])==162 and author_guard['all_equal']
    for path,val in author_guard['files'].items():
        assert base_map[path]==val['expected_git_blob']==val['actual_git_blob']==blob((R/path).read_bytes())
    validators={}
    before={str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    for filename in ['validate.py','validate_n19.py','validate_n20.py']:
        proc=subprocess.run([sys.executable,str(B/'tools'/filename)],check=True,capture_output=True,text=True)
        validators[filename]=json.loads(proc.stdout)
    after={str(p.relative_to(B)):sha(p.read_bytes()) for p in B.rglob('*') if p.is_file()}
    assert before==after,'Validator wrote to the book tree'
    assert validators['validate.py']==read(B/'05-audit/N20/INTEGRITY.json')
    assert validators['validate_n20.py']==read(B/'05-audit/N20/SENTENCE-INTEGRITY.json')
    visual_intro=(B/'04-visuals/README.md').read_text().split('## 首批可视化')[0]
    assert '当前入口（N20）' in visual_intro and '57节点/104边' in visual_intro
    assert 'N20-argument-controls.svg' in visual_intro and 'N20-technical-institutions-reading.pdf' in visual_intro
    todo=(B/'00-control/TODO.md').read_text()
    row=next(line for line in todo.splitlines() if line.startswith('|N20 '))
    assert '90' in row and '待合并' in row and '100' not in row
    handoff=(B/'00-control/HANDOFF.md').read_text()
    assert '90' in handoff and 'Draft PR' in handoff
    assert '本地90' in (B/'00-control/ACCEPTANCE-LOG.md').read_text()
    results.update({'module_graph':{'nodes':10,'edges':11,'json_canvas_dot_svg_ids_endpoints_labels_anchors_match':True,'edge_ids_not_full_relation_text_in_dot_svg':True},'main_graph':{'nodes':57,'edges':104,'json_canvas_endpoints_multiplicity_match':True,'all_thirty_current_claims_match':True,'all_thirty_primary_contexts_checked_against_html':True},'pdf':{'pages':14,'sha256':sha(pdf.read_bytes()),'all_twelve_original_sentences_and_seven_dimensions_present':True,'fresh_render_manifest_matches':True if args.render_audit else None},'baseline':{'files':369,'intentionally_changed_paths':sorted(changed),'frozen_files':369-len(mutable),'historical_audits_pdf_sentence_files':len(historical),'all_frozen_files_unchanged':True,'annotations_blob_unchanged':blob((B/'02-annotations/annotations.json').read_bytes()),'author_guard_verified_files':162,'entire_book_tree_unchanged_by_validators':True,'files':baseline_checks},'validators_read_only_stdout':validators})
    if args.artifacts:
        artifacts=read(args.artifacts)
        assert all(sha((B/p).read_bytes())==h for p,h in artifacts.items())
        results['audited_artifact_manifest']={'files':len(artifacts),'all_sha256_match':True}
    results['limitations']=['Independent local audit, not external scholarly peer review','No 1895 printed-scan collation or fresh modern/historical empirical verification','Canvas structure only, not application import validation','No new PR, CI success, merge, or remote main-tree acceptance claimed']
    print(json.dumps(results,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
