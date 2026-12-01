import json
d=open('questions.json',encoding='utf-8').read()
json.loads(d)
open('index.html','w',encoding='utf-8').write(open('template.html',encoding='utf-8').read().replace('__DATA__',d.replace('</','<\\/')))
