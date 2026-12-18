"""Static admissibility audit in the three-coordinate writer space. Run python -B R27/admissible.py."""
from ratio import p,a,u,v,w,r,h,d,eye,R,Matrix,sqrt,diag,check,trace,simplify
def clean(M):
    return M.applyfunc(simplify)
def proj(q):
    return q*q.H
s=Matrix([0,sqrt(u)/r,sqrt(w)/r])
b=Matrix([0,sqrt(w)/r,-sqrt(u)/r])
P,S,A,B=proj(p),proj(s),a,proj(b)
I=eye(3)
M=P+S
rho=M/2
check("complement",S+A+B,I)
def span(ops):
    basis=[I]
    while True:
        cols=Matrix.hstack(*(m.reshape(9,1) for m in basis+[x*y for x in basis for y in ops]))
        new=[z.reshape(3,3) for z in cols.columnspace()]
        if len(new)==len(basis):
            return cols.columnspace()
        basis=new
def witness(q):
    n=p.cross(q)
    return clean(n*n.T/(n.T*n)[0])
def weight(n):
    return simplify(trace(n*rho))
def cyclic(n):
    # squared determinant in any orthonormal coordinates of the plane
    E=I-n
    x=E*rho*n
    y=E*rho*x
    dot=lambda x,y:simplify(trace(x.H*y))
    return simplify(dot(x,x)*dot(y,y)-dot(x,y)*dot(y,x))
for Q,q,name in [(A,Matrix([1,0,0]),'A'),(B,b,'B'),(S,s,'S')]:
    space=span([P,Q])
    n=witness(q)
    check('projection',n*n,n)
    check('orthogonal',(P+Q)*n,0*n)
    assert len(space)==5
    print(name,'line weight',weight(n),'cyclic determinant squared',cyclic(n))
    if name!='S':
        assert cyclic(n).is_positive
    else:
        assert cyclic(n)==0
        check('kernel',n*rho,0*n)
pa,pb=[Matrix.hstack(*span(ops)) for ops in ([P,A],[P,B])]
print('common algebra dimension',10-Matrix.hstack(pa,pb).rank())
assert Matrix.hstack(pa,pb).rank()==8
assert len(span([P,A,B]))==9
F=I-2*witness(s)
check('support neutral',F*rho,rho)
Q=I-2*proj(p-s)/((p-s).H*(p-s))[0]
check('swap',Q*p,s)
check('swap back',Q*s,p)
check('unitary',Q.H*Q,I)
check('unchanged sector',Q*rho*Q.H,rho)
assert clean(Q*P-P*Q)!=0*P
# Reference signal for a nontrivial common symmetry of P
R0=I-2*P
change=simplify(trace(M*(rho-R0*rho*R0.H)))
print('joint score loss for common P reflection',change)
check('loss',change,R(16,81))
print('PASS')
