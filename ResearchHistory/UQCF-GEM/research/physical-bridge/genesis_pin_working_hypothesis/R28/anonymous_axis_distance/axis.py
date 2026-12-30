"""Exact six-assignment census. Standard Python 3 with assertions."""
from itertools import product, combinations, permutations
from fractions import Fraction as Q
from collections import Counter
import json

if not __debug__:
    raise RuntimeError('Enable assertions')
V=range(4)
faces=[sorted(set(V)-{k}) for k in V]
def bloch(x,y):
    n=x*x+y*y
    return (Q(2*x,1+n),Q(-2*y,1+n),Q(1-n,1+n))
U=[[bloch(*z) for z in g] for g in [
    [(0,0),(1,1),(1,-1),(0,2)],[(0,0),(2,0),(-1,1),(1,1)]]]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return tuple(a[i-2]*b[i-1]-b[i-2]*a[i-1] for i in range(3))
def vol(columns): return dot(cross(*columns[:2]),columns[2])
def move(x,a,b,reflect):
    if not reflect: return x
    z=cross(a,b)
    t=2*dot(z,x)/dot(z,z)
    return tuple(p-t*q for p,q in zip(x,z))
def cost(x,y):
    return (1-abs(dot(x,y)))/2
def patterns():
    # Class indices are local to a role. Class zero is shared or repeated.
    for i in V:
        yield {i:{k:j for j,k in enumerate(faces[i])}}
    for i,j in combinations(V,2):
        for k,l in product(faces[i],faces[j]):
            yield {i:{h:int(h==k) for h in faces[i]},j:{h:int(h==l) for h in faces[j]}}
def groups(pattern):
    return [{i:(i,pattern[i][k] if i in pattern else 0) for i in faces[k]} for k in V]
def validate(pts,G):
    for k,f in enumerate(G):
        for i,j in combinations(f,2):
            for b in range(2):
                assert dot(pts[f[i]][b],pts[f[j]][b])==dot(U[b][i],U[b][j])
        assert vol([pts[x][0] for x in f.values()])*vol([pts[x][1] for x in f.values()])>0
    for k in pts:
        for v in pts[k]: assert dot(v,v)==1
    # Coalescence even modulo joint sign would invalidate the equality pattern.
    for x,y in combinations(pts,2):
        if x[0]==y[0]:
            assert tuple(dot(u,v) for u,v in zip(pts[x],pts[y])) not in ((1,1),(-1,-1))
def distance(pts):
    return max(cost(u,v) for x,y in combinations(pts,2) if x[0]==y[0] for u,v in zip(pts[x],pts[y]))
def solve(G):
    common={(i,0) for i in V}
    represented={tuple(sorted((x[0],y[0]))) for f in G for x,y in combinations(set(f.values())&common,2)}
    if len(represented)==6:
        # Four classes jointly give the complete signed Grams. This alone
        # does NOT fix the phases on different faces.
        intact=[k for k,f in enumerate(G) if set(f.values())<=common]
        if len({k%2 for k in intact})!=1: return 'parity',[]
        root=intact[0]
        anchors=common
        parents=[(root,k) for k in V if k not in intact]
        mode='complete'
    else:
        links=[(i,j) for i,j in combinations(V,2) if len(set(G[i].values())&set(G[j].values()))==2]
        assert len(links)==3
        root=0
        anchors=set(G[root].values())
        reached={root}
        parents=[]
        while len(reached)<4:
            i,j=next((i,j) for i,j in links+[(b,a) for a,b in links] if i in reached and j not in reached)
            parents.append((i,j))
            reached.add(j)
        mode='tree'
    answers=[]
    for choices in product(range(2),repeat=len(parents)):
        pts={x:(U[0][x[0]],U[1][x[0]]) for x in anchors}
        # All new faces extend frames already in the global coordinates.
        # A global reflection in block 1 is applied at the end for odd roots.
        basis={root:U}
        for (i,j),c in zip(parents,choices):
            seen=set(G[j].values())&pts.keys()
            assert len(seen)==2
            a,d=sorted(x[0] for x in seen)
            if mode=='tree': assert seen==set(G[i].values())&set(G[j].values())
            basis[j]=[]
            for b in (0,1):
                ref=basis[i][b]
                bit=c^(b*((i^j)&1))
                basis[j].append([move(x,ref[a],ref[d],bit) for x in ref])
            for l,x in G[j].items():
                pair=tuple(B[l] for B in basis[j])
                assert x not in pts or pts[x]==pair
                pts[x]=pair
        if root%2:
            pts={x:(p,(-q[0],q[1],q[2])) for x,(p,q) in pts.items()}
        assert len(pts)==6
        validate(pts,G)
        answers.append((distance(pts),choices,parents,pts))
    return mode,answers

def run():
    records=[]
    modes=Counter()
    distances=Counter()
    for n,p in enumerate(patterns()):
        G=groups(p)
        mode,answers=solve(G)
        modes[mode]+=1
        row={'pattern':p,'mode':mode,'D2':[]}
        for q,c,t,d in answers:
            distances[q]+=1
            row['D2'].append(str(q))
            if q==Q(1,9):
                row['witness']={'choices':c,'parents':t,'coordinates':{
                    str(key):[[str(a) for a in v] for v in pair] for key,pair in sorted(d.items())}}
            # Permute role names at the comparison step.
            for perm in permutations(V):
                renamed={(perm[i],h):value for (i,h),value in d.items()}
                assert distance(renamed)==q
        records.append(row)
    assert modes=={'tree':16,'complete':10,'parity':32}
    assert min(distances)==Q(1,9) and distances[Q(1,9)]==4
    # Wrong parity control: native frames without the required reflections.
    signs=[vol([U[0][i] for i in f])*vol([U[1][i] for i in f])>0 for f in faces]
    assert signs==[True,False,True,False]
    # Eight classes if all axes stay fixed, by reversing block two on odd faces.
    G=[{i:(i,k%2) for i in f} for k,f in enumerate(faces)]
    pts={(i,s):(U[0][i],tuple((-1)**s*q for q in U[1][i])) for i,s in product(V,range(2))}
    assert set.union(*(set(f.values()) for f in G))==set(pts)
    validate(pts,G)
    assert len(pts)==8 and distance(pts)==0
    return {'modes':dict(modes),'squared_histogram':{str(k):v for k,v in sorted(distances.items())},
            'patterns':records}
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=1))
