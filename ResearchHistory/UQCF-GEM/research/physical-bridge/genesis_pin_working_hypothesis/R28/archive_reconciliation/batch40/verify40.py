"""Compare complete numerical tables, then reject malformed cells. No historical code is loaded."""
import json,subprocess,sys,tempfile
from pathlib import Path
from copy import deepcopy
if not __debug__:raise RuntimeError('Assertions required')
def read(s):return json.loads(Path(s+'.json').read_text())
def check(rows):
 assert [(r[:3]) for r in rows]==[[n,k,m] for n in range(1,6) for k in range(1,5) for m in range(7 if n<5 else 6)]
 assert all(len(r)==23 and all(type(x)==int and x>=0 for x in r) for r in rows)
 assert [r[:17] for r in rows if r[2]<=5]==read('profileaudit40')['rows']
 for m,j in read('count40')['by_removed'].items():
  subset=[r for r in rows if r[0]<5 and r[2]==int(m)]
  for col,name in [(3,'endpoints'),(5,'paths'),(17,'dependent'),(18,'multipath')]:
   assert sum(r[col] for r in subset)==j[name]
 split=read('split40')['totals']
 for col,name in enumerate(['tau_excess','component_excess','intervals_with_split','intervals_with_component_collision'],19):
  assert sum(r[col] for r in rows)==split[name]
 x=read('fiber40');y=read('checkfiber40')['n_k']
 assert len(x)==len(y)==20
 for a,b in zip(x,y):
  assert all(a[k]==b[k] for k in a if k!='endpoint_pairs')
 for n,k,states,pairs,ep in [(4,3,754,18,18),(5,3,6325,69,77),(5,4,98668,345,353)]:
  sub=[a for a in x if a['n']<=n and a['k']<=k]
  assert [sum(a[c] for a in sub) for c in ['states','component_pairs','endpoint_pairs']]==[states,pairs,ep]
def main():
 rows=[list(map(int,r.split())) for r in Path('intervals.txt').read_text().splitlines()]
 check(rows)
 for edit in [lambda a:a.pop(),lambda a:a.append(a[0]),lambda a:a.reverse(),lambda a:a[2].__setitem__(0,2),lambda a:a[0].__setitem__(3,True),lambda a:a[0].__setitem__(12,4),lambda a:a[-1].__setitem__(4,3),lambda a:a[3].__setitem__(20,0xFFFF)]:
  a=deepcopy(rows);edit(a)
  try:check(a)
  except AssertionError:continue
  raise AssertionError('Accepted a mutated table')
 print('Tables agree. Rejected eight corrupted interval tables.')
 if '--rerun' in sys.argv:
  with tempfile.TemporaryDirectory() as d:
   exe=d+'/intervals'
   subprocess.run(['g++','-std=c++17','-O2','intervals.cpp','-o',exe],check=True)
   assert subprocess.check_output([exe])==Path('intervals.txt').read_bytes()
   for k in ['count40','profileaudit40','fiber40','checkfiber40','split40']:
    assert subprocess.check_output([sys.executable,'-B',k+'.py'])==Path(k+'.json').read_bytes(),k
    print(k,'reproduced')
if __name__=='__main__':main()
