"""N04 exact-text/coverage guard; no semantic or historical-truth certification."""
from pathlib import Path
import json,hashlib,argparse
B=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--output');args=p.parse_args()
D=json.loads((B/'02-annotations/sentence-samples/N04-institution-units.json').read_text());old=json.loads((B/'02-annotations/sentence-samples/sentence-units.json').read_text())
P={x['id']:x['text'] for c in json.loads((B/'02-annotations/annotations.json').read_text()) for x in c['primary_context']}
S=[s for d in D['dossiers'] for s in d['sentences']];O=[s for d in old['dossiers'] for s in d['sentences']]
assert len(D['dossiers'])==2 and len(S)==22 and len(O)==11
assert len({s['sentence_id'] for s in S+O})==33
fields=['translation_zh','referents_zh','quantifiers_connectives_zh','inference_and_hidden_bridge_zh','descriptive_to_normative_zh','context_and_counterevidence_zh','modern_testability_zh']
expected={'B3C3-P016':4,'B3C4-P024':2,'B3C4-P025':5,'B3C4-P026':11}
for a,n in expected.items():
 Q=sorted([s for s in S if s['paragraph_anchor']==a],key=lambda s:s['span_codepoints']['start_inclusive']);assert len(Q)==n
 last=0
 for i,s in enumerate(Q):
  start=s['span_codepoints']['start_inclusive'];end=s['span_codepoints']['end_exclusive']
  assert not P[a][last:start].strip(),(a,'gap');assert P[a][start:end]==s['exact_text_fr'];assert s['ordinal_in_paragraph']==i+1
  assert hashlib.sha256(s['exact_text_fr'].encode()).hexdigest()==s['sha256'];assert all(s.get(k) for k in fields)
  last=end
 assert not P[a][last:].strip(),(a,'tail gap')
report={'new_dossiers':2,'new_complete_sentences':22,'prior_complete_sentences_preserved':11,'combined_count':33,'full_book_coverage':False,'paragraph_counts':expected,'exact_quotes_hashes_spans_complete':True,'seven_analysis_translation_fields_present':True,'limits':'Coverage and integrity only; translation, inference, history and PDF appearance require independent review.'}
if args.output:
 out=(B/args.output).resolve()
 if not out.is_relative_to((B/'05-audit').resolve()):raise ValueError('Report must be under 05-audit')
 if out.exists():raise FileExistsError('Refusing to overwrite an existing audit report')
 out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False))
