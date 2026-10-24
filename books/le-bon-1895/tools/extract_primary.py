import re,html,json,pathlib
import sys
root=pathlib.Path(sys.argv[1]);s=(root/'primary-fr.html').read_text(encoding='latin1')
clean=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',t))).strip()
book=0;chapter=0;section='FRONT';n=0; rows=[]; headings=[]
for m in re.finditer(r'<(h[1-4]|p)\b([^>]*)>(.*?)</\1>',s,re.S):
 tag,attrs,body=m.groups();t=clean(body)
 if tag.startswith('h'):
  if 'TABLE DES MATIÈRES' in t:break
  if 'PRÉFACE' in t:section='PREF';n=0
  elif t=='INTRODUCTION':section='INTRO';n=0
  elif t.startswith('LIVRE'):
   book+=1;chapter=0
  elif 'CHAPITRE' in t:
   chapter+=1;section=f'B{book}C{chapter}';n=0
  headings.append({'section':section,'text':t})
 elif section!='FRONT' and t:
  n+=1
  rows.append({'id':section+f'-P{n:03d}','text':t,'role':('chapter-summary' if 'chaphead' in attrs else 'footnote' if 'footnote' in attrs else 'centered-title' if 'center' in attrs else 'paragraph')})
(root/'paragraphs.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
(root/'paragraphs.txt').write_text('\n\n'.join(x['id']+' '+x['text'] for x in rows))
print('paragraphs',len(rows),'sections', sorted(set(x['id'].split('-')[0] for x in rows)))
