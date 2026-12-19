"""Exact R27 reconstruction and capacity controls. Run with assertions enabled."""
import contextlib,io,itertools
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from intrinsic_planes import X,plane,M,N
m=M/N
assert min(m.eigenvals())==s.Rational(5,432)
print("Four ray projectors, minimum HS Gram eigenvalue 5/432.")
def op_rank(items):
    return s.Matrix.hstack(*(x.reshape(x.rows**2,1) for x in items)).rank()
edges=list(itertools.combinations(range(4),2))
pairings=[[(0,i),tuple(j for j in (1,2,3) if i!=j)] for i in (1,2,3)]
H={e:plane(X[:,list(e)]) for e in edges}
assert op_rank(list(H.values()))==6
for a,b in itertools.combinations(pairings,2):
    recovered=[]
    for i in range(4):
        P,Q=[H[e] for e in a+b if i in e]
        ker=(2*s.eye(3)-P-Q).applyfunc(s.simplify).nullspace()
        assert len(ker)==1
        z=plane(ker[0])
        assert (z-X[:,i]*X[:,i].H/72).applyfunc(s.simplify)==s.zeros(3)
        recovered.append(z)
    assert op_rank([p*q for p in recovered for q in recovered])==9
print("Archived rank 3: all 3 cycles recover all rays. Plane rank 6, product span 9.")
t=s.symbols('t')
f=105723387*t**2-1067015754*t+943161967
assert f.subs(t,s.Rational(978,1000))>0>f.subs(t,s.Rational(979,1000))
assert s.diff(f,t).subs(t,1)<0
count=0
for outside in range(4):
    triple=[i for i in range(4) if i!=outside]
    B=2*m.extract(triple,triple)-s.ones(3)
    assert B.is_positive_definite
    v=2*m.extract(triple,[outside])-t*s.ones(3,1)
    coeff=B.inv()*v
    assert s.simplify((v.T*coeff)[0]-t**2-f/217287765)==0
    for j in range(3):
        assert coeff[j].subs(t,0)*coeff[j].subs(t,1)>0
        # Solve for a missing unit Bloch direction from three known inner products.
        L=s.eye(3)
        L[:,j]=coeff
        assert s.simplify((L.T*B*L).det()-coeff[j]**2*B.det())==0
    for a,b in itertools.combinations(pairings,2):
        missing=[i for i in triple if not any(i in e and outside in e for e in a+b)]
        assert len(missing)==1
        anchors=[k for k in range(4) if k!=missing[0]]
        assert outside in anchors and len(anchors)==3
        count+=1
print('Degenerate triples: all',count,'triple/cycle cases have independent recovery constraints.')
print('Squared projection is the unique root in (0.978,0.979) of',f)
# Model of three independent rays and a fourth ray in the first two's plane.
# This illustrates the rank drop. The target distances are certified by the
# Bloch polynomial above, not by this coordinate illustration.
T=s.Matrix([[1,0,1,0],[0,1,1,0],[0,0,0,1]])
assert op_rank([plane(T[:,list(e)]) for e in edges])==4
print("Planar triple illustration: 6 indexed pairs, 4 distinct plane projectors.")
# Forget edge names and multiplicities. Sort lines by plane incidence only.
def anonymous_rays(frame):
    planes=[]
    for e in edges:
        P=plane(frame[:,list(e)])
        if P not in planes: planes.append(P)
    found=[]
    for subset in itertools.combinations(planes,3 if len(planes)==6 else 2):
        ker=sum((s.eye(frame.rows)-P for P in subset),s.zeros(frame.rows)).applyfunc(s.simplify).nullspace()
        if len(ker)==1:
            point=plane(ker[0])
            if point not in found: found.append(point)
    assert len(found)==4
    for i in range(4):
        assert any((z-plane(frame[:,i])).applyfunc(s.simplify)==s.zeros(frame.rows) for z in found)
    print('Unindexed incidence recovery:',len(planes),'distinct planes yield',len(found),'rays.')
for model in (X,T,s.eye(4)):
    anonymous_rays(model)
print('PASS')
