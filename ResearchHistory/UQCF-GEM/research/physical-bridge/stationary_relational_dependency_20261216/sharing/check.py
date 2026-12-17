"""Sharing audit. Python 3.10+ standard library. Optional NumPy via --stress."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import log2, sqrt, log
from pathlib import Path
from subprocess import check_output
import runpy
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]
parent=root/"necessity"/"check.py"
assert sha256(parent.read_bytes()).hexdigest()=="4c738ab4223241d175b7bd2112ab3f623a3624b53b659b049574de24ad2ce47c"
target=parent.with_name("results.txt").read_text().split("NumPy |")[0]+"PASS\n"
assert check_output([sys.executable,"-B",str(parent)]).decode()==target
print("Prior necessity replay matched")
blocks=runpy.run_path(str(root/"boundary"/"check.py"))["blocks"]
sites=tuple(range(1,34))
edges=[(i,i+1) for i in sites[:-1] if i!=16]
L,R=sorted(blocks(sites,edges),key=len)
den=sum(i*i for i in sites)
weights={i:F(i*i,den) for i in sites}
a=sum(weights[i] for i in L)
b=1-a
m=a*b
assert (a,b)==(F(8,67),F(59,67))
triples=list(combinations(sites,3))

def H(probs):
    return -sum(float(z)*log2(float(z)) for z in probs if z>0)

def h(t):
    return H((t,1-t))

def independent(p):
    # Exact rank-one test for a finite classical joint distribution.
    X={x for x,_ in p}
    Y={y for _,y in p}
    assert sum(p.values())==1
    return all(p[i,j]==sum(p[i,k] for k in Y)*sum(p[k,j] for k in X)
               for i in X for j in Y)

def classical():
    # X and Y have no ordinary correlation. Both correlate with S.
    # Exact binary examples for every nonzero point of a finite grid.
    grid=0
    for i in range(1,22):
        for j in range(1,22):
            r,t=F(i,50),F(j,50)
            p={(x,s,y):(1+r*x*s+t*s*y)/8
               for x,s,y in product([-1,1],repeat=3)}
            assert min(p.values())>0 and sum(p.values())==1
            assert all(sum(p[x,s,y] for s in [-1,1])==F(1,4)
                       for x,y in product([-1,1],repeat=2))
            assert sum(x*s*v for (x,s,y),v in p.items())==r
            assert sum(y*s*v for (x,s,y),v in p.items())==t
            for mid in range(3):
                for val in [-1,1]:
                    pair={k[:mid]+k[mid+1:]:2*v for k,v in p.items() if k[mid]==val}
                    assert not independent(pair)
            grid+=1
    print("Binary common record | independent outer variables | all three conditional dependencies",grid)
    # Three labels. Each conditional mean distinguishes all labels.
    A=(-5,1,4)
    B=(1,-3,2)
    assert sum(A)==sum(B)==sum(i*j for i,j in zip(A,B))==0
    for k in range(1,51):
        r=F(k,600)
        f=[F(1,2)+r*z for z in A]
        g=[F(1,2)+r*z for z in B]
        assert len(set(f))==len(set(g))==3 and 0<min(f+g)<=max(f+g)<1
        pairs=[{(i,j):[1-x,x][i]*[1-y,y][j] for i,j in product(range(2),repeat=2)}
               for x,y in zip(f,g)]
        assert all(independent(v) for v in pairs)
        assert independent({key:sum(v[key] for v in pairs)/3 for key in pairs[0]})
    print("Ternary common record | ordinary and conditional outer independence",50)

def exact_graph():
    assert len(triples)==5456
    internal=set()
    for i,k in combinations(sites,2):
        if (i in L)!=(k in L):
            continue
        s,x=weights[i],weights[k]
        # Partial-transpose minor and determinant of the connected Pauli matrix.
        assert -s*x<0 and -16*s*s*x*x<0
        internal.add((i,k))
    assert len(internal)==256
    total=0
    for tri in triples:
        if not all(t in internal for t in combinations(tri,2)):
            continue
        total+=1
        for middle in tri:
            x,y=[weights[t] for t in tri if t!=middle]
            s=weights[middle]
            # Conditional information from the entropy of the ray on each subset.
            val=h(x+s)+h(y+s)-h(s)-h(x+y+s)
            assert val>0 and val>=4*float(x*y)/log(2)-1e-12
    assert total==1240
    print("Existing components | within-group pairs",len(internal),
          "| forced triples",total,"| product counterexamples",len(triples)-total)
    # Every possible missing cross equality would form a single component.
    for i,j in product(L,R):
        assert len(blocks(sites,edges+[(i,j)]))==1
    assert sum(weights.values())==1
    print("Stronger equality controls | single-component joins",len(L)*len(R),"| old cross zeros incompatible")
    # z-only and product examples have the very same diagonal distribution.
    z=m/2
    assert 0<z<m
    assert (m,b*b,a*a,m)==(b*a,b*b,a*a,a*b)
    for i,j in product(L,R):
        x=weights[i]/a
        y=weights[j]/b
        joint=x*y*m
        assert joint==weights[i]*weights[j] and x*y*z*z>0
    print("Same occupation statistics | nonzero two-lowering entries",len(L)*len(R),
          "| d",m,"| z",z,"| U=V=0")

def numeric():
    import numpy as np
    from functools import lru_cache
    def entropy(M):
        values=np.linalg.eigvalsh(M)
        assert min(values)>-1e-12 and abs(sum(values)-1)<1e-11
        return H(values[values>1.e-13])
    # In order A,S,B the shared bit is literally the middle tensor factor.
    for r in range(1,32):
        t=r/32
        for k in range(17):
            gamma=k/16*sqrt(t*(1-t))
            state=np.zeros((8,8))
            state[2,2]=t
            state[5,5]=1-t
            state[2,5]=state[5,2]=gamma
            tensor=state.reshape((2,)*6)
            expected=h(t)-h((1+sqrt((2*t-1)**2+4*gamma**2))/2)
            pairs=[]
            singles=[]
            for i in range(3):
                pair=np.trace(tensor,axis1=i,axis2=i+3).reshape(4,4)
                expected_pair=np.zeros((4,4))
                for bits,weight in [((0,1,0),t),((1,0,1),1-t)]:
                    bit1,bit2=bits[:i]+bits[i+1:]
                    expected_pair[2*bit1+bit2,2*bit1+bit2]=weight
                assert np.allclose(pair,expected_pair)
                pairs.append(entropy(pair))
                single=np.moveaxis(state.reshape((2,)*6),(i,i+3),(0,3)).reshape(2,4,2,4)
                singles.append(entropy(np.trace(single,axis1=1,axis2=3)))
            for j in range(3):
                assert abs(sum(pairs)-pairs[j]-singles[j]-entropy(state)-expected)<1.e-10
                assert (expected>1.e-10)==(k>0)
    print("NumPy | reciprocal-record states",31*17,"| pair marginals unchanged")
    # Check all triples from reductions of the two logical rays. Reducing
    # one group to any subset retains the fraction of its excitation weight.
    den_L=sum(i*i for i in L)
    den_R=den-den_L
    @lru_cache(None)
    def reduced_entropy(l,r,z):
        f=l/den_L
        g=r/den_R
        M=np.diag([(1-f*float(a))*(1-g*float(b)), (1-f*float(a))*g*float(b),
                   f*float(a)*(1-g*float(b)),f*g*float(m)])
        M[0,3]=M[3,0]=sqrt(f*g)*z
        return entropy(M)
    for z in [0.,float(m/2)]:
        def ent(subset):
            return reduced_entropy(sum(i*i for i in subset if i in L),
                                   sum(i*i for i in subset if i in R),z)
        all_positive=positive=zero=0
        for tri in triples:
            s3=ent(tri)
            vals=[]
            for mid in tri:
                i,j=[s for s in tri if s!=mid]
                value=ent((i,mid))+ent((mid,j))-ent((mid,))-s3
                predicted=(z!=0 or (i in L)==(j in L))
                if predicted:
                    assert value>1.e-12, (tri,mid,value)
                    positive+=1
                else:
                    assert abs(value)<1.e-11
                    zero+=1
                vals.append(value)
            all_positive+=int(min(vals)>1.e-12)
        assert all_positive==(5456 if z else 1240)
        print("NumPy |", "z=m/2" if z else "product","| triples all positive",all_positive,
              "| positive orientations",positive,"| zero",zero)
    # Check the strengthened equality control directly for all triples.
    for tri in triples:
        x,y,s=[weights[i] for i in tri]
        for u,v,w in [(x,y,s),(s,y,x),(x,s,y)]:
            assert h(u+w)+h(v+w)-h(w)-h(u+v+w)>0
    print("Stronger connected component | positive orientations",3*len(triples))

if __name__=="__main__":
    classical()
    exact_graph()
    if "--stress" in sys.argv:
        numeric()
    print("PASS")
