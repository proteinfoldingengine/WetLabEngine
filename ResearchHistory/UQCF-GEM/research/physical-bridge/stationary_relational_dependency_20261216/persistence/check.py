"""Exact checks of the global reversibility / relation preservation test.
Python 3.10+ standard library only. No sampling or numerical rank tolerances.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
from hashlib import sha256
import sys
if not __debug__:
    raise RuntimeError('Assertions required')

parent=Path(__file__).resolve().parents[1]/'boundary'/'check.py'
assert sha256(parent.read_bytes()).hexdigest()=='1f249a25e5c704c3e1490f9304fd35216d7538c9f097606e743687fad8970deb'
sys.path.insert(0,str(parent.parent))
from check import blocks,support

ids=list(range(1,34))
edges=[(i,i+1) for i in ids[:-1] if i!=16]
L,R=map(sorted,sorted(blocks(ids,edges),key=len))
n={i:Q(i*i,sum(k*k for k in ids)) for i in ids}
a=sum(n[i] for i in L)
b=sum(n[j] for j in R)
assert (a,b)==(Q(8,67),Q(59,67))
rays=support(L,R)
strings=[m for ray in rays for m in ray]
assert len(strings)==len(set(strings))==306
ML=sum(1<<i for i in L)

def flip(k,m,powers):
    # Phase in units of pi/4. Left flip is ordinary. Right Y_j has an
    # opposite phase for each direction, so the second application cancels.
    sign=1 if m>>k&1 else -1
    phase=sign*sum(powers[i] for i in L if m>>i&1) if k in R else 0
    return m^(1<<k),phase%8

def first_test():
    # On the independent ray mixture the two right-j sectors have weights
    # n_j and 1-n_j. One left coefficient is i, all others are 1.
    powers={i:2*int(i==L[0]) for i in L}
    for j in R:
        for m in strings:
            t,z=flip(j,m,powers)
            s,h=flip(j,t,powers)
            assert s==m and (z+h)%8==0
            assert (m&ML)==(t&ML)
        # Evaluate the normalized overlap of left sites 1,2 via integer
        # phases and the explicit four-sector input coefficients.
        overlap=Q(0)
        for vec,weight in zip(rays,[a*b,b*b,a*a,a*b]):
            norm=sum(v*v for v in vec.values())
            images=[]
            for i in L[:2]:
                image={}
                for m,v in vec.items():
                    s,t=flip(j,m,powers)
                    if s>>i&1:
                        image[s^(1<<i)]=(Q(v,i),t)
                images.append(image)
            f,g=images
            assert f.keys()==g.keys()
            for k,(v,t) in f.items():
                u,h=g[k]
                assert (h-t)%8 in (2,6)
                overlap+=weight*12529*v*u*(1 if (h-t)%8==2 else -1)/norm
        assert abs(overlap)==abs(1-2*n[j])<1
    print('Opposite flips',len(R),'| left 1,2 overlap for right 17',abs(1-2*n[17]))

def lower_rank(columns,p):
    # Sparse column elimination modulo p. A nonzero minor here certifies
    # a nonzero complex minor for the cyclotomic substitutions used below.
    piv={}
    for col in columns:
        v={k:x%p for k,x in col.items() if x%p}
        while v:
            lead=min(v)
            if lead not in piv:
                inv=pow(v[lead],-1,p)
                piv[lead]={k:x*inv%p for k,x in v.items()}
                break
            f=v[lead]
            for k,x in piv[lead].items():
                y=(v.get(k,0)-f*x)%p
                if y:
                    v[k]=y
                else:
                    v.pop(k,None)
    return len(piv)

def ranks(phases,p,root,step):
    # Stack actions on four unnormalized rays, which span the occupied
    # support. Use the fixed generators I, N_i, A_i, A_i^dagger (and B_j).
    cols=[{} for _ in range(100)]
    for r,vec in enumerate(rays):
        for m,x in vec.items():
            c=x*pow(root,phases[m],p)%p
            cols[0][r,m]=c
            for i in ids:
                z=step*(m&ML).bit_count() if i in R else 0
                if m>>i&1:
                    cols[i][r,m]=c
                    cols[33+i][r,m^(1<<i)]=c*pow(root,z,p)%p
                else:
                    cols[66+i][r,m^(1<<i)]=c*pow(root,-z,p)%p
    return lower_rank(cols[34:67],p),lower_rank(cols,p)

def loops():
    # 3 has order 8 modulo 41, satisfying the cyclotomic polynomial x^4+1.
    assert pow(3,4,41)==40
    powers={i:1 for i in L}
    pairs=list(zip(L,R))
    phases={m:0 for m in strings}
    print('Loops | lowering rank | extended rank | nullity')
    for count in range(17):
        if count:
            i,j=pairs[count-1]
            for m in strings:
                s,z=m,0
                for k in (j,i,j,i):
                    s,t=flip(k,s,powers)
                    z+=t
                expected=(1-2*((m>>i)&1))*(1-2*((m>>j)&1))
                assert s==m and (z-expected)%8==0
                phases[m]=(phases[m]+z)%8
        base=phases[0]
        # Remove the respective single-ray phases before checking signs.
        for i,j in product(L,R):
            diff=phases[(1<<i)|(1<<j)]+base-phases[1<<i]-phases[1<<j]
            assert diff%8==4*int((i,j) in pairs[:count])
        d=min(count+1,len(L))+min(count+1,len(R))
        x,y=ranks(phases,41,3,1)
        assert (x,y)==(d,67+d)
        if count in (0,1,4,8,15,16):
            print(count,x,y,33-x)
    # Check the same state after applying the inverse of the diagonal word.
    for i,j in reversed(pairs):
        for m in strings:
            s,z=m,0
            for k in (i,j,i,j):
                s,t=flip(k,s,powers)
                z+=t
            assert s==m
            phases[m]=(phases[m]+z)%8
    assert not any(phases.values())
    assert ranks(phases,41,3,1)==(2,69)
    print('Four-flip words, occupied strings checked',len(pairs)*len(strings))

def without_matching():
    # The control uses ranks of single occupations and no group inputs.
    order=sorted(ids,key=n.get)
    w={i:order.index(i)+1 for i in ids}
    phase={m:sum(w[i] for i in ids if m>>i&1)**2%34 for m in strings}
    # 3^3 mod 103 is a primitive 34th root. p=103 exceeds all site indices.
    p=103
    root=pow(3,3,p)
    assert pow(root,17,p)==p-1 and pow(root,2,p)!=1
    assert all((phase[(1<<i)|(1<<j)]-phase[1<<i]-phase[1<<j]-2*i*j)%34==0
               for i,j in product(L,R))
    for i,k in combinations([0]+L,2):
        assert sorted((i-k)*j%17 for j in R)==list(range(17))
    # Ordinary lowering operators for this separate control.
    assert ranks(phase,p,root,0)==(33,100)
    assert ranks({m:-phase[m] for m in strings},p,root,0)==(33,100)
    assert ranks({m:0 for m in strings},p,root,0)==(2,69)
    print('No pairing | ranks 33 and 100 | Gram lower bound',17*min(n.values()))

if __name__=='__main__':
    first_test()
    loops()
    without_matching()
    print('PASS')
