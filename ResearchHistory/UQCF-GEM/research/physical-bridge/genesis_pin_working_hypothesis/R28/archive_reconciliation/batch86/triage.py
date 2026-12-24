"""Identify uses of screening terms, without assigning scientific validity."""
import re,json,sys,collections
from pathlib import Path
d=json.load(open(sys.argv[1]))['documents']
cache=Path(sys.argv[2])
patterns=[
('explicit disposition',r'CHANGES REQUIRED|verdict.{0,10}(reject|fail)|false as stated|withdrawn|refutes the original'),
('counterexample language',r'counterexample|refut'),
('revision language',r'supersed|withdraw|retract'),
('test language',r'falsif|contradict'),
('correction language',r'correcti')]
groups=collections.defaultdict(list)
for i,b,f,x,y in json.load(open('hits.json')):
    t=(cache/(str(i)+('.txt' if f=='.pdf' else '.md'))).read_text()
    for label,pattern in patterns:
        m=re.search(pattern,t,re.I)
        if m:
            groups[label].append([i,d[i][1],1+t.count(chr(10),0,m.start()),m.group()])
            break
assert sum(map(len,groups.values()))==338
for k,v in groups.items():print(k,len(v))
Path('queues.json').write_text(json.dumps(groups,ensure_ascii=False,indent=1)+chr(10))
