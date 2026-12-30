from itertools import combinations, permutations, product
from math import gcd
from collections import defaultdict, Counter
V=tuple(range(4)); T=tuple(combinations(V,3)); signs=(1,-1,1,-1); O=(1,0)
# exact positive rays of Gaussian integers

def ph(z):
    a,b=z; d=gcd(abs(a),abs(b)); assert d; return a//d,b//d

def mul(x,y): return ph((x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]))
def inv(x): return x[0],-x[1]
def div(x,y): return mul(x,inv(y))
def prod(xs):
    z=O
    for x in xs:z=mul(z,x)
    return z

def power(x,s):return x if s==1 else inv(x)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def rawmul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def det(a,b,c):return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))
def frame(z):
    # unnormalised Bloch vectors (normalisers positive)
    return (2*z[0],2*z[1],1-z[0]**2-z[1]**2)
def edges(L):
    A={}; P={}
    for i,j in permutations(V,2):
        a=add(O,rawmul(L[j],inv(L[i])));b=add(L[j],neg(L[i]))
        if a==(0,0) or b==(0,0):return None
        A[i,j]=ph(a);P[i,j]=div(ph(b),ph(a))
    return A,P

def signatures(L):
    e=edges(L)
    if e is None:return None
    A,P=e
    out=[]
    for t in T:
        cyc=list(zip(t,t[1:]+t[:1],t[2:]+t[:2]))
        out.append(tuple(div(P[i,j],P[i,k]) for i,j,k in cyc)+(prod(A[i,j] for i,j,k in cyc),))
    return tuple(out)

def defect(S,bits):
    k=[O]*4;D=O
    for t,s,b,h in zip(T,signs,bits,S):
        h=tuple(inv(x) for x in h) if b else h
        for i,x in zip(t,h):k[i]=mul(k[i],power(x,s))
        D=mul(D,power(h[-1],s))
    return tuple(k)+(D,)

def rel(a,b,e,h):
    return tuple(div(inv(y) if h else y,inv(x) if e else x) for x,y in zip(a,b))
def allowed(A,B,x,y):
    return tuple(frozenset((e,h) for e,h in product(range(2),repeat=2) if rel(a,b,e,h)==rel(a,b,i,j)) for a,b,i,j in zip(A,B,x,y))

def run():
    Z=((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1),(2,0),(0,2))
    records=[]
    for zz in permutations(Z,3):
        L=((0,0),)+zz; vs=list(map(frame,L));
        if not any(det(*(vs[i] for i in t)) for t in T):continue
        S=signatures(L)
        if S is not None:records.append((L,S))
    # Uniform bit patterns cannot yield an obstruction by #754; search the remaining 14^2 per pair via exact defect joins.
    bits=tuple(b for b in product(range(2),repeat=4) if len(set(b))>1)
    index=defaultdict(list)
    for i,(L,S) in enumerate(records):
        for b in bits:index[defect(S,b)].append((i,b))
    print('ordered full-support rank-three lifts',len(records),'nonuniform records',sum(map(len,index.values())),'distinct defects',len(index),flush=True)
    # Square signatures: equality of oriented squares is equivalent to reality of the relative signature.
    # IDs permit fast exact comparisons without doing Gaussian arithmetic in the join.
    sqid={}; def_id=lambda x:sqid.setdefault(x,len(sqid))
    units=[]
    for L,S in records:
        units.append(tuple((def_id(tuple(mul(z,z) for z in h)),def_id(tuple(inv(mul(z,z)) for z in h)),all(z[1]==0 for z in h)) for h in S))
    count=0; patterns=Counter(); empty=0; witness=None
    for bucket in index.values():
        for (i,x),(j,y) in product(bucket,repeat=2):
            count+=1
            # if some orientation appears on three faces, it glues; still compute intersection independently
            mask=15
            for A,B,e,h in zip(units[i],units[j],x,y):
                c=2*e+h; m=1<<c
                if A[2]:m|=1<<(c^2)
                if B[2]:m|=1<<(c^1)
                if A[e]==B[h]:m|=1<<(c^3)
                mask &= m
                if not mask:break
            patterns[mask.bit_count()]+=1
            if not mask:
                a=allowed(records[i][1],records[j][1],x,y)
                assert not set.intersection(*(set(t) for t in a))
                empty+=1;witness=(records[i][0],records[j][0],x,y,a); print('first empty intersection at join candidate',count,flush=True);print('WITNESS',witness,flush=True);return witness
    print('equal-defect ordered pairs',count,'intersection sizes',sorted(patterns.items()),'empty',empty,flush=True)
    return witness
if __name__=='__main__':run()
