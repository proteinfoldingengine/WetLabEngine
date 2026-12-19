"""Run with Python 3 and SymPy. All inequalities use exact rational arithmetic."""
from sympy import Matrix, I, Rational as Q, conjugate, eye
from itertools import combinations, product
def q(x): return Q(str(x))
a,b,c,d,e,f,g,h=map(q,('0.00000001','.8','.599999','.4','.5','.46','.56','.02'))
t=q('1e-7')
def gram(j,k,ref=False):
    s,w,u=(0,q('.6'),0) if ref else (a,c,h)
    vals=[s,b,d,f,w,j*I*e,k*I*g,b*d+w*j*I*e,b*f+w*k*I*g,u]
    M=eye(5)
    for (m,n),v in zip(combinations(range(5),2),vals):
        M[m,n]=v
        M[n,m]=conjugate(v)
    return M
def locate(M,lo,hi):
    p=M.charpoly().as_poly().set_domain("QQ")
    assert p.count_roots(-10,q(lo))==2 and p.count_roots(q(hi),10)==2
    assert p.count_roots(q(lo),q(hi))==1 and p.discriminant()!=0
    # All eigenvalues are in (-10,10) by the row sum bound.
    assert all(sum(abs(z) for z in M.row(i))<10 for i in range(5))
base=gram(1,1)
assert len({abs(base[m,n]) for m,n in combinations(range(5),2)})==10
for j,k in product([-1,1],repeat=2):
    M=gram(j,k)
    assert M==M.H and M.applyfunc(abs)==base.applyfunc(abs)
    assert all(M[:n,:n].det()>0 for n in range(1,6))
    assert gram(-j,-k)==M.conjugate()
    R=gram(j,k,True)
    locate(R,*(( '.99','1') if j==k else ('.48','.49')))
    locate(M,*(( '.980008','.980009') if j==k else ('.496585','.496586')))
    print(j,k,'det',M.det(),'ordered spectrum', [round(float(x),9) for x in sorted(M.charpoly().as_poly().nroots())])
# Bounds on every configuration in the box
B=q('.6')
assert 2-2*b*(b-t)-2*B*(c-t)+2*b*B*(a+t)<q('.002')**2
delta=q('.002002')
assert q('.002')+(b+B)*t+t+(B-c)<delta
for p,r in [(d,e),(f,g)]:
    L2=(b*p)**2+(B*r)**2
    assert L2<q('.5')**2
    assert delta*(1+delta)<2*b*p*B*r*q('.012')
    assert 1-q('.012')**2>(1-q('.013')**2/2)**2
    assert t+r*q('.013')<q('.008')
    assert q('.002')+b*t+B*q('.008')<q('.007')
assert max(a+t,B-c+t,t)<q('.000002') and h+t<q('.021')
assert 2*(5*q('.000002')**2+2*q('.008')**2+2*q('.007')**2+q('.021')**2)<q('.04')**2
print('PASS: middle eigenvalue outside [0.53,0.95]')
