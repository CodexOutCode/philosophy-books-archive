#!/usr/bin/env python3
"""Independent read-only N30 audit. All file inputs must be supplied explicitly.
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
        elif c in '.?!' and brackets==0:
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
    p.add_argument('--colon-intro-anchor',action='append',default=[],help='Paragraph allowing a complete paragraph-final introductory colon unit, established by human source reading')
    p.add_argument('--require-local-acceptance',action='store_true',help='Require current stage control records to state local 90 and pending remote completion')
    p.add_argument('--render-cache',help='Existing JSON cache of human visual review, read only; absent => null visual status')
    a=p.parse_args();root=Path(a.repo_root).resolve();issues=[];warnings=[];inputs={}
    def check(ok,desc):
        if not ok:issues.append(desc)
        return bool(ok)
    for k,v in vars(a).items():
        if k in ['source_html','paragraphs','baseline','units','reading','registry','main_graph','main_canvas','module_json','module_canvas','module_dot','module_svg','pdf','render_cache','historical_guard','control','navigation','related_reading'] and v:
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
    check(all(y==x+1 for x,y in zip(selected_html_indices,selected_html_indices[1:])), 'Selected paragraphs are not contiguous in the primary HTML')
    sentence_results=[]
    for anchor in a.selected_anchor:
        independent=split_sentences(paragraphs[anchor],anchor in a.colon_intro_anchor);actual=[s for s in sentences if s['paragraph_anchor']==anchor]
        check(len(actual)==len(independent),f'Sentence count mismatch {anchor}')
        check(' '.join(s['exact_text_fr'] for s in actual)==paragraphs[anchor],f'Paragraph reconstruction mismatch {anchor}')
        for n,((start,end,text),s) in enumerate(zip(independent,actual),1):
            h=sha(text.encode());sid=f'{anchor}-S{n:02d}-{h[:12]}'
            unit_type='complete_introductory_sentence_ending_colon' if text.endswith(':') else 'complete_sentence'
            check(s.get('unit_type')==unit_type,f'Unit type mismatch {sid}')
            check(s['sentence_id']==sid and s['sha256']==h,f'Sentence identity mismatch {sid}')
            check(s['ordinal_in_paragraph']==n and s['span_codepoints']=={'start_inclusive':start,'end_exclusive':end},f'Span/ordinal mismatch {sid}')
            check(s['exact_text_fr']==text,f'Source sentence mismatch {sid}')
            for field in FIELDS:
                check(isinstance(s.get(field),str) and len(s[field])>10,f'Missing/empty analytical field {sid} {field}')
                check(s.get(field,'') in readtext,f'JSON/MD mismatch {sid} {field}')
            sentence_results.append({'sentence_id':sid,'anchor':anchor,'span':[start,end],'sha256':h,'dimensions_present':7,'unit_type':unit_type})
        for d in u['dossiers']:
            if anchor in d['paragraph_anchors']:check(d['paragraph_sha256_by_anchor'][anchor]==sha(paragraphs[anchor].encode()),f'Dossier paragraph hash mismatch {anchor}')
    check(len(sentences)==a.expected_new_sentences,'Unexpected new sentence total')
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
    check(len(guard_results)==guard['checked'],'Historical guard count mismatch')
    restore=[]
    for fp,kind in [(a.registry,'registry'),(a.main_graph,'graph'),(a.main_canvas,'canvas')]:
        j=js(fp)
        if kind=='registry':
            j['sets']=[x for x in j['sets'] if x['stage']!=a.stage];j['complete_sentence_count']-=a.expected_new_sentences;j['dossier_count']-=len(u['dossiers'])
        else:
            ids={x['id'] for x in j['nodes'] if a.stage in x['id']};j['nodes']=[x for x in j['nodes'] if x['id'] not in ids]
            j['edges']=[e for e in j['edges'] if a.stage not in e.get('id','') and not any(e.get(k) in ids for k in ['source','target','fromNode','toNode'])]
        rel=str(Path(fp).resolve().relative_to(root));h=blob(encoded(j));ok=base[rel]['sha']==h
        check(ok,'Stripped '+kind+' does not exactly restore baseline blob');restore.append({'path':rel,'baseline_blob':base[rel]['sha'],'stripped_blob':h,'match':ok})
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
    check(len(mn)==1 and len(me)==1,'Main graph unexpected stage additions')
    for item in mn+me:check(len(item.get('revision_trigger',''))>=20,'Main graph new item lacks revision trigger')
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
    visual=None
    if a.render_cache:
        cache=js(a.render_cache);visual=cache
        check(cache.get('pdf_sha256')==sha(Path(a.pdf).read_bytes()),'Visual cache PDF identity stale')
        check(cache.get('svg_sha256')==sha(Path(a.module_svg).read_bytes()),'Visual cache SVG identity stale')
        check(cache.get('all_pages_viewed')==list(range(1,pages+1)),'Visual cache not all PDF pages')
        for item in cache.get('render_files',[]):check(Path(item['path']).exists() and sha(Path(item['path']).read_bytes())==item['sha256'],'Visual render file missing/stale')
    else:warnings.append('No render cache supplied: visual review status is null, not a claim of reinspection.')
    report={'arguments':vars(a),'status':'pass' if not issues else 'fail','stage':a.stage,'baseline_commit_supplied':a.baseline_commit,'baseline_tree_supplied':a.baseline_tree,'remote_verified':False,'source_html':{'sha256':sha(source),'encoding':a.source_encoding,'visible_paragraph_count':len(hp.paragraphs)},'contexts':contexts,'selected_html_indices':selected_html_indices,'sentences':sentence_results,'analysis_dimensions_per_sentence':7,'unit_types':dict(Counter(s['unit_type'] for s in sentences)),'registry':{'total_sentences':total,'dossiers':ds,'set_count':len(checked_sets),'sets':checked_sets,'unique_selected_source_paragraphs':len(selected_sources),'unique_context_source_paragraphs':len(context_sources),'union_source_paragraphs':len(selected_sources|context_sources),'source_paragraphs':allsource_results,'old_new_duplicate_ids':sorted(priorids & {s['sentence_id'] for s in sentences})},'baseline':{'entries_checked':len(base),'unchanged_count':len(unchanged),'changed':changes,'missing':missing,'allowlist':a.allow_change},'historical_guard':{'checked':len(guard_results),'files':guard_results},'baseline_restoration':restore,'graph':{'nodes':len(nodes),'edges':len(edges),'sources_and_triggers':graph_sources,'main_node_count':len(main['nodes']),'main_edge_count':len(main['edges']),'new_main_nodes':mn,'new_main_edges':me},'navigation':{'local_link_count':len(links),'local_links':links,'external_links_not_fetched':external},'pdf':{'pages':pages,'sha256':sha(Path(a.pdf).read_bytes()),'missing_fields':pdf_missing},'controls':control_states,'visual':visual,'input_files':inputs,'errors':issues,'warnings':warnings,'limitations':['Presence and hashes do not substitute for substantive reading.','Source is the supplied public-domain French transcription, not an independently collated first-edition facsimile.','No remote reads, writes, PR, CI, or merge were performed by this checker.']}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    raise SystemExit(0 if not issues else 1)
if __name__=='__main__':main()
