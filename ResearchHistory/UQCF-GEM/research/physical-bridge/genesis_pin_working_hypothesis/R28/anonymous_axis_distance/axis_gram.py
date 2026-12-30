"""Genesis Pin | F16/Q02-R28-ANONYMOUS-AXIS-DISTANCE
Prospective scope 3200a66d4dc43db1e75bb7b94793ddee67236ce6.
The two block templates and SPEC come from #768.
A string for role i gives its class index on each F_k, k increasing and k != i.
The graph joins two faces when they share two classes. No tree assumption.
Gram-only gluing for the six paired-class problem. Python 3.10+, no imports
from other research scripts. Input is the anonymous separate-list instance.
"""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import gcd, isqrt, prod
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError('Run without -O')

V = tuple(range(4))
E = tuple(combinations(V,2))
G = tuple({ij:Q(v,45) for ij,v in zip(E,vals)} for vals in
          ((-15,-15,-27,5,33,-15),(-27,-15,-15,-15,33,5)))
SIG = (-1,1)
FULL = (1,1,1,1)
NATIVE = (1,-1,1,-1)
def edge(i,j):
    return (i,j) if i<j else (j,i)


# Independent verification of the local signed-Gram and volume rule.
# Along i -> j -> k -> i, the product of the three chosen overlaps in one
# block is Tr(P_i P_k P_j) = (45 + a xy + b xz + c yz - i xyz d) / 180,
# with a,b,c in units of 1/45 and d the signed volume scaled by 45.
# Trial phase products must match the phase of this quotient for each of
# eight row choices. Conversely these triangles generate the cycle space
# of the complete tripartite row graph, so row phases can be recovered.
ONE = (1,0)
SPEC = ((ONE,ONE,ONE), (ONE,(1,-1),ONE), (ONE,ONE,ONE),
        ((3,-4),(2,1),(13,-9)), (ONE,(1,-1),(1,-1)),
        ((3,4),(13,-9),(2,1)))


def conj(z):
    return z[0],-z[1]


def ray(*factors):
    a,b=ONE
    for c,d in factors:
        a,b=a*c-b*d,a*d+b*c
    n=gcd(a,b)
    assert n
    return a//n,b//n


def phase_options(t,u,v):
    data=[ray(t),ray(t,u),ray(t,conj(v)),ray(t,u,conj(v))]
    return sorted({p for p in permutations(data) if ray(p[0],p[3])==ray(p[1],p[2])})


@lru_cache(None)
def radical(n):
    """sqrt(n) = scale * sqrt(squarefree)."""
    scale=1
    j=2
    while j*j<=n:
        while n%(j*j)==0:
            n//=j*j
            scale*=j
        j+=1
    return scale,n


def positive_phase(g,h,sg,sh,d,e,xyz,p):
    x,y,z=xyz
    a=45+g[0]*x*y+g[1]*x*z+g[2]*y*z
    b=45+h[0]*x*y+h[1]*x*z+h[2]*y*z
    # T(h) conjugate(T(g)) times conjugate(p), grouped by squarefree radical.
    terms=((1,a*b,0),(d*e,sg*sh,0),(d,0,x*y*z*b*sg),(e,0,-x*y*z*a*sh))
    real=Counter()
    imag=Counter()
    for n,r,i in terms:
        t,k=radical(n)
        real[k]+=t*(p[0]*r+p[1]*i)
        imag[k]+=t*(p[0]*i-p[1]*r)
    if any(imag.values()):
        return False
    # Nonzero real algebraic number, exact rational isolating intervals.
    scale=1
    while True:
        lower=upper=0
        for k,t in real.items():
            b=isqrt(k*scale*scale)
            lower+=t*b+min(t,0)
            upper+=t*b+max(t,0)
        if lower>0 or upper<0:
            return lower>0
        scale*=10


def local_check():
    patterns=[]
    counts=[]
    for k in V:
        opts=[phase_options(*spec) for ij,spec in zip(E,SPEC) if k not in ij]
        cycles=[]
        for ij,ik,jk in product(*opts):
            cycles.append([((1-2*i,1-2*j,1-2*l),
                            ray(ij[2*j+i],jk[2*l+j],conj(ik[2*l+i])))
                           for i,j,l in product(range(2),repeat=3)])
        source=[tuple(int(45*D[ij]) for ij in E if k not in ij) for D in G]
        def geometry(t,flags):
            a,b,c=(x*y for x,y in zip(t,flags))
            val=2025-a*a-b*b-c*c+Q(2*a*b*c,45)
            assert val.denominator==1 and val!=0
            return (a,b,c),int(val)
        hit=Counter()
        for s,t in product(product(SIG,repeat=3),repeat=2):
            g,d=geometry(source[0],s)
            h,e=geometry(source[1],t)
            if min(d,e)<0:
                continue
            for sg,sh in product(SIG,repeat=2):
                for cycle in cycles:
                    if all(positive_phase(g,h,sg,sh,d,e,xyz,p) for xyz,p in cycle):
                        assert s==t and prod(s)==1 and sg==sh
                        hit[s,sg]+=1
        assert len(hit)==8
        patterns.append(len(hit))
        counts.append(sum(hit.values()))
    print('Local projected geometries',patterns,'including phase placements',counts)
    assert counts==[16,8,8,8]


def partitions():
    # Each string labels appearances in order of increasing omitted role.
    for labels in product(('000','001','010','011','012'),repeat=4):
        if sum(len(set(s)) for s in labels)!=6:
            continue
        f=[[] for k in V]
        roles=[]
        for i,s in enumerate(labels):
            for k,char in zip((h for h in V if h!=i),s):
                f[k].append(len(roles)+int(char))
            roles += [i]*len(set(s))
        yield labels,tuple(roles),tuple(tuple(face) for face in f)


@lru_cache(None)
def terms(n):
    return tuple((p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2)))
                 for p in permutations(range(n)))


def det(M,rows,cols=None):
    if cols is None:
        cols=rows
    return sum(s*prod(M[v][cols[p[i]]] for i,v in enumerate(rows))
               for p,s in terms(len(rows)))


def gram(M, triple):
    u,v,w=triple
    a,b,c=M[u][v],M[u][w],M[v][w]
    return 1-a*a-b*b-c*c+2*a*b*c


def signs(roles,F,counts):
    edges=sorted(set(p for f in F for p in combinations(f,2)))
    nodes=range(6)
    # Gauge simultaneous row signs on a spanning tree of measured edges.
    tree=[]
    seen={0}
    while len(seen)<6:
        p=next(p for p in edges if len(seen.intersection(p))==1)
        tree.append(p)
        seen.update(p)
    free=[p for p in edges if p not in tree]
    for ss in product(SIG,repeat=len(free)):
        flag={**dict.fromkeys(tree,1),**dict(zip(free,ss))}
        if any(prod(flag[p] for p in combinations(f,2))!=1 for f in F):
            continue
        counts['face-sign orbits']+=1
        mats=[[[Q(1) if i==j else None for j in nodes] for i in nodes] for d in G]
        for i,j in edges:
            for M,d in zip(mats,G):
                M[i][j]=M[j][i]=flag[i,j]*d[edge(roles[i],roles[j])]
        # Four mutually measured vertices must have Gram determinant zero.
        if any(det(M,B)!=0 for B in combinations(nodes,4)
               if all(p in flag for p in combinations(B,2)) for M in mats):
            counts['K4 determinant rejections']+=1
            continue
        counts['surviving sign orbits']+=1
        assert all(x==1 for x in flag.values())
        yield mats


def order_gluing(M,F):
    # Pick *any* measured triangle as base. A new class needs two measured
    # links to old classes and an old measured triangle containing this pair.
    old=list(F[0])
    plan=[]
    while len(old)<6:
        new,a,b,c=next((x,i,j,k) for x in range(6) if x not in old
                       for i,j in combinations(old,2) for k in old if k not in (i,j)
                       if all(M[u][v] is not None for u,v in [(x,i),(x,j),(i,j),(i,k),(j,k)]))
        plan.append((new,a,b,c,tuple(old)))
        old.append(new)
    return plan


def positive_root(q):
    assert q>0
    r=Q(isqrt(q.numerator),isqrt(q.denominator))
    assert r*r==q
    return r


def complete(M,plan,F):
    # Rank-three Gram completions. No 3-vectors or reflection matrices.
    if not plan:
        assert all(M[i][j] is not None for i,j in combinations(range(6),2))
        orient=tuple(1 if det(M,F[0],f)>0 else -1 for f in F)
        assert all(det(M,F[0],f)**2==gram(M,F[0])*gram(M,f) for f in F)
        yield M,orient
        return
    x,a,b,c,old=plan[0]
    d=M[a][b]
    minor=1-d*d
    A=(M[x][a]-d*M[x][b])/minor
    B=(M[x][b]-d*M[x][a])/minor
    # Orthogonal complement of span(a,b) has dimension one. Residual scalar
    # relative to the known third vector c is ±sqrt(det(abx)/det(abc)).
    scale=positive_root(gram(M,(a,b,x))/gram(M,(a,b,c)))
    C=(M[c][a]-d*M[c][b])/minor
    D=(M[c][b]-d*M[c][a])/minor
    for z in (scale,-scale):
        dots={y:A*M[a][y]+B*M[b][y]+z*(M[c][y]-C*M[a][y]-D*M[b][y])
              for y in old}
        if any(M[x][y] is not None and M[x][y]!=v for y,v in dots.items()):
            continue
        N=[row[:] for row in M]
        for y,g in dots.items():
            N[x][y]=N[y][x]=g
        yield from complete(N,plan[1:],F)


def costs(roles,M,N):
    same=[(i,j) for i,j in combinations(range(6),2) if roles[i]==roles[j]]
    # Distinct class representatives can NEVER be equal modulo joint reversal.
    if any(abs(M[i][j])==1 and M[i][j]==N[i][j] for i,j in same):
        return None
    dots=[(roles[i],i,j,M[i][j],N[i][j]) for i,j in same]
    dist=tuple(max((1-abs(A[i][j]))/2 for i,j in same) for A in (M,N))
    return dist,dots


def classify(F):
    H=[(i,j) for i,j in E if len(set(F[i])&set(F[j]))==2]
    degree=tuple(sorted(Counter(v for ij in H for v in ij).values()))
    return { (1,1,1,3):'star', (1,1,2,2):'path', (1,1,1,1):'matching',
            (1,1,2):'wedge', (2,2,2):'triangle'}[degree]


def controls():
    # Rank-three native Grams are PSD, and a freely chosen global orientation
    # in the two blocks gives the positive volume product at F_0.
    G4,H4=([ [Q(1) if i==j else d[edge(i,j)] for j in V] for i in V] for d in G)
    f=[tuple(i for i in V if i!=k) for k in V]
    assert all(det(M,V)==0 and all(abs(M[i][j])<1 for i,j in E)
               and all(gram(M,x)>0 for x in f) for M in (G4,H4))
    raw=tuple(1 if det(G4,f[0],x)*det(H4,f[0],x)>0 else -1 for x in f)
    assert raw==NATIVE and raw!=FULL
    # With all axes common: independent axis signs in either block are only
    # vertex switches of the complete template by the four-vector determinant.
    for M in (G4,H4):
        zero=[]
        for flags in product(SIG,repeat=6):
            A=[row[:] for row in M]
            for (i,j),t in zip(E,flags):
                A[i][j]=A[j][i]=M[i][j]*t
            if det(A,V)==0:
                zero.append(flags)
        assert set(zero)=={tuple(v[i]*v[j] for i,j in E) for v in product(SIG,repeat=4)}
    # Each face then needs a constant relative switch since no edge dot
    # vanishes. The second-block switches +,-,+,- or the global opposite
    # repair the parity and yield two matchings of the same axes at each role.
    toggles=[s for s in product(SIG,repeat=4) if len({a*b for a,b in zip(s,raw)})==1]
    assert len(toggles)==2
    for ss in toggles:
        assert all({ss[k] for k in V if i!=k}==set(SIG) for i in V)
        assert all(Q(1-abs(ss[k]*ss[h]),2)==0 for k,h in E)
    print('Wrong-parity control',raw,'common-axis sign options',toggles,
          'common-axis count 8, Dmax squared 0')
    # Check commutation with the full block algebra on its matrix-unit basis
    # and identity action on every matrix unit of the full 4x4 algebra.
    rho=[Q(i,8) for i in (3,3,1,1)]
    assert sum(rho)==1 and min(rho)>0
    for i,j in product(V,repeat=2):
        if i//2==j//2:
            assert rho[i]-rho[j]==0
        for a,b in product(V,repeat=2):
            assert int(a==i)*int(j==b)==int((a,b)==(i,j))
    print('Full density commutes with all 8 block units. Identity fixes all 16 matrix units.')


def permute(roles,F,M,N,dist):
    # Relabel projected geometry and transported templates, including odd
    # reorderings of each face. Pre-projection phase placements are not rerun.
    for p in permutations(V):
        r=tuple(p[v] for v in roles)
        faces=[None]*4
        for k,f in enumerate(F):
            faces[p[k]]=tuple(sorted(f,key=lambda i:r[i]))
        for A,d in zip((M,N),G):
            transported={edge(p[i],p[j]):v for (i,j),v in d.items()}
            for k,f in enumerate(faces):
                assert tuple(r[i] for i in f)==tuple(v for v in V if v!=k)
                assert all(A[i][j]==transported[r[i],r[j]] for i,j in combinations(f,2))
        assert all(det(M,faces[0],f)*det(N,faces[0],f)>0 for f in faces)
        assert costs(r,M,N)[0]==dist
    return 24


def main():
    local_check()
    controls()
    counts=Counter()
    spectra=Counter()
    winners={}
    rows=[]
    kinds=Counter()
    accepted=Counter()
    nkeys=Counter()
    for labels,roles,F in partitions():
        kind=classify(F)
        kinds[kind]+=1
        row=[]
        for mats in signs(roles,F,counts):
            if any(all(mats[0][u][v] is not None for u in f for v in h) and det(mats[0],f,h)*det(mats[1],f,h)<0 for f,h in combinations(F,2)):
                counts["incompatible intact faces"]+=1
                continue
            plan=order_gluing(mats[0],F)
            blocks=[list(complete(M,plan,F)) for M in mats]
            for (M,p),(N,q) in product(*blocks):
                counts['complete block pairs']+=1
                if p!=q:
                    counts['wrong parity']+=1
                    continue
                counts['matching parity']+=1
                result=costs(roles,M,N)
                if not result:
                    counts['collapsed classes']+=1
                    continue
                dist,dots=result
                counts["role relabel checks"]+=permute(roles,F,M,N,dist)
                row.append((max(dist),dist,dots,p,M,N))
                spectra[max(dist)]+=1
                nkeys[kind]+=1
        if row:
            accepted[kind]+=1
            rows.append((labels,kind,len(row),min(a[0] for a in row)))
            best=min(row,key=lambda v:v[0])
            if kind not in winners or winners[kind][0]>best[0]:
                winners[kind]=(best[0],labels,roles,F,best[1:])
    print('Patterns',dict(kinds),'accepted',dict(accepted),'valid paired Grams',dict(nkeys))
    print('Enumeration',dict(counts))
    print('Dmax squared distribution', {str(d):spectra[d] for d in sorted(spectra)})
    assert sum(kinds.values())==58 and sum(accepted.values())==26
    assert nkeys=={'star':32,'path':96,'wedge':32,'matching':8}
    assert counts["wrong parity"]==1016 and sum(spectra.values())==168
    assert min(spectra)==Q(1,9) and spectra[Q(1,9)]==4
    print('Sharp Dmax = 1/3, four attaining paired Grams')
    for labels,kind,n,v in rows:
        print(labels,kind,n,v)
    for kind,(score,labels,roles,F,(dist,dots,p,M,N)) in winners.items():
        print(kind,labels,roles,F,p,score,list(map(str,dist)))
        print('dots',[(r,i,j,str(x),str(y)) for r,i,j,x,y in dots])
        if score==min(spectra):
            print('BEST')
            for matrix in (M,N):
                for line in matrix:
                    print(*line)


if __name__=='__main__':
    main()
