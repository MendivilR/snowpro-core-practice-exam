import json
# Merge every question bank into one pool embedded in index.html. Ids are unique across banks
# (bank 1: 1-100, bank 2: 101-200, bank 3: 201-300, bank 4: 301-680) so saved progress keeps pointing at the right questions.
banks=['questions.json','questions2.json','questions3.json','questions4.json']
d=json.load(open(banks[0],encoding='utf-8'))
for f in banks[1:]:d['questions']+=json.load(open(f,encoding='utf-8'))['questions']
assert len({q['id'] for q in d['questions']})==len(d['questions']),'duplicate question ids'
s=json.dumps(d,indent=1,ensure_ascii=False)
open('index.html','w',encoding='utf-8').write(open('template.html',encoding='utf-8').read().replace('__DATA__',s.replace('</','<\\/')))
