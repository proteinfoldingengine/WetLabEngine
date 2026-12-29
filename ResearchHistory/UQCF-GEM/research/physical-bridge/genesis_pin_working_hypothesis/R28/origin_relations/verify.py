"""Exact checks for the present-relations companion. Run python3 -B verify.py."""
from itertools import combinations, product
from sympy import I, Matrix, Rational as Q, diag, eye, kronecker_product as K, sqrt, zeros

if not __debug__:
    raise RuntimeError("assertions required")

q=Q(1,2)
eye2=eye(2)
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=diag(1,-1)
axes=[X,Y,Z]
swap=eye(4)[:,[0,2,1,3]]


def outer(v):
    return v*v.H


def ket(bits):
    return eye(2**len(bits))[:,int(bits,2)]


def sub(rho,keep):
    n=rho.rows.bit_length()-1
    assert rho.rows==rho.cols==2**n
    rest=[j for j in range(n) if j not in keep]
    def bits(x,sites):
        v=0
        for i in sites:
            v=2*v+((x>>(n-i-1))&1)
        return v
    a=zeros(2**len(keep))
    for (i,j),c in rho.todok().items():
        if bits(i,rest)==bits(j,rest):
            a[bits(i,keep),bits(j,keep)]+=c
    return a


def score(r):
    assert r.trace()==1 and r==r.H
    spec=sorted([a for a,m in r.eigenvals().items() for _ in range(m)],reverse=True)
    assert min(spec)>=0
    return sum(spec[:len(spec)//2])


def correlations(r):
    return Matrix(3,3,lambda i,j:(r*K(axes[i],axes[j])).trace())


def retained(r):
    t=correlations(r)
    return (1+sqrt(max((t.T*t).eigenvals())))/2


# A,R,B order. Scan all pairs without prespecifying a direction.
f0=(3*ket('000')+ket('110'))/sqrt(10)
f1=(ket('001')+3*ket('111'))/sqrt(10)
state=(outer(f0)+outer(f1))/2
assert f0.dot(f1)==0 and f0.dot(f0)==f1.dot(f1)==1
assert K(swap,eye2)*Matrix.hstack(f0,f1)==Matrix.hstack(f0,f1)
assert all(sub(state,[j])==eye2/2 for j in range(3))
for t in [0,Q(1,5),q,Q(4,5),1]:
    noisy=t*state+(1-t)*eye(8)/8
    for i,j in combinations(range(3),2):
        r=sub(noisy,[i,j])
        is_pair=(i,j)==(0,1)
        target=diag(Q(3,5),-Q(3,5),1) if is_pair else diag(0,0,Q(4,5))
        assert correlations(r)==t*target
        expect=q+(t*q if is_pair else Q(2,5)*t)
        assert score(r)==score(sub(noisy,[j,i]))==retained(r)==retained(sub(noisy,[j,i]))==expect
print("three-qubit control: identical singles, AR 1, AB and RB 9/10, both directions")
print("five noise weights, three unordered pairs, two scores, gap t/10")
# Purify the same state with D. B alone still fails, but BD fits without A.
pur=(K(f0,ket('0'))+K(f1,ket('1')))/sqrt(2)
p=outer(pur)
assert sub(p,[0,1,2])==state
assert score(sub(p,[2,1]))==Q(9,10)
assert score(sub(p,[2,3,1]))==1 and sub(p,[2,3,1]).rank()==2
print("pure extension: B score 9/10, BD score 1, unchanged ARB data")

# Inherited final code in A,R,B_1,...,B_m order, using the transcript basis |+>,|->.
# Equal positive weights give the support of the complete occupied family.
total=0
for m in range(2,6):
    vecs=[K(ket(str(x)*2),(ket('0'*m)+(-1)**x*ket('1'*m))/sqrt(2)) for x in (0,1)]
    V=Matrix.hstack(*vecs)
    assert V.H*V==eye2 and K(swap,eye(2**m))*V==V
    mix=V*V.H/2
    G=list(range(2,m+2))
    singles=[0,1]+G
    assert all(sub(mix,[i])==eye2/2 for i in singles)
    edges=[]
    for i,j in combinations(singles,2):
        r=sub(mix,[i,j])
        expected=1 if (i,j)==(0,1) or i in G else q
        assert score(r)==retained(r)==expected
        if expected==1:
            edges.append((i,j))
    assert edges==[(0,1)]+list(combinations(G,2))
    # For every coalition check spectral support and the retained label.
    cases=0
    for k in range(m+1):
        for subset in combinations(G,k):
            for include_A in [False,True]:
                src=([0] if include_A else [])+list(subset)
                r=sub(mix,src+[1])
                rank=r.rank()
                want=2 if k in (0,m) else 4
                assert rank==want and rank*r*r==r
                best=min(1,Q(2**len(src),rank))
                assert best==(1 if include_A or k>=2 else q)
                x0,x1=[sub(outer(v),src) for v in vecs]
                if include_A or k==m:
                    assert (x0*x1).is_zero_matrix
                else:
                    assert x0==x1
                if not include_A and 0<k<m:
                    assert r==K(x0,eye2/2)
                cases+=1
    # Inverse of (b,r,0)->(b,b,r) on B1,B2,R. It is one common permutation.
    # In this basis apply it to both input columns of V and recover a blank R.
    def perm(s):
        a,r,b,c,tail=s[0],s[1],s[2],s[3],s[4:]
        return a+str(int(b)^int(c))+b+r+tail
    indices=[int(perm(format(i,'0'+str(m+2)+'b')),2) for i in range(2**(m+2))]
    U=eye(2**(m+2))[:,indices]
    assert U.H*U==eye(2**(m+2))
    pre=U*V
    assert U.H*pre==V and sub(pre*pre.H/2,[1])==diag(1,0)
    assert (sub(outer(pre[:,0]),[2,3])*sub(outer(pre[:,1]),[2,3])).is_zero_matrix
    total+=cases
    print("group",m,"coalitions",cases,"perfect pair edges",len(edges),"two-member inverse verified")
assert total==120
print("PASS. 120 coalitions, including empty sets. No actual blank or event inferred.")
