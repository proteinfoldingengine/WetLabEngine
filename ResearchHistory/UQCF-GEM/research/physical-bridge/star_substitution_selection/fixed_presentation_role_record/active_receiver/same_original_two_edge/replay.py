from hashlib import sha1
from pathlib import Path
import json, sys

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'demos'/'v16.52-recursive-ternary-composition').is_dir())
V52=ROOT/'demos'/'v16.52-recursive-ternary-composition'
V25=ROOT/'demos'/'v16.25-pruning-refinement-closure'
sys.path[:0]=[str(V52),str(V25)]
import producer, verifier, engine

for fn, h in {'producer.py':'90108c926299ca7cb66dca6acc4530bafcdb4a7e','verifier.py':'93fb1a7f40e304fc8fd05767a086b912cf4288a6','engine.py':'e9c576a2590c8e16812f1b3fa0436111e3648f1c','coverage.py':'973244d0eb8a48bcb2464870377139cf4e9870c6'}.items():
    raw=((V25 if fn=='engine.py' else V52)/fn).read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==h

P=(0,5,6,1,2,3,4,7)
tree=((((),()),((),()),()),(((),()),((),())),((),()))
names=('Q','R','A','AX','AY','B','BX','BY','C','T','U','UX','UY','V','VX','VY','S','SX','SY')
idx={n:i for i,n in enumerate(names)}

def arm(high):
    hs=dict(Q=range(8), R=range(5), A=range(4), AX=(0,2), AY=(3,), B=range(4),
            BX=(2,1) if high else (2,), BY=(3,), C=(4,),
            T=(0,5,6,7),U=(0,5),UX=(0,),UY=(5,),V=(6,7),VX=(6,),VY=(7,),
            S=(1,7),SX=(7,) if high else (7,1), SY=(7,1))
    H=[sum(1<<i for i,n in enumerate(names) if z in hs[n]) for z in P]
    ch,parent,_=verifier.topology(tree)
    parents=tuple(parent.get(i,-1) for i in ch)
    ranks=verifier.profile_check(tree,8,H)
    _,_,expected=verifier.model(tree,ranks,8)
    trace=[]
    path=producer.normalize(H,tree,8,ranks,trace=trace)
    verdict=verifier.path_check(tree,8,ranks,path,H,expected)
    bits=lambda b:[i for i in ch if b>>i&1]
    labels=lambda b:[names[i] for i in bits(b)]
    owners=[[1<<i if row>>i&1 else 0 for i in ch] for row in H]
    keep=H[:]
    records={}
    moves=[]
    for j,(a,b) in enumerate(zip(path,path[1:]),1):
        z,=[r for r in range(8) if a[r]!=b[r]]
        v,=bits(a[z]^b[z])
        plus=bool(b[z]>>v&1)
        moves.append((names[v],P[z],plus))
        keep[z]&=b[z]
        if plus:
            assert owners[z][v]==0
        else:
            p=parent[v]
            cargo=owners[z][v]
            push=engine.push_between(parents,bits(a[z]),bits(b[z]),[owners[z][i] for i in bits(a[z])])
            if P[z]==1 and names[v] in ('B','R'):
                records[names[v]]=dict(step=j, receiver=names[p], packet=labels(cargo),
                     prior={r:labels(owners[k][p]) for k,r in enumerate(P)},
                     surface_before=[a[k] & sum(1<<idx[x] for x in ('Q','R','T','S')) for k in range(8)],
                     surface_after=[b[k] & sum(1<<idx[x] for x in ('Q','R','T','S')) for k in range(8)])
            assert (owners[z][p]&cargo)==0
            owners[z][p]|=cargo
            owners[z][v]=0
            assert tuple(owners[z][i] for i in bits(b[z]))==tuple(push)
        for r,row in enumerate(H):
            independent=[0]*len(ch)
            for birth in bits(row):
                i=birth
                while not (keep[r]>>i&1):
                    i=parent[i]
                independent[i]|=1<<birth
            assert independent==owners[r]
    return dict(totals=[row.bit_count() for row in H], ranks=ranks, terminal=path[-1],
      moves=moves,trace=trace,peaks=verdict,cuts=records,frames=path,
      Q={z:labels(owners[k][idx['Q']]) for k,z in enumerate(P)},
      S_home={names[i]:labels(owners[P.index(1)][i]) for i in (idx['S'],idx['SX'],idx['SY'])})

if __name__=='__main__':
    a,b=[arm(x) for x in (True,False)]
    for key in ('totals','ranks','terminal','peaks'):
        assert a[key]==b[key],key
    for step in ('B','R'):
        for k in ('receiver','prior','surface_before','surface_after'):
            assert a['cuts'][step][k]==b['cuts'][step][k],(step,k,a['cuts'][step],b['cuts'][step])
    assert a['cuts']['B']['packet']==['B','BX'] and b['cuts']['B']['packet']==['B']
    assert a['cuts']['R']['packet']==['R','A','B','BX'] and b['cuts']['R']['packet']==['R','A','B']
    assert a['Q'][1]==['Q','R','A','B','BX'] and b['Q'][1]==['Q','R','A','B']
    assert all(a['Q'][z]==b['Q'][z] for z in P if z!=1)
    assert a['S_home']['SX']==[] and b['S_home']['SX']==['SX']
    for x in (a,b):
        x['steps']=len(x['moves'])
        x['suffix_from_first_cut']=x.pop('moves')[x['cuts']['B']['step']-1:]
    print(json.dumps([a,b],indent=2))

