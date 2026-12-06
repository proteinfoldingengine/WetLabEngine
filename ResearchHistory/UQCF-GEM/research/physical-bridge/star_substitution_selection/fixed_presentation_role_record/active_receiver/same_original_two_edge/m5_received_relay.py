"""Original M5 forward of a received member, with a presentation and exact row control."""
import itertools,json,subprocess,sys
from pathlib import Path as FSPath
f=FSPath(sys.argv[1]).resolve()
for n,h in {'model.py':'a4a6407990c36084ab3b6e8e7da9022a4f9d63a8','mechanisms.py':'ab3541cba29d5e1ebd4fe6c56128daf020c1a81f'}.items():
    assert subprocess.check_output(['git','hash-object',str(f/n)],text=True).strip()==h
sys.path.insert(0,str(f))
from model import Path
from mechanisms import group_parts,group_core,balance_route,relocate
def groups(s): return [set(g) for g in group_parts(s)]
def cert(path,before,rec,k):
    src,dst,u=(rec[n] for n in ('source','destination','label'))
    backbone=set(group_core([g-{u} for g in before],3,False))
    assert len(before)==3 and sum(len(g-{u})-2 for g in before)==k-7
    for rows in path[rec['start']:rec['end']+1]:
        assert min(map(len,rows))>=3 and backbone<=set(rows)
        assert all(e in backbone or u in e for e in rows)
    before[src].remove(u);before[dst].add(u)
    assert set(group_core(before,3,False))=={e for e in path[rec['end']] if len(e)==3}
    assert all(len(e)==3 or len(e)==k for e in path[rec['end']])
def run(s):
    rows=group_core(groups(s),3,False)
    return rows,*balance_route(rows,dict(form='module',sizes=s,h=3,k=15))
def ev(records): return [(r['source'],r['destination'],r['label']) for r in records]
a,P,R=run([7,5,3]); b,Q,S=run([7,3,5])
perm={x:y for i,j in enumerate([0,2,1]) for x,y in zip(sorted(groups([7,3,5])[i]),sorted(groups([7,5,3])[j]))}
assert set(a)=={frozenset(perm[x] for x in e) for e in b}
assert ev(R)==[(0,1,0),(0,2,1),(1,2,0)]
assert [([0,2,1][i],[0,2,1][j],perm[u]) for i,j,u in ev(S)]==[(0,2,0),(0,2,1)]
for p,s,rs in ((P,[7,5,3],R),(Q,[7,3,5],S)):
    G=groups(s)
    for r in rs: cert(p,G,r,15)
r,t,z=R
carrier=z['slots']
at=z['start']
assert carrier==list(range(10))
assert sorted([sorted(P[at][i]) for i in carrier])==sorted(r['new_star'])
assert all(P[r['end']][i]==P[at][i] for i in carrier)
assert set(carrier)<=set(r['slots']) and all(set(a[i])<=groups([7,5,3])[0] for i in carrier)
G=groups([7,5,3])
for i,j,u in ev(R[:2]): G[i].remove(u);G[j].add(u)
prior=[set(g) for g in G]
full=frozenset(range(15)); c=carrier[0]
original=P[at][c]; assert P[at].count(original)==1
v=list(P[at]); v[c]=full
p=Path(v); temp=[set(g) for g in G]
try: relocate(p,temp,1,2,3,False,15)
except RuntimeError as x:
    assert isinstance(x.__cause__,StopIteration) and len(p.vertices)==1 and temp==prior
else: raise AssertionError('missing row was accepted')
pad=next(i for i,e in enumerate(P[at]) if e==full)
sw=list(P[at]); sw[c],sw[pad]=sw[pad],sw[c]
p=Path(sw)
rep=relocate(p,[set(g) for g in G],1,2,3,False,15)
assert rep['label']==0 and pad in rep['slots'] and c not in rep['slots']
assert sorted(map(sorted,p.last))==sorted(map(sorted,P[z['end']]))
assert sorted(map(sorted,sw))==sorted(map(sorted,P[at]))
assert P[-1]==Q[-1]
print(json.dumps(dict(stock_events=ev(R), stock_cuts=[r['end'] for r in R], swap_cuts=[r['end'] for r in S],
    carrier_slots=carrier, missing_refused=True, identical_return=True, substituted_slot=pad,
    edits=[len(P)-1,len(Q)-1]),sort_keys=True))
