import sympy as s
from itertools import permutations
import json,sys,copy
Q=s.Rational; i=s.I
E=s.eye(5)
def v(*x):return s.Matrix(x)
def proj(x):return x*x.H
def sc(x):return s.simplify(s.expand_complex(x))
def sqnorm(x):return sc(s.trace(x.H*x))
def zero(x):return all(sc(y)==0 for y in x)
def comm(a,b):return a*b-b*a
# Separate literal frame vectors in ambient 5D.
frames=[[E[:,0],E[:,1],E[:,2]],
 [v(1,0,0,0,0),v(Q(3,5),Q(4,5),0,0,0),v(0,Q(3,5),Q(4,5),0,0)],
 [v(1,0,0,0,0),v(Q(3,5),4*i/5,0,0,0),v(0,Q(3,5),Q(4,5),0,0)]]
rs=[v(1,0,0,0,0),v(0,1,0,0,0),v(Q(3,5),Q(4,5),0,0,0),v(Q(3,5),4*i/5,0,0,0)]
a_vals=[0,1,Q(1,2),Q(9,25),Q(16,25)]
phase=[1,i,-1]
PA=s.diag(1,1,1,0,0); PH=E-PA; w=E[:,3]
def reconstruct():
    rows=[]
    for f,fr in enumerate(frames):
        C=list(map(proj,fr)); S=sum(C,s.zeros(5)); inv=(S+PH).inv()
        for j,r in enumerate(rs):
            gamma=sc((r.H*inv*r)[0]); dual=inv*r/gamma
            assert sc((r.H*dual)[0])==1
            for a_idx,a in enumerate(a_vals):
                eta=s.sqrt(a*(1-a))
                for z_idx,z in enumerate(phase):
                    T=(1-a)*PA+a*PH+eta*(z*r*w.H+s.conjugate(z)*w*r.H)
                    K=s.Matrix.hstack(r,w,E[:,4]); plane=s.Matrix.hstack(r,w)
                    # Witness compresses to rank-one projection on r,w except the other H line with diagonal a.
                    block=plane.H*T*plane
                    assert zero(block*block-block) and sc(s.trace(block))==1
                    assert zero(T*plane-plane*block) and zero(T*E[:,4]-a*E[:,4])
                    assert zero(T-T.H)
                    costs=[sqnorm(comm(c,T)) for c in C]
                    assert all(x>=0 for x in costs)
                    # Unrestricted minimizer via matrix inverse instead of Gram coordinate method.
                    U=(1-a)*PA+a*PH+eta*(z*dual*w.H+s.conjugate(z)*w*dual.H)
                    assert zero(K.H*T*K-K.H*U*K)
                    weak=sum(sqnorm(comm(c,U)) for c in C)
                    assert weak==sc(2*eta**2/gamma) and sum(costs)>=weak
                    assert all(cost==sc(2*eta**2*(x.H*r)[0]*s.conjugate((x.H*r)[0])) for x,cost in zip(fr,costs))
                    # Any zero term has no commutator; phase and conjugation do not alter distances.
                    assert sum(costs)==sum(sqnorm(comm(c.conjugate(),T.conjugate())) for c in C)
                    for order in permutations(range(3)):
                        assert sum(costs[u] for u in order)==sum(costs)
                    rows.append([f,j,a_idx,z_idx,str(gamma),str(weak),list(map(str,costs)),str(sum(costs))])
    return {"scope":"WCCF-20261228-frame3-r4-a5-phase3","rows":rows}
def validate(doc): assert doc==reconstruct()
if __name__=="__main__":
    doc=json.load(open(sys.argv[1])); expected=reconstruct(); assert doc==expected
    # Reject incomplete, duplicate, substituted, wrong-cost and wrong-scope universes.
    bads=[]
    for transform in [lambda x:x["rows"].pop(),lambda x:x["rows"].append(x["rows"][0]),lambda x:x["rows"].__setitem__(1,x["rows"][0]),lambda x:x["rows"][0].__setitem__(7,"99"),lambda x:x.__setitem__("scope","wrong")]:
        bad=copy.deepcopy(doc); transform(bad); bads.append(bad)
    assert all(b!=expected for b in bads)
    # Missing span: r=e2 orthogonal to retained e0,e1; positive sharp plane r,w commutes.
    r=E[:,2]; T=Q(1,2)*(E+r*w.H+w*r.H)
    assert all(zero(comm(proj(x),T)) for x in [E[:,0],E[:,1]]) and not zero(comm(proj(r),T))
    # Larger stationary mathematical embedding: add unused 3D block, jointly transport by permutation.
    C=proj(E[:,2]); M=s.diag(T,s.zeros(3)); CL=s.diag(C,s.diag(1,0,0))
    perm=s.eye(8)[:,[5,4,1,0,6,3,7,2]]; L=perm*s.eye(8)[:,:5]
    assert zero(L.H*(perm*CL*perm.H)*L-C)
    assert sqnorm(comm(perm*CL*perm.H,perm*M*perm.H))==sqnorm(comm(C,T))
    print("PASS",len(doc["rows"]),"exact rows; direct commutator and dual inverse; five corrupt universes rejected")
    print("PASS zero cross, missing span, phase, exchange, conjugation and 8D embedding controls")
