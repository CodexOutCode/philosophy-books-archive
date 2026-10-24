#!/usr/bin/env python3
"""Independent read-only N32 audit, adapted from the N31 mechanical skeleton; independently expanded for three noncontiguous groups, M. abbreviation, all 30 current projections, and reversible Markdown correction. All file inputs must be supplied explicitly.
Prints JSON to stdout only; neither edits the repository nor generates render images.
A render cache is optional and can establish artifact identity, not human inspection.
"""
import argparse, hashlib, json, re, subprocess
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

FIELDS = ['translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh']
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def js(p): return json.loads(Path(p).read_text())
def norm(s): return re.sub(r'\s+','',s)
def encoded(j): return json.dumps(j,ensure_ascii=False,indent=2).encode()
class ParagraphParser(HTMLParser):
    def __init__(self): super().__init__();self.open=False;self.buf=[];self.paragraphs=[]
    def handle_starttag(self,tag,attrs):
        if tag=='p':self.open=True;self.buf=[]
    def handle_data(self,data):
        if self.open:self.buf.append(data)
    def handle_endtag(self,tag):
        if tag=='p' and self.open:
            self.paragraphs.append(' '.join(''.join(self.buf).split()));self.open=False

def split_sentences(text, allow_colon_intro=False):
    """Independent punctuation scan. Page markers/abbreviations are not boundaries.
    A closing French quotation mark remains attached to the preceding full stop.
    Only an explicitly authorized paragraph-final introductory colon is a unit.
    """
    spans=[];start=0;brackets=0;i=0
    while i<len(text):
        c=text[i]
        if c=='[':brackets+=1
        elif c==']':brackets-=1
        elif c in '.?!' and brackets==0 and not (c=='.' and re.search(r'\bM\.$',text[:i+1])):
            end=i+1
            while end<len(text) and text[end] in '»”"':end+=1
            if end==len(text) or text[end].isspace():
                spans.append((start,end,text[start:end]));start=end
                while start<len(text) and text[start].isspace():start+=1
                i=start;continue
        i+=1
    if start<len(text):
        if allow_colon_intro and text.endswith(':'):
            spans.append((start,len(text),text[start:]))
        else:raise ValueError('Unclosed sentence tail: '+text[start:])
    return spans

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for x in ['repo-root','source-html','source-encoding','expected-source-sha256','paragraphs','baseline','baseline-commit','baseline-tree','units','reading','registry','main-graph','main-canvas','module-json','module-canvas','module-dot','module-svg','pdf','stage','historical-guard']:
        p.add_argument('--'+x,required=True)
    for x in ['expected-base-files','expected-new-sentences','expected-previous-sentences','expected-total-sentences','expected-dossiers','expected-sets','expected-contexts','expected-pdf-pages']:
        p.add_argument('--'+x,type=int,required=True)
    for x in ['selected-anchor','context-anchor','allow-change','control','navigation','related-reading']:
        p.add_argument('--'+x,action='append',required=True)
    p.add_argument('--selected-group',action='append',required=True,help='Comma-separated selected anchors; internal adjacency is checked independently per group')
    p.add_argument('--coverage-json',required=True)
    p.add_argument('--coverage-md',required=True)
    p.add_argument('--coverage-svg',required=True)
    p.add_argument('--projection-correction',required=True)
    p.add_argument('--expected-module-nodes',type=int,required=True)
    p.add_argument('--expected-module-edges',type=int,required=True)
    p.add_argument('--expected-main-nodes',type=int,required=True)
    p.add_argument('--expected-main-edges',type=int,required=True)
    p.add_argument('--expected-guard-count',type=int,required=True)
    p.add_argument('--nominal-unit-id',action='append',default=[],help='Explicit sentence ID independently judged a period-ended nominal statement')
    p.add_argument('--expected-main-new-edges',type=int,required=True)
    p.add_argument('--revision-json',help='Explicit substantive before/after revision record, validated and inversely applied when restoring baseline')
    p.add_argument('--annotations',help='Current master annotation JSON for substantive revision verification')
    p.add_argument('--annotation-reading',help='Current Markdown projection for substantive revision verification')
    p.add_argument('--colon-intro-anchor',action='append',default=[],help='Paragraph allowing a complete paragraph-final introductory colon unit, established by human source reading')
    p.add_argument('--require-local-acceptance',action='store_true',help='Require current stage control records to state local 90 and pending remote completion')
    p.add_argument('--render-cache',help='Existing JSON cache of human visual review, read only; absent => null visual status')
    a=p.parse_args();root=Path(a.repo_root).resolve();issues=[];warnings=[];inputs={}
    def check(ok,desc):
        if not ok:issues.append(desc)
        return bool(ok)
    for k,v in vars(a).items():
        if k in ['source_html','paragraphs','baseline','units','reading','registry','main_graph','main_canvas','module_json','module_canvas','module_dot','module_svg','pdf','render_cache','historical_guard','control','navigation','related_reading','revision_json','annotations','annotation_reading','coverage_json','coverage_md','coverage_svg','projection_correction'] and v:
            for item in v if isinstance(v,list) else [v]:
                f=Path(item);inputs[str(f)]={'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())}
    source=Path(a.source_html).read_bytes();check(sha(source)==a.expected_source_sha256,'Source HTML SHA mismatch')
    hp=ParagraphParser();hp.feed(source.decode(a.source_encoding));paragraphs={x['id']:x['text'] for x in js(a.paragraphs)}
    u=js(a.units);sentences=[s for d in u['dossiers'] for s in d['sentences']];contexts=[];readtext=Path(a.reading).read_text()
    for c in u['complete_context_paragraphs']:
        t=c['text'];count=hp.paragraphs.count(t)
        check(count==1,f"Context {c['id']} occurs {count} times in primary HTML")
        check(paragraphs.get(c['id'])==t,f"Paragraph-library mismatch {c['id']}")
        check(sha(t.encode())==c['sha256'],f"Context hash mismatch {c['id']}")
        check(t in readtext,f"Complete context absent from reading MD {c['id']}")
        contexts.append({'anchor':c['id'],'sha256':sha(t.encode()),'html_paragraph_index':hp.paragraphs.index(t) if count else None,'html_matches':count})
    check(len(contexts)==a.expected_contexts,'Unexpected complete context count')
    check([c['anchor'] for c in contexts]==a.context_anchor,'Complete context anchor sequence differs from explicit scope')
    anchors=[x for d in u['dossiers'] for x in d['paragraph_anchors']]
    check(anchors==a.selected_anchor,'Selected paragraph sequence differs from explicit audit scope')
    selected_html_indices=[hp.paragraphs.index(paragraphs[k]) for k in a.selected_anchor]
    groups=[x.split(',') for x in a.selected_group]
    check([x for g in groups for x in g]==a.selected_anchor,'Selected group scope differs')
    group_results=[]
    for g in groups:
        indexes=[hp.paragraphs.index(paragraphs[k]) for k in g]
        adjacent=all(y==x+1 for x,y in zip(indexes,indexes[1:]))
        check(adjacent,'Selected group not internally contiguous '+str(g))
        group_results.append({'anchors':g,'html_indexes':indexes,'internally_contiguous':adjacent})
    sentence_results=[]
    for anchor in a.selected_anchor:
        independent=split_sentences(paragraphs[anchor],anchor in a.colon_intro_anchor);actual=[s for s in sentences if s['paragraph_anchor']==anchor]
        check(len(actual)==len(independent),f'Sentence count mismatch {anchor}')
        check(' '.join(s['exact_text_fr'] for s in actual)==paragraphs[anchor],f'Paragraph reconstruction mismatch {anchor}')
        for n,((start,end,text),s) in enumerate(zip(independent,actual),1):
            h=sha(text.encode());sid=f'{anchor}-S{n:02d}-{h[:12]}'
            unit_type=('nominal_statement_ending_period' if sid in a.nominal_unit_id else 'complete_introductory_sentence_ending_colon' if text.endswith(':') else 'complete_sentence')
            if sid in a.nominal_unit_id:check(text.endswith('.'),'Nominal unit does not end with a period '+sid)
            check(s.get('unit_type')==unit_type,f'Unit type mismatch {sid}')
            check(s['sentence_id']==sid and s['sha256']==h,f'Sentence identity mismatch {sid}')
            check(s['ordinal_in_paragraph']==n and s['span_codepoints']=={'start_inclusive':start,'end_exclusive':end},f'Span/ordinal mismatch {sid}')
            check(s['exact_text_fr']==text,f'Source sentence mismatch {sid}')
            for field in FIELDS:
                check(isinstance(s.get(field),str) and bool(s[field].strip()),f'Missing/empty analytical field {sid} {field}')
                check(s.get(field,'') in readtext,f'JSON/MD mismatch {sid} {field}')
            sentence_results.append({'sentence_id':sid,'anchor':anchor,'span':[start,end],'sha256':h,'dimensions_present':7,'unit_type':unit_type})
        for d in u['dossiers']:
            if anchor in d['paragraph_anchors']:check(d['paragraph_sha256_by_anchor'][anchor]==sha(paragraphs[anchor].encode()),f'Dossier paragraph hash mismatch {anchor}')
    check(len(sentences)==a.expected_new_sentences,'Unexpected new sentence total')
    check(set(a.nominal_unit_id)<=set(s['sentence_id'] for s in sentences),'Explicit nominal unit ID is not present')
    if a.nominal_unit_id:
        check(u['coverage'].get('unit_counts')==dict(Counter(s['unit_type'] for s in sentences)),'Explicit unit-type coverage differs from actual counts')
        check(bool(u['coverage'].get('legacy_count_field_note')),'Mixed unit types lack legacy count-field explanation')
    check(len({s['sentence_id'] for s in sentences})==len(sentences),'Duplicate sentence IDs')
    check(u['coverage']['new_complete_sentences']==a.expected_new_sentences and u['coverage']['previous_complete_sentences']==a.expected_previous_sentences and u['coverage']['total_selected_complete_sentences']==a.expected_total_sentences,'Coverage arithmetic mismatch')
    check(u['coverage']['full_book_coverage'] is False,'Erroneous full book coverage')
    # All baseline entries are checked; a changed allowlisted file is not silently treated as unchanged.
    baseline=js(a.baseline);base={x['path']:x for x in baseline};check(len(base)==a.expected_base_files,'Baseline file count mismatch')
    changes=[];unchanged=[];missing=[]
    for rel,entry in base.items():
        f=root/rel
        if not f.is_file():missing.append(rel);continue
        raw=f.read_bytes();inputs[str(f)]={'bytes':len(raw),'sha256':sha(raw)};current=blob(raw)
        if current==entry['sha']:unchanged.append(rel)
        else:changes.append({'path':rel,'baseline_blob':entry['sha'],'current_blob':current,'allowed':rel in a.allow_change})
    check(not missing,'Missing baseline files: '+str(missing))
    check(all(c['allowed'] for c in changes),'Unapproved changes to baseline files')
    registry=js(a.registry);check(registry['complete_sentence_count']==a.expected_total_sentences,'Registry sentence total wrong')
    check(len(registry['sets'])==a.expected_sets,'Registry set total wrong')
    check(registry['dossier_count']==a.expected_dossiers,'Registry dossier total wrong')
    check(registry['full_book_sentence_coverage'] is False,'Registry claims full coverage')
    checked_sets=[];total=0;ds=0;priorids=set();allids=[];selected_sources=set();context_sources=set();sample_root=Path(a.registry).parent
    for entry in registry['sets']:
        f=(sample_root/entry['path']).resolve();j=js(f);ss=[s for d in j['dossiers'] for s in d['sentences']]
        inputs[str(f)]={'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())}
        check(sha(f.read_bytes())==entry['sha256'],'Registry file hash mismatch '+entry['path'])
        check(len(ss)==entry['complete_sentences'],'Registry file sentence count mismatch '+entry['path'])
        check(len(j['dossiers'])==entry['dossiers'],'Registry dossier count mismatch '+entry['path'])
        check((sample_root/entry['reader']).is_file(),'Registry reader missing '+entry['reader'])
        for old in ss:
            anchor=old['paragraph_anchor'];selected_sources.add(anchor);allids.append(old['sentence_id'])
            check(old['exact_text_fr'] in paragraphs[anchor],f'Registered source sentence absent: {old["sentence_id"]}')
            check(sha(old['exact_text_fr'].encode())==old['sha256'],f'Registered sentence hash mismatch: {old["sentence_id"]}')
        for c in j.get('complete_context_paragraphs',[]):
            anchor=c.get('id',c.get('paragraph_anchor'));t=c.get('text',c.get('exact_text_fr'));context_sources.add(anchor)
            check(paragraphs.get(anchor)==t and sha(t.encode())==c['sha256'],f'Registered full context mismatch {anchor}')
        if entry['stage']!=a.stage:priorids.update(s['sentence_id'] for s in ss)
        total+=len(ss);ds+=len(j['dossiers']);checked_sets.append({'stage':entry['stage'],'path':entry['path'],'sentence_count':len(ss),'sha256':sha(f.read_bytes())})
    check(total==a.expected_total_sentences and ds==a.expected_dossiers,'Registry independently recounted total wrong')
    check(not (priorids & {s['sentence_id'] for s in sentences}),'New sentences duplicate registered old sentences')
    check(len(set(allids))==len(allids),'Registered sentence IDs are not globally unique')
    allsource_results=[];source_ids=list(paragraphs)
    for anchor in sorted(selected_sources | context_sources):
        text=paragraphs[anchor];matches=hp.paragraphs.count(text)
        positions=[i for i,t in enumerate(hp.paragraphs) if t==text]
        resolved=positions if matches==1 else []
        if matches>1:
            ix=source_ids.index(anchor);next_id=source_ids[ix+1] if ix+1<len(source_ids) else None
            resolved=[i for i in positions if i+1<len(hp.paragraphs) and next_id and hp.paragraphs[i+1]==paragraphs[next_id]]
        check(len(resolved)==1,'Registered source paragraph cannot be located uniquely with adjacency '+anchor)
        allsource_results.append({'anchor':anchor,'selected_source':anchor in selected_sources,'context_source':anchor in context_sources,'html_matches':matches,'resolved_html_index':resolved[0] if len(resolved)==1 else None,'adjacency_disambiguated':matches>1 and len(resolved)==1,'sha256':sha(text.encode())})
    guard=js(a.historical_guard);guard_results=[]
    for rel,g in guard['files'].items():
        b=(root/rel).read_bytes();h=blob(b);expected=base[rel]['sha'];ok=h==expected==g['expected_git_blob']==g['actual_git_blob']
        check(ok,'Historical guard mismatch '+rel);guard_results.append({'path':rel,'blob':h,'match':ok})
    check(len(guard_results)==guard['checked']==a.expected_guard_count,'Historical guard count mismatch')
    check(guard.get('baseline_main')==a.baseline_commit,'Historical guard baseline differs')
    if a.revision_json:
        check(bool(guard.get('intentionally_revised')),'Historical guard does not disclose the substantive revision')
        for rel,g in guard.get('intentionally_revised',{}).items():
            check(rel not in guard['files'],'Intentionally revised file incorrectly listed as frozen '+rel)
            check(base[rel]['sha']==g['baseline_blob'] and blob((root/rel).read_bytes())==g['actual_blob'],'Historical guard substantive revision identity stale '+rel)
    restore=[];revision_results=None;revision=None
    if a.revision_json:
        check(bool(a.annotations and a.annotation_reading),'Revision audit requires explicit annotations and Markdown paths')
        revision=js(a.revision_json)
        check(revision['stage']==a.stage and revision['baseline_main']==a.baseline_commit,'Revision stage/baseline mismatch')
        check(revision['changed_claim_ids']==['LB-04'] and revision['unchanged_claims_expected']==29,'Unexpected substantive revision scope')
        for rel,h in revision['baseline_blobs'].items():check(base.get(rel,{}).get('sha')==h,'Revision baseline blob differs from supplied baseline '+rel)
        annotations=js(a.annotations);check(len(annotations)==30,'Master annotation count is not 30')
        inverse=json.loads(json.dumps(annotations));changed_ids=[]
        for change in revision['claims']:
            aid=change['id'];actual=[x for x in annotations if x['id']==aid]
            check(actual==[change['after']],'Current annotation differs from recorded after '+aid)
            check(change['before']['quote_fr']==change['after']['quote_fr'],'Substantive revision changes the selected original quote '+aid)
            for c in change['after']['primary_context']:
                check(paragraphs.get(c['id'])==c['text'] and sha(c['text'].encode())==c['sha256'],'Revised annotation context mismatch '+c['id'])
            inverse=[change['before'] if x['id']==aid else x for x in inverse];changed_ids.append(aid)
        rel=str(Path(a.annotations).resolve().relative_to(root));h=blob(encoded(inverse));ok=h==base[rel]['sha'];check(ok,'Inverse substantive annotation revision fails exact baseline restoration')
        revision_results={'changed_claim_ids':changed_ids,'unchanged_claim_count':30-len(changed_ids),'annotations_restoration':{'path':rel,'baseline_blob':base[rel]['sha'],'inverse_blob':h,'match':ok}}
        md=Path(a.annotation_reading).read_text();record=revision['markdown_section']
        check(md.count(record['after'])==1,'Current Markdown revision block is not present exactly once')
        inverse_md=md.replace(record['after'],record['before']);rel=str(Path(a.annotation_reading).resolve().relative_to(root));h=blob(inverse_md.encode());ok=h==base[rel]['sha'];check(ok,'Inverse Markdown revision fails exact baseline restoration')
        revision_results['markdown_restoration']={'path':rel,'baseline_blob':base[rel]['sha'],'inverse_blob':h,'match':ok}
    for fp,kind in [(a.registry,'registry'),(a.main_graph,'graph'),(a.main_canvas,'canvas')]:
        j=js(fp)
        if revision and kind in ['graph','canvas']:
            record=revision['main_graph_node' if kind=='graph' else 'main_canvas_node'];aid=record['after']['id']
            check([x for x in j['nodes'] if x['id']==aid]==[record['after']],'Current '+kind+' revision node differs from recorded after')
            j['nodes']=[record['before'] if x['id']==aid else x for x in j['nodes']]
        if kind=='registry':
            j['sets']=[x for x in j['sets'] if x['stage']!=a.stage];j['complete_sentence_count']-=a.expected_new_sentences;j['dossier_count']-=len(u['dossiers'])
        else:
            ids={x['id'] for x in j['nodes'] if a.stage in x['id']};j['nodes']=[x for x in j['nodes'] if x['id'] not in ids]
            j['edges']=[e for e in j['edges'] if a.stage not in e.get('id','') and not any(e.get(k) in ids for k in ['source','target','fromNode','toNode'])]
        rel=str(Path(fp).resolve().relative_to(root));h=blob(encoded(j));ok=base[rel]['sha']==h
        check(ok,'Stripped '+kind+' does not exactly restore baseline blob');restore.append({'path':rel,'operations':(['inverse_recorded_LB04_node_revision','strip_'+a.stage+'_additions'] if revision and kind in ['graph','canvas'] else (['strip_'+a.stage+'_registration_and_decrement_counts'] if kind=='registry' else ['strip_'+a.stage+'_nodes_and_edges'])),'baseline_blob':base[rel]['sha'],'stripped_blob':h,'match':ok})
    # Graph fields and exact links are structural checks. Human evidence judgments are separately reported.
    graph=js(a.module_json);canvas=js(a.module_canvas);nodes=graph['nodes'];edges=graph['edges'];ids={x['id'] for x in nodes};graph_sources=[]
    for label,items in [('node',nodes),('edge',edges)]:
        for item in items:
            trigger=item.get('revision_trigger','');check(len(trigger)>=20,f'Module {label} lacks substantive revision_trigger {item.get("id")}')
            anchorlist=item.get('anchors',item.get('source_anchors',[]))
            if anchorlist:
                for anchor in anchorlist:check(anchor in paragraphs,f'Module has unknown source anchor {anchor}')
            graph_sources.append({'kind':label,'id':item.get('id'),'anchors':anchorlist,'revision_trigger':trigger})
            if label=='edge':check(item.get('source') in ids and item.get('target') in ids,'Module edge endpoint missing '+str(item))
    check({x['id'] for x in canvas['nodes']}==ids,'Module Canvas/JSON node identity mismatch')
    check({x['id'] for x in canvas['edges']}=={x['id'] for x in edges},'Module Canvas/JSON edge identity mismatch')
    dottext=Path(a.module_dot).read_text();svgtree=ET.fromstring(Path(a.module_svg).read_bytes());svgtext=' '.join(svgtree.itertext());cn={x['id']:x for x in canvas['nodes']};ce={x['id']:x for x in canvas['edges']}
    for n in nodes:
        expected=n['label']+'\n'+','.join(n['anchors'])
        check(cn[n['id']]['text']==expected,'Module Canvas label/source mismatch '+n['id'])
        check(n['label'] in dottext and n['label'] in svgtext,'Module DOT/SVG label mismatch '+n['id'])
        for anchor in n['anchors']:check(anchor in dottext and anchor in svgtext,'Module DOT/SVG source anchor missing '+anchor)
    for e in edges:
        c=ce[e['id']];check(c['fromNode']==e['source'] and c['toNode']==e['target'],'Module Canvas endpoint mismatch '+e['id'])
        check(c.get('label')==e['id']+' / '+e['relation'],'Module Canvas edge relation mismatch '+e['id'])
        check(f'"{e["source"]}" -> "{e["target"]}" [label="{e["id"]}"]' in dottext,'Module DOT endpoint mismatch '+e['id'])
        check(e['id'] in svgtext,'Module SVG edge ID missing '+e['id'])
        source_node=next(n for n in nodes if n['id']==e['source']);target_node=next(n for n in nodes if n['id']==e['target'])
        check(set(source_node['anchors']+target_node['anchors']) <= set(e['anchors']),'Module edge anchors omit an endpoint source '+e['id'])
    main=js(a.main_graph);mn=[n for n in main['nodes'] if a.stage in n['id']];me=[e for e in main['edges'] if a.stage in e.get('id','')]
    check(len(mn)==1 and len(me)==a.expected_main_new_edges,'Main graph unexpected stage additions')
    for item in mn+me:check(len(item.get('revision_trigger',''))>=20,'Main graph new item lacks revision trigger')
    main_canvas=js(a.main_canvas);mcn=[n for n in main_canvas['nodes'] if a.stage in n['id']];mce=[e for e in main_canvas['edges'] if a.stage in e['id']]
    check({n['id'] for n in mcn}=={n['id'] for n in mn},'Main graph/Canvas added node identity mismatch')
    check({e['id'] for e in mce}=={e['id'] for e in me},'Main graph/Canvas added edge identity mismatch')
    for e in me:
        cc=[c for c in mce if c['id']==e['id']]
        check(len(cc)==1 and cc[0]['fromNode']==e['source'] and cc[0]['toNode']==e['target'],'Main graph/Canvas added edge endpoint mismatch '+e['id'])
    # Local Markdown navigation only. Web links are listed but not claimed fetched.
    links=[];external=[]
    for name in a.navigation:
        f=Path(name)
        for raw in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)',f.read_text()):
            url=raw.strip().split(' ')[0];parts=urlsplit(url)
            if parts.scheme or parts.netloc:external.append({'from':str(f),'url':url});continue
            if not parts.path:continue
            dest=(f.parent/unquote(parts.path)).resolve();exists=dest.exists();check(exists,'Broken local navigation '+str(f)+' => '+url);links.append({'from':str(f),'target':url,'exists':exists})
    # PDF extraction checks every sentence and every analytical field, not merely page count.
    info=subprocess.run(['pdfinfo',a.pdf],capture_output=True,text=True,check=True).stdout;pages=int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))
    check(pages==a.expected_pdf_pages,'PDF page count mismatch')
    extracted=subprocess.run(['pdftotext','-layout',a.pdf,'-'],capture_output=True,text=True,check=True).stdout;flat=norm(extracted);pdf_missing=[]
    for s in sentences:
        for field in ['exact_text_fr']+FIELDS:
            if norm(s[field]) not in flat:pdf_missing.append({'sentence_id':s['sentence_id'],'field':field})
    check(not pdf_missing,'PDF missing source/analytical fields')
    control_states=[]
    for fp in a.control:
        txt=Path(fp).read_text();stagepos=txt.find(a.stage);check(stagepos>=0,'Stage absent from control '+fp)
        rows=[line for line in txt.splitlines() if line.startswith('|'+a.stage+' ')]
        if rows:block='\n'.join(rows)
        elif '\n## ' in txt:block=txt[txt.rfind('\n## '):]
        else:block=txt[stagepos:]
        score=bool(re.search(r'(?<!\d)90(?:/100)?(?!\d)',block));pending=bool(re.search(r'待合并|远端.{0,12}待|未远端',block))
        if a.require_local_acceptance:
            check(score and pending and '待验证' not in block,'Current stage not yet locally accepted 90 / pending remote in '+fp)
        control_states.append({'path':fp,'sha256':sha(Path(fp).read_bytes()),'stage_present':stagepos>=0,'local_90_present':score,'remote_pending_present':pending,'current_stage_block':block})
    # N32 all-claim projection and coverage: independently reconstruct membership from registry.
    annotations=js(a.annotations);coverage=js(a.coverage_json);covmd=Path(a.coverage_md).read_text();covsvg=' '.join(ET.fromstring(Path(a.coverage_svg).read_bytes()).itertext())
    check(len(annotations)==len(coverage['rows'])==30,'Closing coverage must enumerate 30 current claims')
    check(len(nodes)==a.expected_module_nodes and len(edges)==a.expected_module_edges,'Module totals wrong')
    check(len(main['nodes'])==a.expected_main_nodes and len(main['edges'])==a.expected_main_edges,'Main graph totals wrong')
    check(len(main_canvas['nodes'])==a.expected_main_nodes and len(main_canvas['edges'])==a.expected_main_edges,'Main Canvas totals wrong')
    dossier_map={}
    for entry in registry['sets']:
        jf=(Path(a.registry).parent/entry['path']).resolve()
        for d in js(jf)['dossiers']:dossier_map[(entry['stage'],d['id'])]=(entry,d,jf)
    svg_elements=list(ET.fromstring(Path(a.coverage_svg).read_bytes()).iter())
    projected=[];direct_count=0;modern_count=0
    annfields=['title','quote_fr','translation_zh','argument_reconstruction','critical_annotation','conditions_and_alternative','verdict','confidence','revision_trigger']
    for ann,row in zip(annotations,coverage['rows']):
        aid=ann['id'];check(aid==row['id'],'Closing row order/identity wrong '+aid)
        mdfile=(Path(a.coverage_json).parent/row['annotation_file']).resolve();md=mdfile.read_text()
        pat=r'(?ms)^## '+re.escape(aid)+r' .*?(?=^## LB-|\Z)';match=re.search(pat,md);block=match.group(0) if match else ''
        check(bool(block),'Main Markdown section missing '+aid)
        missing=[k for k in annfields if norm(ann[k]) not in norm(block)]
        check(not missing,'Main JSON/MD projection mismatch '+aid+' '+str(missing))
        gn=next((n for n in main['nodes'] if n['id']==aid),None);cn=next((n for n in main_canvas['nodes'] if n['id']==aid),None)
        check(gn is not None and gn['label']==ann['title'] and gn['anchors']==ann['anchors'] and gn['verdict']==ann['verdict'],'Main graph projection mismatch '+aid)
        check(cn is not None and all(norm(x) in norm(cn['text']) for x in [aid,ann['title'],ann['verdict']]+ann['anchors']),'Main Canvas projection mismatch '+aid)
        for src,dst in [('title','title'),('verdict','current_verdict'),('revision_trigger','revision_trigger'),('empirical_scope','empirical_limit'),('modern_sources','modern_source_ids')]:
            check(ann[src]==row[dst],'Closing JSON projection differs '+aid+' '+src)
        for k in ['title','current_verdict','revision_trigger']:check(row[k] in covmd,'Closing MD projection differs '+aid+' '+k)
        expected_direct={(stage,d['id']) for (stage,did),(entry,d,jf) in dossier_map.items() if d['parent_annotation_id']==aid}
        expected_related={(stage,d['id']) for (stage,did),(entry,d,jf) in dossier_map.items() if aid in d.get('related_annotation_ids',[]) and d['parent_annotation_id']!=aid}
        actual_direct={(d['stage'],d['dossier']) for d in row['direct_sentence_dossiers']}
        actual_related={(d['stage'],d['dossier']) for d in row['related_sentence_dossiers']}
        check(actual_direct==expected_direct,'Direct dossier membership wrong '+aid)
        check(actual_related==expected_related,'Related dossier membership wrong '+aid)
        for d in row['direct_sentence_dossiers']+row['related_sentence_dossiers']:
            entry,dossier,jf=dossier_map[(d['stage'],d['dossier'])]
            check((Path(a.coverage_json).parent/d['path']).resolve()==jf,'Closing dossier JSON path wrong '+aid)
            if 'reader' in d:
                reader=(Path(a.coverage_json).parent/d['reader']).resolve()
                check(reader.is_file(),'Closing reader does not exist '+aid)
                check(reader==(Path(a.registry).parent/entry['reader']).resolve(),'Closing reader differs from registry '+aid)
            if 'sentences' in d:check(d['sentences']==len(dossier['sentences']),'Closing direct sentence count wrong '+aid)
        title_elements=[x for x in svg_elements if x.tag.endswith('text') and ''.join(x.itertext())==aid+' '+row['title']]
        check(len(title_elements)==1,'Closing SVG title missing or duplicate '+aid)
        if title_elements:
            yy=title_elements[0].get('y');same_row=[x for x in svg_elements if x.tag.endswith('text') and x.get('y')==yy]
            by_x={x.get('x'):''.join(x.itertext()) for x in same_row}
            check(by_x.get('820')==('主要句册' if actual_direct else 'N31关联修订'),'Closing SVG parent status wrong '+aid)
            check(by_x.get('970')==('有现代引用' if ann['modern_sources'] else '未列现代引用'),'Closing SVG citation status wrong '+aid)
        check(any(ann['quote_fr'] in paragraphs.get(k,'') for k in ann['anchors']),'Main selected quote absent from source '+aid)
        for context in ann['primary_context']:
            t=context['text'];k=context['id'];check(paragraphs.get(k)==t and sha(t.encode())==context['sha256'],'Main context differs from source '+aid+' '+k)
        check(all(row[k] is True for k in ['primary_annotation_and_conditions','all_core_fields_projected','main_graph_canvas_current']),'Closing projection flags wrong '+aid)
        check(row['core_remaining_this_round'] is False,'Closing bounded core state wrong '+aid)
        direct_count+=bool(actual_direct);modern_count+=bool(ann['modern_sources'])
        projected.append({'id':aid,'markdown_file':str(mdfile),'fields':annfields,'missing_fields':missing,'main_graph_canvas_match':True,'direct_dossiers':sorted(actual_direct),'related_dossiers':sorted(actual_related),'modern_source_ids':ann['modern_sources']})
    check(direct_count==coverage['primary_dossier_parent_coverage']==29,'Major parent coverage count wrong')
    check(modern_count==coverage['claims_with_modern_source_citations']==9,'Modern citation count wrong')
    check(coverage['selected_units']==total and coverage['dossiers']==ds and coverage['sets']==len(checked_sets),'Closing totals wrong')
    check(coverage['citation_is_not_empirical_confirmation'] is True and coverage['full_book_sentence_coverage'] is False and coverage['all_claims_modern_empirical_review'] is False,'Closing boundary flags wrong')
    lb04=next(r for r in coverage['rows'] if r['id']=='LB-04');check(not lb04['direct_sentence_dossiers'] and any(d['stage']=='N31' for d in lb04['related_sentence_dossiers']),'LB04 exception not preserved')
    correction=js(a.projection_correction);corrected=root/correction['path'];md=corrected.read_text()
    check(correction['stage']==a.stage and correction['claim']=='LB-05','Projection correction identity wrong')
    check(md.count(correction['after_section'])==1,'Projection corrected section not unique')
    inverse=md.replace(correction['after_section'],correction['before_section']);inverse_blob=blob(inverse.encode())
    check(inverse_blob==correction['before_blob']==base[correction['path']]['sha'],'Projection inverse fails exact baseline restoration')
    check(blob(md.encode())==correction['after_blob'],'Projection after blob mismatch')
    master_rel=str(Path(a.annotations).resolve().relative_to(root));check(blob(Path(a.annotations).read_bytes())==base[master_rel]['sha'],'Master annotations unexpectedly changed')
    # Markdown after must be exactly before minus the misplaced LB01 trigger paragraph.
    wrong='**什么证据会改变判断**：'+annotations[0]['revision_trigger']+'\n\n'
    check(correction['before_section'].replace(wrong,'')==correction['after_section'],'LB05 correction includes unrecorded substantive change')
    closing_projection={'claims':projected,'direct_parent_count':direct_count,'modern_citation_claim_count':modern_count,'projection_correction_inverse_blob':inverse_blob,'master_annotations_unchanged':True}
    visual=None
    if a.render_cache:
        cache=js(a.render_cache);visual=cache
        check(cache.get('pdf_sha256')==sha(Path(a.pdf).read_bytes()),'Visual cache PDF identity stale')
        check(cache.get('svg_sha256')==sha(Path(a.module_svg).read_bytes()),'Visual cache SVG identity stale')
        check(cache.get('coverage_svg_sha256')==sha(Path(a.coverage_svg).read_bytes()),'Visual cache closing SVG identity stale')
        check(cache.get('all_pages_viewed')==list(range(1,pages+1)),'Visual cache not all PDF pages')
        for item in cache.get('render_files',[]):check(Path(item['path']).exists() and sha(Path(item['path']).read_bytes())==item['sha256'],'Visual render file missing/stale')
    else:warnings.append('No render cache supplied: visual review status is null, not a claim of reinspection.')
    report={'arguments':vars(a),'status':'pass' if not issues else 'fail','stage':a.stage,'baseline_commit_supplied':a.baseline_commit,'baseline_tree_supplied':a.baseline_tree,'remote_verified':False,'source_html':{'sha256':sha(source),'encoding':a.source_encoding,'visible_paragraph_count':len(hp.paragraphs)},'contexts':contexts,'selected_groups':group_results,'closing_projection':closing_projection,'selected_html_indices':selected_html_indices,'sentences':sentence_results,'analysis_dimensions_per_sentence':7,'analysis_content_review':'Mechanical presence checks do not establish substantive adequacy; see separately authored INDEPENDENT-REVIEW.md' ,'unit_types':dict(Counter(s['unit_type'] for s in sentences)),'registry':{'total_sentences':total,'dossiers':ds,'set_count':len(checked_sets),'sets':checked_sets,'unique_selected_source_paragraphs':len(selected_sources),'unique_context_source_paragraphs':len(context_sources),'union_source_paragraphs':len(selected_sources|context_sources),'source_paragraphs':allsource_results,'old_new_duplicate_ids':sorted(priorids & {s['sentence_id'] for s in sentences})},'baseline':{'entries_checked':len(base),'unchanged_count':len(unchanged),'changed':changes,'missing':missing,'allowlist':a.allow_change},'historical_guard':{'checked':len(guard_results),'files':guard_results},'baseline_restoration':restore,'substantive_revision':revision_results,'graph':{'nodes':len(nodes),'edges':len(edges),'sources_and_triggers':graph_sources,'main_node_count':len(main['nodes']),'main_edge_count':len(main['edges']),'new_main_nodes':mn,'new_main_edges':me,'new_main_canvas_nodes':mcn,'new_main_canvas_edges':mce},'navigation':{'local_link_count':len(links),'local_links':links,'external_links_not_fetched':external},'pdf':{'pages':pages,'sha256':sha(Path(a.pdf).read_bytes()),'missing_fields':pdf_missing},'controls':control_states,'visual':visual,'input_files':inputs,'errors':issues,'warnings':warnings,'limitations':['Presence and hashes do not substitute for substantive reading.','Source is the supplied public-domain French transcription, not an independently collated first-edition facsimile.','No remote reads, writes, PR, CI, or merge were performed by this checker.']}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    raise SystemExit(0 if not issues else 1)
if __name__=='__main__':main()
