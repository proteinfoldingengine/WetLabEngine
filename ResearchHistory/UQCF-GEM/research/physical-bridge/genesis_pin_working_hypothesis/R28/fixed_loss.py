"""Fixed raw losses and normalized encoding. Python 3 + SymPy, assertions on."""
import sympy as s
R=s.Rational
rt=s.sqrt
def eq(x,y):
    if isinstance(x,s.MatrixBase):
        assert (x-y).applyfunc(s.simplify)==s.zeros(*x.shape)
    else: assert s.simplify(x-y)==0,(x,y)
def P(x): return x*x.H
def unit(x): return x/rt((x.H*x)[0])
def losses(z,a,b):
    I=s.eye(len(z)); Qz=I-P(z); Qa=I-P(a); Qb=I-P(b)
    L=s.Matrix.vstack(a.H*Qz,b.H*Qa*Qz,z.H*Qb*Qa*Qz)
    eq(s.Matrix.hstack(z.H*a,z.H*b,s.ones(1,1))*L,s.zeros(1,len(z)))
    C=Qz*Qb*Qa*Qz
    eq(P(z)+L.H*L+C.H*C,I)
    return L
def weights(L,M):
    return [s.simplify(y) for y in (L*M*L.H).diagonal()]
z,x,u=s.eye(3).columnspace()
a=(z+x)/rt(2); b=(z+x+u)/rt(3)
L=losses(z,a,b)
D=s.Matrix.hstack(x,u); W=L*D
eq(W,s.Matrix([[1/rt(2),0],[0,1/rt(3)],[-R(1,2),-R(1,3)]]))
assert all(W.extract(rows,[0,1]).det()!=0 for rows in [[0,1],[0,2],[1,2]])
for v,j in [(x,1),(u,0),(unit(2*x-3*u),2)]:
    p=weights(L,P(v))
    assert p[j]==0 and sum(bool(y>0) for y in p)==2
assert weights(L,P(z))==[0,0,0]
print('raw dependence, completeness, every single zero and joint zero PASS')
# Largest of three upper bounds on active mass at second weight 1.
bounds=[3+4*(1+1/rt(3))**2,2+9*(1+1/rt(2))**2,s.Integer(5)]
assert all(s.simplify(bounds[1]-bounds[j])>0 for j in (0,2))
floor=s.radsimp(1/bounds[1])
v=unit(rt(2)*x-3*(1+1/rt(2))*u)
p=weights(L,P(v))
eq(p[0],floor); eq(p[2],floor); assert p[1]>floor
print('sharp raw second weight',floor,'PASS')
# V=W(W^* W)^(-1/2) has the column space of W.
n=s.Matrix([rt(3),rt(2),rt(6)])/rt(11)
eq(W.H*n,s.zeros(2,1))
Pi=W*(W.H*W).inv()*W.H
eq(Pi,s.eye(3)-P(n))
assert list((Pi/2).diagonal())==[R(4,11),R(9,22),R(5,22)]
ratios=[s.simplify(2+((sum(n)-y)/y)**2) for y in n]
assert all(s.simplify(ratios[1]-ratios[j])>0 for j in (0,2))
eq(ratios[1],R(13,2)+3*rt(2))
w=unit(s.Matrix([1,-(rt(3)+rt(6))/rt(2),1]))
eq(Pi*w,w)
eq(w[0]**2,1/ratios[1]); eq(w[2],w[0])
assert w[1]**2>w[0]**2
# Check actual isometric carrier tagging for an arbitrary coherent mixed example.
tag=s.Matrix.hstack(*[s.kronecker_product(k,r) for k,r in zip([z,x,u],[a,b,z])])
eq(tag.H*tag,s.eye(3))
state=tag*(Pi/2)*tag.H
eq(s.Matrix([s.trace(s.kronecker_product(P(k),s.eye(3))*state) for k in [z,x,u]]),s.Matrix([R(4,11),R(9,22),R(5,22)]))
print('normalized second weight 2/(13+6sqrt(2)), preselection labels 4/11 9/22 5/22 PASS')
# Mixed old marginal after original pointer P0, no further selection.
M=R(9,14)*P(b)+R(5,14)*P(z)
print('old marginal raw weights',weights(L,M))
assert weights(L,M)==[R(3,28),R(1,14),R(25,168)]
# Check geometry and ambient-space limitations.
for av,bv in [(a,unit(3*z+x+u)),(unit(z+s.I*x),unit(2*z+x+s.I*u))]:
    C=losses(z,av,bv)
    assert C.rank()==2
    assert all((C*D).extract(rows,[0,1]).det().simplify()!=0 for rows in [[0,1],[0,2],[1,2]])
H=losses(z,a,unit(3*z+x+u))
assert weights(H,P(unit(3*z+x+u)))[1]==0
assert sum(bool(y>0) for y in weights(H,P(unit(3*z+x+u))))==2
assert weights(losses(z,x,b),P(x))==[1,0,0]
assert weights(losses(z,a,u),P(u))==[0,1,0]
assert weights(losses(z,a,unit(z+2*x)),P(u))==[0,0,0]
extend=lambda v:v.col_join(s.zeros(1,1))
assert weights(losses(*map(extend,[z,a,b])),P(s.eye(4)[:,3]))==[0,0,0]
print('complex, earlier cancellation, orthogonal, dependent and outside-span controls PASS')
