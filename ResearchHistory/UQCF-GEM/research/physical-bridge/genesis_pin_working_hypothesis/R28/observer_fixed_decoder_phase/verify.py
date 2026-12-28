import sympy as s
from itertools import product
I=s.I; q=s.Rational; rt=s.sqrt(2)
b=[s.eye(4)[:,i] for i in range(4)]
P=s.diag(1,1,0,0)
phases=[1,-1,I,-I,(3+4*I)/5,(-3+4*I)/5]
pairs=[((b[0]+b[2])/rt,(b[1]+b[3])/rt),(b[0],b[3]),((b[0]+b[3])/rt,(b[1]+b[2])/rt)]
def zero(M): return all(s.simplify(x)==0 for x in M)
def red(v):
    m=s.Matrix(2,2,list(v)); return s.simplify(m*m.H)
def checked(z, pair, p, swap):
    J=s.diag(1,1,1,z)
    assert zero(J.H*J-s.eye(4)) and zero(J*P*J.H-P)
    u=[b[0],b[3]]; v=list(pair)
    if swap: u.reverse(); v.reverse()
    assert all(zero(J.H*x-x) or zero(J.H*x-s.conjugate(z)*x) for x in u)
    assert zero(red(J.H*u[0])+red(J.H*u[1])-s.eye(2))
    assert zero(red(J.H*u[0])**2-red(J.H*u[0]))
    assert all((x.H*x)[0].simplify()==1 for x in v)
    assert s.simplify((v[0].H*v[1])[0])==0
    psi=s.Matrix.vstack(*( [s.sqrt(p/2)*x for x in u]+[s.sqrt((1-p)/2)*x for x in v] ))
    coords=s.kronecker_product(s.eye(4),J.H)*psi
    assert zero(s.kronecker_product(s.eye(4),J)*coords-psi)
    diff=red(J.H*v[0])-red(J.H*v[1]); diff=s.simplify(diff)
    delta=s.simplify(sum(abs(v[0][k])**2-abs(v[1][k])**2 for k in [0,1]))
    alpha=s.simplify(v[0][0]*s.conjugate(v[0][2])-v[1][0]*s.conjugate(v[1][2]))
    beta=s.simplify(v[0][1]*s.conjugate(v[0][3])-v[1][1]*s.conjugate(v[1][3]))
    d2=s.simplify(s.trace(diff*diff)/2)
    expect=s.simplify(delta**2+(alpha+z*beta)*s.conjugate(alpha+z*beta))
    assert s.simplify(d2-expect)==0
    assert s.simplify(diff[0,0]-delta)==0
    # Fixed Z-rule, target label exchange handled covariantly.
    acc=s.simplify(((v[0].H*P*v[0])[0]+(v[1].H*(s.eye(4)-P)*v[1])[0])/2)
    actual=s.simplify((red(J.H*v[0])[0,0]+red(J.H*v[1])[1,1])/2)
    assert acc==actual
    # Entire diagonal (classical) carrier contrast is independent of candidate cut.
    assert zero(s.diag(*list(diff.diagonal()))-s.diag(delta,-delta))
    return d2
rows={}
for i,z,p,swap in product(range(3),range(6),[q(1,2),q(1,3)],[False,True]):
    rows[(i,z,p,swap)]=checked(phases[z],pairs[i],p,swap)
assert len(rows)==72
for p,swap in product([q(1,2),q(1,3)],[False,True]):
    assert [rows[(0,z,p,swap)] for z in range(6)]==[0,1,q(1,2),q(1,2),q(1,5),q(4,5)]
    assert all(rows[(1,z,p,swap)]==1 for z in range(6))
    assert all(rows[(2,z,p,swap)]==0 for z in range(6))
# Reject invalid candidate isometry and changed global decoder.
assert not zero(s.diag(1,1,1,2).H*s.diag(1,1,1,2)-s.eye(4))
S=s.eye(4); S[:,1]=b[2]; S[:,2]=b[1]
assert not zero(S*P*S.H-P)
print('PASS',len(rows),'exact fixtures; tensor reconstruction and scalar contrast agree')
print('D^2 example:', [str(rows[(0,z,q(1,2),False)]) for z in range(6)])
print('Fixed decoder preserved; diagonal contrast invariant; two invalid-cut controls rejected')
