"""Exact R27 availability controls. Keep assertions enabled."""
import contextlib,io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from intrinsic_visibility import q,x,y,z,e,f,g,C,proj,I,r,R
def clean(M):
    return M.applyfunc(lambda a:s.simplify(s.expand(a)))
def scores(M):
    return clean(s.Matrix([(v.H*M*v)[0] for v in q]))
J=s.eye(3)
P=[proj(v) for v in q]
A,B,Z=[proj(v) for v in [y,x,z]]
h=r(6)/9
assert clean((P[2]+P[3]-P[0]-P[1])/2-h*C)==s.zeros(3)
assert clean(C**2-J+Z)==s.zeros(3)
assert scores(C)==s.Matrix([-h,-h,h,h])
print('Direct contrast gap for effect (I+C)/2:',h)
# Rotate the coordinates so all three intersection projectors are real.
L=s.diag(1,(1-I)/r(2),1)
assert clean(L.H*L)==J
for M in (A,B,Z):
    M=clean(L*M*L.H)
    assert clean(M-M.conjugate())==s.zeros(3)
for i in [0,1]:
    assert clean((L*q[i]).conjugate()-L*q[i+2])==s.zeros(3,1)
assert clean(L*C*L.H+(L*C*L.H).conjugate())==s.zeros(3)
for T in [A,J-A,B,J-B,Z,J-Z]:
    assert clean(T*Z-Z*T)==s.zeros(3)
    if T not in (Z,J-Z):assert clean(T*C*T)==s.zeros(3)
for sign in (-1,1):
    target=(C**2+sign*C)/2
    assert clean(target**2-target)==s.zeros(3) and target.trace()==1
    assert max(scores(target))==67*R(1,144)+h/2
    assert max(scores((J-Z)*target*(J-Z)))*72/67==R(1,2)+4*r(6)/67
print('Peak squared overlap in intersection-test model:',R(1,2)+4*r(6)/67)
# Archived P,SQ,TQ flags. The second and third use the scalar split.
p=P[0]
n=J-p
flags=s.Matrix.hstack(*[scores(M) for M in [p,n*proj(e)*n,n*(J-proj(e))*n]]).T
assert flags*s.ones(4,1)!=s.zeros(3,1)
assert s.ones(1,3)*flags==s.ones(1,4)
u,v=s.symbols('u v')
def mixture(u,v):return s.Matrix([u-1,-u,1-v,v])
assert s.solve(list(flags*mixture(u,v)),[u,v])=={u:R(1,2),v:R(1,5)}
print('Flag collision weights: (1/2,1/2) versus (4/5,1/5).')
# Pointer and spectator on the archived Bell input.
bypass=s.Matrix.hstack(*[scores(proj(a)) for a in (e,f,g)]).T
assert bypass==s.Matrix([64,3,5])*s.ones(1,4)/72
print("Bypass sector weights for every input: (64,3,5)/72")
D=s.Matrix.hstack(*[scores(p*proj(a)*p+n*proj(a)*n) for a in (e,f,g)]).T
assert s.ones(1,3)*D==s.ones(1,4)
assert D*mixture(R(1,2),R(1,5))==s.Matrix([0,R(2,27),-R(2,27)])
assert min(D[1,2:])-max(D[1,:2])==R(1637,31104)
w=s.Matrix([[0,1,R(3,67)]])
gain=R(112,1809)
assert w*D==s.Matrix([[R(3,67),R(3,67),R(3,67)+R(44,603),R(3,67)+gain]])
delta=D*mixture(R(3869,4154),1)
assert delta==s.Matrix([-gain,gain,0])
print('Joint sector columns',D)
print('Robust effect scores',w*D,'sharp gap',gain)
print('Closest mixture check',delta.T)
print('PASS')
# Permuting the reference by sign flip and rephased conjugation.
allD=[]
for j,pj in enumerate(P):
    nj=J-pj
    Dj=s.Matrix.hstack(*[scores(pj*proj(a)*pj+nj*proj(a)*nj) for a in (e,f,g)]).T
    assert Dj==D[:,[i^j for i in range(4)]]
    allD.append(Dj)
assert sum(allD,s.zeros(3,4))==D*s.ones(4,4)
print('All four reference permutations verified. Uniform unlabelled average is constant.')
