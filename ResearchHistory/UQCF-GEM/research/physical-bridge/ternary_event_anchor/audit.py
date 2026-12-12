"""Event-local anchor reduction in the inherited v16.53 ternary rule.
Executable source excerpt; source loss admission checked independently.
"""
import json,itertools,hashlib
from pathlib import Path
import producer as p
L=(); T=(L,(L,(L,L)),L); Q=(2,1,2); N=p.layout(T); PRE=(63,87,129)
P=tuple(range(3)); S,R,J=N[0]; B=N[R][1]
assert (S,R,J,B)==(1,2,7,4)

def profile(z,n):return [p.coordinate(z,c) for c in n if c]
def valid(z,n):
    assert all(m&1 for m in z)
    assert all(any(m>>v&1 for m in z) for v in range(len(n)))
    assert all(not(m>>v&1) or m>>i&1 for m in z for i,cs in enumerate(n) for v in cs)
def drop(z,s,c,n):
    assert z[s]>>c&1 and all(not(z[s]>>v&1) for v in n[c])
    w=list(z);w[s]&=~(1<<c);valid(w,n);return tuple(w)
def run(z,t,q,O):
    n=p.layout(t);tr=[];path=p.normalize(z,t,len(z),q,O,tr)
    for f in path:valid(f,n); assert sum(abs(a-b) for a,b in zip(profile(f,n),q))<=1
    assert all(sum((x^y).bit_count() for x,y in zip(a,b))==1 for a,b in zip(path,path[1:]))
    assert profile(path[-1],n)==list(q)
    return path,tr

def examine(z,O):
    path,tr=run(z,T,Q,O)
    an=next(e for e in tr if e['kind']=='anchor')
    stop=next(e['end'] for e in tr if e['kind']=='child_normalization' and e['child']==R)
    start=next(e['end'] for e in tr if e['kind']=='child_normalization' and e['child']==S)
    ranks=[p.coordinate(f,N[B]) for f in path[start:stop+1]]
    return dict(anchor=an['label'],pair=an['pair'],min_deep_rank=min(ranks),receiver_stage_rank_trace=ranks,receiver_stage_edits=stop-start,terminal=path[-1])

def main():
    assert profile(PRE,N)==list(Q)
    A=drop(PRE,1,S,N);B0=drop(PRE,0,S,N)
    assert A==(63,85,129) and B0==(61,87,129)
    # Same starting state, distinct legal source occurrences, each holds root cover fixed.
    cases=[]
    for O in itertools.permutations(P):
        pre,a,b=[examine(z,O) for z in (PRE,A,B0)]
        assert a['anchor']==0 and b['anchor']==1 and a['pair']==b['pair']==[0,1]
        assert (a['min_deep_rank'],b['min_deep_rank'])==(2,1)
        assert a['terminal']==b['terminal']==pre['terminal']
        assert pre['anchor']==next(j for j in O if j in (0,1))
        assert pre['min_deep_rank']==(2 if pre['anchor']==0 else 1)
        # Already-at-poststate control: no occurrence argument is consumed.
        assert examine(tuple(A),O)==a and examine(tuple(B0),O)==b
        cases.append(dict(order=O,pre=pre,after_remove1=a,after_remove0=b))
    # Preserve historical quiet control. Transport original address labels to DFS tree.
    T2=((L,L),L,L);N2=p.layout(T2);pmap=[0,1,4,5,2,3]
    def transport(z):return tuple(sum(1<<pmap[i] for i in range(6) if m>>i&1) for m in z)
    active,quiet=map(transport,[(1,23,47),(5,23,43)])
    z1,z2=drop(active,2,4,N2),drop(quiet,0,4,N2)
    assert z1==z2==transport((1,23,43))
    fixed=[]
    for O in itertools.permutations(P):
        x,tx=run(z1,T2,(2,2),O);y,ty=run(z2,T2,(2,2),O)
        assert x==y and tx==ty
        fixed.append(dict(order=O,writes=len(x)-1,receiver_changed=any((f[1]^z1[1])!=0 for f in x[1:]),anchor=next(e for e in tx if e['kind']=='anchor')))
    return dict(initial=PRE,after_remove1=A,after_remove0=B0,initial_profile=profile(PRE,N),after_profiles=[profile(A,N),profile(B0,N)],cases=cases,already_at_poststate_matches=12,fixed_control=fixed,source_excerpt_blob=hashlib.sha1(b'blob '+str(len(Path(p.__file__).read_bytes())).encode()+b'\0'+Path(p.__file__).read_bytes()).hexdigest(),scope='Original v16.53 functions excerpted unchanged for arity <=3; independently checked loss and path legality. Invoked normalizer on supplied poststate, no occurrence receipt consumed. No physical coupling or quiet pass.',native_bridge_status='NOT_DERIVED')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
