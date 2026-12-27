from itertools import product, combinations
from sympy import Matrix, eye, zeros, I, Rational as R, simplify
def proj(vs,n):
    if not vs: return zeros(n)
    B=Matrix.hstack(*Matrix.hstack(*vs).columnspace())
    return (B*(B.H*B).inv()*B.H).applyfunc(simplify)
def check(vs,j):
    h=vs[j]; n=h.rows
    P=proj([h],n); Q=proj(vs[:j]+vs[j+1:],n); L=proj(vs,n)
    Z=((eye(n)-P)*Q*P).applyfunc(simplify); p=simplify((P*Q).trace())
    assert ((eye(n)-P)*L*P).applyfunc(simplify)==zeros(n)
    assert 0<=p<=1
    assert simplify((Z.H*Z).trace()-p*(1-p))==0
    assert Z.rank()==int(bool(0<p<1))
    assert ((Q*h-h).applyfunc(simplify)==zeros(n,1))==(p==1)
    assert ((Q*h).applyfunc(simplify)==zeros(n,1))==(p==0)
    return p
def run():
    v=[Matrix(x) for x in product(range(2),repeat=3) if any(x)]
    counts=[0,0,0]
    for k in range(1,8):
        for xs in combinations(v,k):
            for j in range(k):
                p=check(list(xs),j); counts[0 if p==0 else 2 if p==1 else 1]+=1
    print("binary anchor cases",sum(counts),counts)
    v=[Matrix(x) for x in [(1,0,0),(2,1,0),(1,0,1),(1,I,I),(1,-I,I)]]
    print("geometry350 rank3",[check(v,j) for j in range(5)])
    for j in range(5):
        assert check(v,j)==check([(i+1)*I**i*w for i,w in enumerate(v)],j)
    # Rank-five surrogate from Gram, direct computation of projection weight
    G=eye(5)
    low={(0,1),(0,3),(0,4),(1,2)}
    for a,b in combinations(range(5),2):
        G[a,b]=G[b,a]=R(1,20) if (a,b) in low else R(1,10)
    assert all(G[:j,:j].det()>0 for j in range(1,6))
    p=[]
    for j in range(5):
        o=[i for i in range(5) if i!=j]; g=G.extract(o,[j]); p.append((g.H*G.extract(o,o).inv()*g)[0])
    assert all(0<x<1 for x in p)
    print("geometry350 rank5 weights",p)
    # Same magnitude triples, different loop sign. Schur complement.
    for s in [1,-1]:
        G=Matrix([[1,R(1,2),R(1,2)],[R(1,2),1,s*R(1,2)],[R(1,2),s*R(1,2),1]])
        g=G[1:,0]; p=(g.H*G[1:,1:].inv()*g)[0]
        assert p==(R(1,3) if s==1 else 1)
        assert G.det()>=0
        print("triangle sign",s,"weight",p,"rank",G.rank())
    print("PASS")
if __name__=="__main__": run()
