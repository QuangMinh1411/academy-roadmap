"""Validate all source snapshots, schedule, exact mappings and source provenance."""
import json,re
from pathlib import Path
p=Path(__file__).resolve().parents[1]
t=(p/'assets/curriculum.js').read_text()
d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
a=d['sources']['algorithms'];s=d['sources']['software'];b=d['sources']['systems']
assert len(d['weeks'])==60
assert len(s['lessons'])==360 and len(a['weeks'])==60 and len(b['WEEKLY_DETAILS'])==60
assert sum(len(w['days']) for w in a['weeks'])==420
assert sum(len(w['days']) for w in b['WEEKLY_DETAILS'].values())==420
assert len(b['MONTHS'])==14
allids=[]; tasks=[]
source_ids=set('S:'+l['id'] for l in s['lessons'])|set('A:'+e['id'] for w in a['weeks'] for day in w['days'] for e in day['exercises'])|set('A:'+r['id'] for w in a['weeks'] for r in w['reviews'])|set(f'B:W{w:02}-D{k}' for w in range(1,61) for k in range(1,8))
for i,w in enumerate(d['weeks'],1):
 assert w['week']==i and w['month']==(i-1)//4+1 and w['quarter']==(i-1)//12+1
 assert len(w['days'])==7 and len(w['reviews'])==5 and w['goal']
 for j,day in enumerate(w['days'],1):
  assert day['globalDay']==(i-1)*7+j and day['optional']==(j>=6)
  assert len(day['tasks'])==2
  tasks+=day['tasks']
 tasks+=w['reviews']
for t in tasks:
 assert t['title'] and t['read'] and t['criteria'] and t['track']
 assert set(t['refs'])<=source_ids, (t['id'],t['refs'])
 assert set(t['exact'])<=source_ids
 if t['exact']:assert d['mappings'][t['id']]==t['exact']
 allids.append(t['id'])
assert len(tasks)==1140 and len(d['projects'])==21
for pr in d['projects']:
 assert len(pr['milestones'])==4 and pr['sourceProjects'] and 1<=pr['start']<=pr['end']<=60
 allids.extend(m['id'] for m in pr['milestones'])
assert len(allids)==len(set(allids))==1224
assert sum(len(w['reviews'])+sum(len(day['tasks']) for day in w['days'] if not day['optional']) for w in d['weeks'])+84==984
assert not d['baseline'] # public release has no private data
assert all(k in allids for k in d['baseline'])
for name in ('software','algorithms','systems'):
 assert d['sources'][name]==json.loads((p/'source'/f'{name}.json').read_text())
print('PASS source snapshots, 60 weeks, 420 days, 840 daily, 300 review, 84 milestones, 1,224 unique IDs and exact mappings.')
