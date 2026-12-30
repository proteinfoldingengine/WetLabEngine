"""New bounded coordinator checks of archived X47-X49, not original campaigns."""
from itertools import combinations, permutations
from math import comb, factorial
from fractions import Fraction
from random import Random
import json

def masks(n,k):
    return [sum(1<<i for i in c) for c in combinations(range(n),k)]
def hit(k,roots):
    return all(k&r for r in roots)
def rotate(x,m):
    return ((x<<1)|(x>>(m-1)))&((1<<m)-1)
def old_new(m,d):
    full=(1<<m)-1
    W=[sum(1<<((t+j)%m) for j in range(4)) for t in range(m)]
    omitted=set(W[::2])
    J=[j for j in masks(m,4) if j not in omitted]
    A=[full^j for j in J for _ in range(d)]
    # Proof orientation sends physical labels forward in owner role, so destination
    # support in physical labels is inverse-rotated, rather than forward-rotated.
    C=[full^rotate_inv(j,m) for j in J for _ in range(d)]
    return W,J,A,C
def rotate_inv(x,m): return (x>>1)|((x&1)<<(m-1))

def x47():
    out=[]
    for m in (8,10,12,14):
        for d in (1,2,4):
            W,J,A,C=old_new(m,d)
            pair=masks(m,2)
            all4=masks(m,4)
            covers={k for k in all4 if hit(k,A)}
            assert covers==set(W[::2])
            assert not any(hit(k,A) for k in masks(m,3))
            assert not any(hit(k,C) for k in covers)
            bad=[sum(not (k&r) for r in A) for k in W]
            beta=sum(x>0 for x in bad); gamma=sum(bad)
            rho=min(sum(not (k&r) for r in A) for k in pair)
            assert (beta,gamma,rho)==(m//2,d*m//2,d*(comb(m-2,2)-2))
            out.append(dict(m=m,d=d,roots=len(A),beta=beta,Gamma=gamma,rho=rho))
    return out

def actual_old_new_witnesses(A,C,pairs):
    return [(set(i for i,a in enumerate(A) if not a&b),set(i for i,c in enumerate(C) if not c&b)) for b in pairs]

def x48():
    rng=Random(471849)
    out=[]
    for m in (8,10,12):
        W,J,A,C=old_new(m,1)
        R=[J.index(w) for w in W[1::2]]
        # Every cyclic restriction has a usable ascent, not every arbitrary
        # total order is lower-safe. Exhaust all odd-root order restrictions.
        ascents=0
        for perm in permutations(R):
            pos={r:i for i,r in enumerate(perm)}
            assert any(pos[R[j-1]]<pos[R[j]] for j in range(len(R)))
            ascents+=1
        pairs=masks(m,2)
        witnesses=actual_old_new_witnesses(A,C,pairs)
        assert all(o and t for o,t in witnesses)
        for trial in range(100):
            order=list(range(len(A))); rng.shuffle(order)
            pos={i:p for p,i in enumerate(order)}
            if all(o&t or min(pos[i] for i in t)<max(pos[i] for i in o) for o,t in witnesses): break
        else: raise AssertionError('no lower-safe seed order')
        t=next(t for t in range(0,m,2) if pos[J.index(W[(t-1)%m])]<pos[J.index(W[(t+1)%m])])
        km,kp=W[t],W[(t-1)%m]
        U=[i for i,a in enumerate(A) if not kp&a]
        V=[i for i,c in enumerate(C) if not km&c]
        assert U==[J.index(W[(t-1)%m])] and V==[J.index(W[(t+1)%m])]
        assert hit(km,A) and hit(kp,C)
        assert pos[U[0]] < pos[V[0]]
        roots=A[:]; steps=0; floor=m-4
        def check():
            assert min(x.bit_count() for x in roots)>=floor
            assert all(not hit(b,roots) for b in pairs)
            assert hit(km,roots) or hit(kp,roots)
        check()
        for i in order:
            for bit in masks(m,1):
                if C[i]&bit and not A[i]&bit: roots[i]|=bit; steps+=1; check()
            for bit in masks(m,1):
                if A[i]&bit and not C[i]&bit: roots[i]^=bit; steps+=1; check()
        assert roots==C and steps==sum((a^c).bit_count() for a,c in zip(A,C))
        out.append(dict(m=m,odd_orders=ascents,roots=len(A),primitive_toggles=steps,seed_trials=trial+1))
    return out

def x49_case(A,C,F,n):
    r=len(A); full=(1<<r)-1
    uv=[(sum(1<<i for i,a in enumerate(A) if not k&a),sum(1<<i for i,c in enumerate(C) if not k&c)) for k in F]
    covers=lambda D: any(U&D==U and V&D==0 for U,V in uv)
    for D in range(1<<r):
        roots=[C[i] if D>>i&1 else A[i] for i in range(r)]
        assert covers(D)==any(hit(k,roots) for k in F)
    theta=Fraction(0)
    for p in range(r+1):
        N=0
        for size in range(1,len(F)+1):
            for S in combinations(uv,size):
                U=V=0
                for u,v in S: U|=u; V|=v
                free=r-U.bit_count()-V.bit_count(); needed=p-U.bit_count()
                if not U&V and 0<=needed<=free: N+=(-1)**(size+1)*comb(free,needed)
        direct=sum(covers(D) for D in masks(r,p))
        assert N==direct
        theta+=1-Fraction(N,comb(r,p))
    witnesses=actual_old_new_witnesses(A,C,masks(n,2))
    assert all(o and t for o,t in witnesses)
    psi=sum((Fraction(1,comb(len(o)+len(t),len(o))) for o,t in witnesses if not o&t),Fraction(0))
    def z(order):
        pos={i:j for j,i in enumerate(order)}
        lower=sum(max(pos[i] for i in o)<min(pos[i] for i in t) for o,t in witnesses if not o&t)
        upper=0; D=0
        for i in (*order,None):
            upper+=not covers(D)
            if i is not None: D|=1<<i
        # Check interval criterion independently against each concrete prefix.
        for U,V in uv:
            L=max((pos[i]+1 for i in range(r) if U>>i&1),default=0)
            R=min((pos[i] for i in range(r) if V>>i&1),default=r)
            D=0
            for p,i in enumerate((*order,None)):
                assert (L<=p<=R)==(U&D==U and V&D==0)
                if i is not None: D|=1<<i
        return lower+upper
    values={p:z(p) for p in permutations(range(r))}
    J=psi+theta
    assert J==Fraction(sum(values.values()),factorial(r))
    if J<1:
        prefix=()
        while len(prefix)<r:
            def mean(p):
                vals=[v for o,v in values.items() if o[:len(p)]==p]
                return Fraction(sum(vals),len(vals))
            v=mean(prefix)
            prefix+= (next(i for i in range(r) if i not in prefix and mean(prefix+(i,))<=v),)
        assert values[prefix]==0
    return J,len(values)
def x49():
    rng=Random(49); n=6; fours=masks(n,4)
    is4=lambda roots: not any(hit(k,roots) for k in masks(n,3)) and any(hit(k,roots) for k in fours)
    cases=[([1,2,4,8],[1,2,4,16],[15,23]),
           ([1,34,4,8],[17,32,4,8],[15,60])]  # nonzero exact J=5/6 relay
    # Fixed three anchor roots and two changing roots give exact-four endpoints
    # whenever the two remaining supports have an outside-anchor shared label.
    # Retain only candidate pairs satisfying the actual exact-four condition.
    while len(cases)<31:
        A=[1,2,4]+[rng.randrange(1,64) for _ in range(2)]
        C=[1,2,4]+[rng.randrange(1,64) for _ in range(2)]
        if not is4(A) or not is4(C): continue
        F=rng.sample(fours,rng.randrange(1,5))
        cases.append((A,C,F))
    checked=passing=nonzero=orders=0; examples=[]
    for A,C,F in cases:
        assert is4(A) and is4(C)
        J,num=x49_case(A,C,F,n); checked+=1; orders+=num
        if J<1: passing+=1
        if 0<J<1: nonzero+=1
        if len(examples)<3: examples.append(str(J))
    assert examples[0]=='0' and examples[1]=='5/6' and nonzero>=1
    # The single-copy endpoints are both exact-four with three common anchors.
    # Two distinct labelled copies, one still old and one already new, add the
    # fourth and fifth compulsory singleton constraints. Block prefix bound fails.
    A=[1,2,4,8]; C=[1,2,4,16]
    assert is4(A) and is4(C)
    both=[1,2,4,8,16]
    assert not any(hit(k,both) for k in fours)
    assert hit(31,both)
    return dict(cases=checked,orders=orders,strict_bound_cases=passing,nonzero_strict_cases=nonzero,
                sample_J=examples,copy_coexistence_tau=5)

if __name__=='__main__':
    print(json.dumps(dict(x47=x47(),x48=x48(),x49=x49()),sort_keys=True,indent=2))
