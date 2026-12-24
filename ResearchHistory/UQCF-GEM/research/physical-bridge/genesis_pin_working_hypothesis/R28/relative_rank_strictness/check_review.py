"""Coordinator corroboration of review 8031529234.
Uses frozen inherited 27D effect construction, independently tests supplemental fixed controls.
No claimed independent AI verdict or new numerical campaign; SymPy 1.14.0, exact arithmetic."""
from inherited import *
def make(d=q(10,63), ps=1, ts=-1, mode='compensated'):
    k=3*rt(a)/(2*eta*rt(b)); p=ps*rt(d/(1+k*k))
    r=rt(q(8,63)); t=ts*rt(q(25,126))
    A=z*sp.Matrix([[r,t]])+(x-k*u)*sp.Matrix([[p,p]])
    C={'compensated':z*rt(b)*ex,'identity':identity[3],'omit':sp.zeros(3,2)}[mode]
    return (A,*identity[1:3],C,*identity[4:])
def inspect(rows):
    A,R,U,C,V,S=rows
    N=((3*R/2+eta*S).H*A).applyfunc(sp.simplify)
    N2=((3*S/2+eta*R).H*C).applyfunc(sp.simplify)
    K=((R+eta*S).H*U+V.H*(S+eta*R)).applyfunc(sp.simplify)
    T=(24*pull(gram,rows)).applyfunc(sp.simplify)
    actual=tuple(r*Wi for r in rows)
    failures=[]
    for i,E in enumerate(effects):
        M=pull(E,actual)-pull(E,base)
        for j,B in enumerate(priors):
            if tr(B*M)!=0: failures.append((i,j))
    stock_fail=[]
    for name,M,v in [('A0',A.H*A,a),('R',R.H*R,a),('A3',C.H*C,b),('S',S.H*S,b),('RS',R.H*S+S.H*R,0),('UVs',U.H*U+V.H*V,1),('UVx',U.H*V+V.H*U,0)]:
        if tr(M)!=v or tr(X*M)!=0: stock_fail.append(name)
    ranks=(A.rank(),N.rank(),sp.Matrix.vstack(*(sp.Matrix(1,6,list(ar)) for ar in rows)).rank())
    v=N.nullspace()[0]; beta2=sp.simplify(fro2(A*v)/fro2(v))
    s2=suff_leak(rows,z); js=tuple(J(rows,B,z) for B in priors)
    return (30-len(failures),7-len(stock_fail),T==24*D,K==target,N==sp.zeros(2),N2==sp.zeros(2),ranks,beta2,s2,js,failures,stock_fail,N)
cases=[
 ('candidate',make(),(30,7,True,True,False,True,(2,1,6),q(9,28))),
 ('uncompensated',make(mode='identity'),(30,7,False,True,False,True,(2,1,6),q(9,28))),
 ('flip_p',make(ps=-1),(30,7,True,True,False,True,(2,1,6),q(9,28))),
 ('flip_t',make(ts=1),(22,6,False,True,False,True,(2,1,6),q(1,252))),
 ('perturb_d',make(d=q(11,63)),(22,6,False,True,False,True,(2,1,6),q(9,28))),
 ('omit_A3',make(mode='omit'),(22,6,False,True,False,True,(2,1,5),q(9,28)))]
results={}
for name,rows,expected in cases:
    got=inspect(rows);results[name]=got
    assert got[:8]==expected,(name,got[:8],expected)
    eq(got[8],q(41,126))
    print(name,*got[:9],'J',got[9],'failed probabilities',got[10],'failed stocks',got[11])
base_result=results['candidate']
eq(base_result[9][0],q(697,326592)+17*rt(15)/61236)
eq(base_result[9][1],q(697,326592)+17*rt(5)/20412)
assert base_result[9][1]>base_result[9][0]>0
assert results['flip_p'][9]==base_result[9]
eq(results['flip_p'][12],-base_result[12])
assert results['flip_t'][9][1]<results['flip_t'][9][0]
print('PASS: all six controls and two strict witnesses; no further claim of necessity or physical occurrence.')
