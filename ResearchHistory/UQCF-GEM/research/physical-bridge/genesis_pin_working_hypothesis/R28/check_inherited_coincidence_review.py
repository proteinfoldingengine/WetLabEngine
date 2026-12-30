"""Coordinator corroboration: direct ray coordinates, independent of frozen checker.
No random numbers, no simulation, exact SymPy arithmetic."""
import json
import sympy as s
R=s.Rational
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
n1=(z+x)/s.sqrt(2); n2=(z+x+u)/s.sqrt(3); d=(x+u)/s.sqrt(2)
P=lambda v:v*v.H
K=s.simplify(P(n2)*(I-P(n1))*(I-P(z)))
assert K==n2*u.H/s.sqrt(3)
# Work entirely with linear functionals: transported z block keeps u;
# transported x/u blocks map T to D0. The bright rows follow from
# applying inverse plane rotations to u; no construction of the 9x9 Ucal.
w=(u-x)/s.sqrt(2)
# Construct R(d,x) from its images in orthonormal (z,d,w), namely (z,x,u).
Rdx=s.Matrix.hstack(z,x,u)*s.Matrix.hstack(z,d,w).H
# R(n2,z) lives in T and fixes w. Its two-plane rotation is defined
# by the two basis images (n2, v) -> (z, vnew).
def unit(v): return s.simplify(v/s.sqrt((v.H*v)[0]))
v=unit(z-(n2.H*z)[0]*n2)
vnew=unit((n2.H*z)[0]*z-n2)
Rnz=s.Matrix.hstack(z,vnew,w)*s.Matrix.hstack(n2,v,w).H
assert s.simplify(Rnz*n2-z)==s.zeros(3,1)
assert s.simplify(Rnz.H*Rnz-I)==s.zeros(3)
assert s.simplify(u.H*Rdx*Rnz-u.H*Rdx)==s.zeros(1,3)
assert s.simplify(u.H*Rdx-w.H)==s.zeros(1,3)
# R(n1,z) fixes u, so C=partial-selected map globally, but G only on E.
rows=[u.H,w.H,w.H]
for row,domain in [(rows[1],[z,d]),(rows[2],[z,d])]:
 assert all(s.simplify((row*v)[0])==0 for v in domain)
assert [s.simplify((rows[0]*v)[0]) for v in [z,x,u]]==[0,0,1]
# Direct two-column source quadratic form. The stock selected pointer filter
# is (I+qq†)/sqrt2; sqrt2 cancels on normalization.
B=s.Matrix([[9,-2*s.sqrt(3)],[-2*s.sqrt(3),5]])/14
def source(q):
 F=I+P(q)
 a,b=F*x,F*u
 vecs=[s.kronecker_product(a,n2),s.kronecker_product(b,z)]
 V=s.Matrix.hstack(*vecs)
 r=V*B*V.H
 return s.simplify(r/s.trace(r))
def trprod(r,j,k): return s.simplify(r[3*j+k,3*j+k]/3)
focus=source((z+x)/s.sqrt(2)); qi=source(d)
qp=source((z+u)/s.sqrt(2)); cq=source((z+s.I*x+u)/s.sqrt(3))
assert [trprod(r,0,2) for r in [focus,qi,qp,cq]]==[R(1,110),0,0,R(1,252)]
pz=s.simplify(sum(qp[k,k] for k in range(3)))
pu=s.simplify(sum(qp[3*j+2,3*j+2] for j in range(3)))
false=s.simplify(pz*pu/3)
assert false==R(5,1849)
# Old-closure leg and P0 ratio via d only, not the source matrices.
P0=I-P(z); P1=I-P(n1); P2=I-P(n2); L=P0*P2*P1*P0
ratios=[s.simplify((d.H*A.H*A*d)[0]/(d.H*K.H*K*d)[0]) for A in (P0,L)]
assert ratios==[6,R(17,12)]
# Full precursor: z block born with source weight 4/11 and old n1.
p0pre=s.simplify(R(4,11)*(n1.H*P0*n1)[0])
lpre=s.simplify(R(4,11)*(n1.H*L.H*L*n1)[0])
assert [p0pre,lpre]==[R(2,11),R(1,22)]
print(json.dumps(dict(focus='1/110',quiet_in='0',quiet_perp='0',complex='1/252',mispair=str(false),quiet_pointer_z=str(pz),quiet_old_u=str(pu),P0_ratio=str(ratios[0]),L_ratio=str(ratios[1]),P0_precursor=str(p0pre),L_precursor=str(lpre),domain_rows='z picks u; x,u vanish on T',partial_calibrated_global_selected_equal=True),sort_keys=True,indent=2))
