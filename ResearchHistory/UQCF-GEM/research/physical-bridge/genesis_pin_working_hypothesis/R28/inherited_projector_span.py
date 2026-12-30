"""Ref250 fixed-source projective span test; no new samples or archive execution."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
import hashlib, struct
import numpy as np

N=9
pairs=list(combinations(range(3),2))
ij=[(i,j) for i in range(N) for j in range(i,N)]
trace=[(2 if i<3 else 1) if i==j else 0 for i,j in ij]
def integerize(q):
    v=[F(a) for z in q for a in z]
    den=lcm(*(x.denominator for x in v))
    return [(int(v[2*i]*den),int(v[2*i+1]*den)) for i in range(3)]
def token(q):
    n=sum(a*a+b*b for a,b in q)
    assert n>0
    y=[6*(a*a+b*b)-n for a,b in q]
    for i,j in pairs:
        a,b=q[i];c,d=q[j]
        y.extend([6*(a*c+b*d),6*(b*c-a*d)])
    return y,n
def row(q):
    y,n=token(q)
    return [y[i]*y[j]*(1 if i==j else 2) for i,j in ij]
def rank(A,p):
    # Row elimination, integer finite field.
    B=[[x%p for x in r] for r in A]
    k=0
    for j in range(len(B[0])):
        a=next((a for a in range(k,len(B)) if B[a][j]),None)
        if a is None:continue
        B[k],B[a]=B[a],B[k]
        c=pow(B[k][j],-1,p)
        B[k]=[(x*c)%p for x in B[k]]
        for i in range(k+1,len(B)):
            if B[i][j]:
                c=B[i][j]
                B[i]=[(x-c*y)%p for x,y in zip(B[i],B[k])]
        k+=1
        if k==len(B):break
    return k
def rank2(A,p):
    # Incremental column-span basis: independent algorithm and transposed orientation.
    basis={}
    for v in zip(*A):
        v=[x%p for x in v]
        for i in sorted(basis):
            c=v[i]
            if c:v=[(a-c*b)%p for a,b in zip(v,basis[i])]
        i=next((i for i,a in enumerate(v) if a),None)
        if i is not None:
            c=pow(v[i],-1,p);basis[i]=[(x*c)%p for x in v]
    return len(basis)
def qv(v):return [(a,0) for a in v]
special=list(map(qv,[(1,1,0),(1,0,1),(0,1,0),(0,0,1),(1,0,0),(0,1,1)]))
mask=lambda q,i:[z if j!=i else (0,0) for j,z in enumerate(q)]
C=0
def check(x):
    global C
    assert x
    C+=1

# Complete non-inherited trace control; exact integer row identity.
complete=[]
for i,j in pairs:
    for val in ((1,0),(-1,0),(0,1),(0,-1)):
        q=[(0,0)]*3;q[i]=(1,0);q[j]=val;complete.append(row(q))
check([sum(r[k] for r in complete) for k in range(45)]==[72*t for t in trace])
primes=(1000000007,1000000009)
for p in primes:
    check(rank(complete,p)==rank(complete+[trace],p))
    check(rank2(complete,p)==rank(complete,p))
print("12-ray tight-frame control: exact sum row = 72 trace row; trace identifiable")

rng=np.random.default_rng(355358)
# Prior exact archived source-rule reconstruction digests (not original runtime bits).
expected=[
"91c9bfc6368f4572ada0d9692afb8698db2ec7a2b08e4d5c26670384473b60f6",
"a8a84c8bfe01f8c33a1de551940a0ba741e4572c2fe6b973c28a325d195f9d21",
"660922e67debeb1db0e8d42ca8185b5dcc2b669d156906fd64ef15096e1179cf",
]
print("numpy",np.__version__,"seed 355358; exact binary-rational reconstruction")
for case,expected_digest in zip(("original_raw","altered_raw","transported"),expected):
    full=[]; xu=[]; uz=[]; raw=[]
    for _ in range(16):
        re=rng.normal(size=3);im=rng.normal(size=3)
        raw.extend((float(re[i]),float(im[i])) for i in range(3))
        q=integerize([(float(a),float(b)) for a,b in zip(re,im)])
        full.append(q);xu.append(mask(q,0));uz.append(mask(q,1))
    digest=hashlib.sha256(b"".join(struct.pack(">dd",a,b) for a,b in raw)).hexdigest()
    check(digest==expected_digest)
    rays=special+[q for triple in zip(full,xu,uz) for q in triple]
    check(len(rays)==54)
    check(all(q[0]==(0,0) for q in xu) and all(q[1]==(0,0) for q in uz))
    A=list(map(row,rays));M=list(map(row,xu+uz))
    print(case,"coefficients SHA256",digest)
    for p in primes:
        ranks=(rank(list(map(row,xu)),p),rank(list(map(row,uz)),p),rank(M,p),rank(M+list(map(row,special)),p),rank(A,p),rank(A+[trace],p))
        check(ranks==(9,9,17,18,34,35))
        check(rank2(A,p)==34 and rank2(A+[trace],p)==35)
        check(rank([token(q)[0] for q in rays],p)==9)
        # Common re-expression of each ray by i preserves row exactly.
        check(A==[row([(-b,a) for a,b in q]) for q in rays])
        # Relabel coordinates and complex conjugation preserves trace-separation.
        perm=[[q[2],q[0],q[1]] for q in rays]
        conj=[[(a,-b) for a,b in q] for q in rays]
        for B in [list(map(row,perm)),list(map(row,conj)),list(reversed(A))]:
            check(rank(B,p)==34 and rank(B+[trace],p)==35)
        # Remove or duplicate the last full ray (last triple index 51).
        deficient=A[:51]+A[52:]
        check(rank(deficient,p)==33 and rank(deficient+[trace],p)==34)
        check(rank(deficient+[A[48]],p)==33)
        # A new complete-control projector family repairs certificate; it is not inherited.
        check(rank(A+complete,p)==rank(A+complete+[trace],p))
        print(" prime",p,"masked, union, union+fixed, all, augmented =",*ranks,"token span 9; duplicate 33")
print("exact assertions",C)
