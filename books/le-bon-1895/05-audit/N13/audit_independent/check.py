"""Independent read-only N13 checks. Writes only to this audit directory."""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import json, re, hashlib
from pypdf import PdfReader

OUT = Path(__file__).resolve().parent
B = Path('/workspace/shared/lebon_project/repo/books/le-bon-1895')
ROOT = B.parents[1]
H = Path('/workspace/shared/lebon_project/primary-fr.html')
sha = lambda b: hashlib.sha256(b).hexdigest()
read = lambda p: json.loads(p.read_text())

class Paragraphs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.on = False; self.buf = []; self.ps = []
    def handle_starttag(self, tag, attrs):
        if tag == 'p':
            self.on = True; self.buf = []
    def handle_endtag(self, tag):
        if tag == 'p' and self.on:
            self.ps.append(' '.join(''.join(self.buf).split()))
            self.on = False
    def handle_data(self, data):
        if self.on: self.buf.append(data)

p = Paragraphs(); p.feed(H.read_bytes().decode('iso-8859-1'))
D = read(B/'02-annotations/sentence-samples/N13-word-meaning-units.json')
I = {x['id']: x for x in read(B/'01-sources/paragraph-index.json')}
P = {x['id']: x for x in read(Path('/workspace/shared/lebon_project/paragraphs.json'))}
T = {x['id']: x for x in D['complete_context_paragraphs']}
U = D['dossiers'][0]['sentences']
checks = []
def check(name, value, detail=None):
    checks.append({'check': name, 'passed': bool(value), 'detail': detail})

independent = []
for a, x in T.items():
    matches = [(i, t) for i, t in enumerate(p.ps) if t == x['text']]
    check(a+' independent HTML paragraph', len(matches) == 1, [m[0] for m in matches])
    check(a+' hash and paragraph corpus', x['text'] == P[a]['text'] and sha(x['text'].encode()) == x['sha256'] == I[a]['sha256'])
    independent.append({'anchor': a, 'html_p_index_zero_based': matches[0][0] if matches else None, 'text': matches[0][1] if matches else None, 'sha256': sha(x['text'].encode())})

expected_fields = ['translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh']
for u in U:
    t=T[u['paragraph_anchor']]['text']; s=u['span_codepoints']; exact=u['exact_text_fr']
    check(u['sentence_id']+' fields/span/hash', all(isinstance(u.get(k), str) and u[k].strip() for k in expected_fields) and len([k for k in u if k.endswith('_zh')]) == 7 and t[s['start_inclusive']:s['end_exclusive']] == exact and sha(exact.encode()) == u['sha256'] and u['sentence_id'].endswith(u['sha256'][:12]))

independent_counts = {}
for a in D['dossiers'][0]['paragraph_anchors']:
    t = T[a]['text']; units = [u for u in U if u['paragraph_anchor'] == a]
    masked = re.sub(r'\[p\.\s*\d+\]', lambda m: m[0].replace('.', '~'), t)
    ends = [m.end() for m in re.finditer(r'[.!?](?=\s|$)', masked)]
    independent_counts[a] = len(ends)
    check(a+' independent sentence ends', ends == [u['span_codepoints']['end_exclusive'] for u in units], ends)
    check(a+' full paragraph reconstruction', ' '.join(u['exact_text_fr'] for u in units) == t)

S=read(B/'02-annotations/sentence-samples/ALL-SAMPLES.json')
all_units=[]; old_units=[]; sets=[]
for x in S['sets']:
    f=B/'02-annotations/sentence-samples'/x['path']; d=read(f)
    us=[u for z in d['dossiers'] for u in z['sentences']]
    check(x['stage']+' count/index sha', len(us)==x['complete_sentences'] and sha(f.read_bytes())==x['sha256'])
    sets.append({'stage': x['stage'], 'count':len(us), 'path':str(f), 'sha256':sha(f.read_bytes())})
    all_units.extend(us)
    if x['stage']!='N13':old_units.extend(us)
ids=Counter(u['sentence_id'] for u in all_units); exacts=Counter(u['exact_text_fr'] for u in all_units)
check('old 144 and new 15 total 159',len(old_units)==144 and len(U)==15 and len(all_units)==159)
check('sentence identity deduplication', all(v==1 for v in ids.values()))
check('exact sentence text deduplication', all(v==1 for v in exacts.values()))
check('new/old text separation', not ({u['exact_text_fr'] for u in U}&{u['exact_text_fr'] for u in old_units}))
N12=read(B/'02-annotations/sentence-samples/N12-jury-evidence-units.json')
excerpts=[u for z in N12['dossiers'] for u in z['quoted_excerpt_units']]
check('N12 three excerpts separate from count',len(excerpts)==3 and len([u for z in N12['dossiers'] for u in z['sentences']])==16)

G=read(B/'04-visuals/N13-argument-controls.json'); C=read(B/'04-visuals/N13-argument-controls.canvas')
check('N13 graph 12/12 unique IDs',len(G['nodes'])==len({x['id'] for x in G['nodes']})==12 and len(G['edges'])==len({x['id'] for x in G['edges']})==12)
check('N13 graph and Canvas correspondence',{x['id'] for x in G['nodes']}=={x['id'] for x in C['nodes']} and {x['id'] for x in G['edges']}=={x['id'] for x in C['edges']})
check('graph anchors/source/revision triggers',all(x['anchors'] and all(a in I for a in x['anchors']) and x['source_id']=='S01' and x['revision_trigger'] for x in G['nodes']+G['edges']))
M=read(B/'04-visuals/argument-network-complete.json');check('main graph 50/97',len(M['nodes'])==50 and len(M['edges'])==97)
F=B/'04-visuals/N13-word-meaning-reading.pdf';pdf=PdfReader(F)
check('17 page PDF order',len(pdf.pages)==17 and all(u['sentence_id'] in pdf.pages[i].extract_text() for i,u in enumerate(U,1)))

baseline=read(Path('/workspace/shared/lebon_n13/BASE-MAIN-238.json'))
changed=[];missing=[];frozen=[]
for row in baseline:
    f=ROOT/row['path']
    if not f.exists():missing.append(row['path']);continue
    b=f.read_bytes(); blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    if blob!=row['sha']:changed.append(row['path'])
    if '/05-audit/' in row['path'] or ('/sentence-samples/' in row['path'] and Path(row['path']).name not in ['ALL-SAMPLES.json','ALL-SAMPLES.md','README.md']) or ('/04-visuals/' in row['path'] and f.suffix=='.pdf'):
        frozen.append({'path':row['path'],'unchanged':blob==row['sha']})
check('baseline 238 paths retained',len(baseline)==238 and not missing,missing)
check('old audit/readers/sentence artifacts frozen',all(x['unchanged'] for x in frozen),len(frozen))

result={'scope':'Independent local checks only; baseline list supplied by author, not independently fetched remotely. PDF/graph semantic and visual inspection recorded separately.','html_raw_sha256':sha(H.read_bytes()),'paragraph_sentence_counts':independent_counts,'old_complete_sentences':len(old_units),'new_complete_sentences':len(U),'total_selected_complete_sentences':len(all_units),'not_full_book_coverage':True,'N12_excerpts_not_counted':len(excerpts),'duplicates_by_id':{k:v for k,v in ids.items() if v>1},'duplicates_by_text':{k:v for k,v in exacts.items() if v>1},'baseline_changed_paths':changed,'baseline_missing_paths':missing,'frozen_files':frozen,'sets':sets,'pdf_sha256':sha(F.read_bytes()),'checks':checks,'all_passed':all(c['passed'] for c in checks)}
(OUT/'independent-html-paragraphs.json').write_text(json.dumps(independent,ensure_ascii=False,indent=2)+'\n')
(OUT/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'all_passed':result['all_passed'],'checks':len(checks),'counts':independent_counts,'selected_total':len(all_units),'baseline_changed':changed,'frozen_checked':len(frozen),'pdf_sha256':result['pdf_sha256']},ensure_ascii=False,indent=2))
if not result['all_passed']:raise SystemExit(1)
