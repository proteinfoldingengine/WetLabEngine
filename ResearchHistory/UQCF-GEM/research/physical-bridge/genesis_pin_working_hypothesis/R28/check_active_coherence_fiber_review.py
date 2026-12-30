"""Separate coordinator algebraic corroboration of the ref207 scalar fiber.
No reviewer script is assumed. Direct coefficient-array contraction, not the
author's 9x9 unitary-frame extension checker. SymPy 1.14.0, no RNG."""
import sympy as s
import json
R=s.Rational
I=s.I
a,b,c,d=s.symbols("a b c d",complex=True)
eta=R(3,55)
D=R(55,56)
B=s.Matrix([[9,-s.sqrt(12)],[-s.sqrt(12),5]])/14
# Rows pointer z,x,u and columns old z,x,u. Recover selected logical columns.
C0=s.Matrix([[1/(2*s.sqrt(6)), a/(2*s.sqrt(3)), b/(2*s.sqrt(3))],
             [3/(2*s.sqrt(6)), 3/(2*s.sqrt(3)), c/(2*s.sqrt(3))],
             [0,0,d/(2*s.sqrt(3))]])
C1=s.zeros(3); C1[2,0]=1/s.sqrt(2)
M=(B[0,0]*C0*C0.H+B[0,1]*C0*C1.H+B[1,0]*C1*C0.H+B[1,1]*C1*C1.H)/D
assert s.simplify(M[0,1]-eta*(R(3,2)+3*a+b*s.conjugate(c)))==0
N=(B[0,0]*C0.T*C0.conjugate()+B[0,1]*C0.T*C1.conjugate()+B[1,0]*C1.T*C0.conjugate()+B[1,1]*C1.T*C1.conjugate())/D
p=s.simplify(N[2,2]/3)
assert s.simplify(p-eta*(b*s.conjugate(b)+c*s.conjugate(c)+d*s.conjugate(d))/3)==0
# Population differences, eliminate norm by |alpha|²=1-rest.
for i,expected in [(0,-eta*(c*s.conjugate(c)+d*s.conjugate(d))), (1,eta*c*s.conjugate(c)), (2,eta*d*s.conjugate(d))]:
    source_diag=[R(9,110),R(81,110),R(2,11)][i]
    expr=s.expand(M[i,i]-source_diag-expected)
    expr=expr.subs(a*s.conjugate(a),1-b*s.conjugate(b)-c*s.conjugate(c)-d*s.conjugate(d))
    assert s.simplify(expr)==0
# Joint P_z x P_0 direct row contraction.
assert s.simplify(B[0,0]*(C0[0,1]*s.conjugate(C0[0,1])+C0[0,2]*s.conjugate(C0[0,2]))/D-eta*(a*s.conjugate(a)+b*s.conjugate(b)))==0

# Recover exact original source focus magnitude independently from source column n.
A0=s.Matrix([[1,1,1],[3,3,3],[0,0,0]])/(2*s.sqrt(6))
source=(B[0,0]*A0*A0.H+B[0,1]*A0*C1.H+B[1,0]*C1*A0.H+B[1,1]*C1*C1.H)/D
assert source[0,1]==R(27,110)
# At any fixed r, explicit disk construction uses residual delta, not a sampling grid.
r,h=s.symbols("r h",nonnegative=True)
t=(1-r*r)/2
upper=R(3,2)+3*r+t
assert s.diff(upper,r)==3-r
assert s.simplify(R(9,2)-upper-(1-r*r)-R(3,2)*(r-1)**2)==0
upper_r=s.sqrt(13+2*h)-3
assert s.simplify(3*upper_r-R(3,2)-(1-upper_r**2)/2-h)==0
for value in (3-s.sqrt(7),s.sqrt(13)-3):
    assert s.simplify((R(3,2)-3*value)**2-(1-value**2)**2/4)==0
# Explicit low-h endpoint at h=0 and silent collision; direct contractions.
cases={}
for label,vals in {
    "silent_phase_flip":(-1,0,0,0),
    "original_optimal":(0,1,0,0),
    "zero_coherence":(-R(1,2),s.sqrt(3)/2,0,0),
    "max_r_zero_coherence":(3-s.sqrt(13),s.sqrt((1-(s.sqrt(13)-3)**2)/2),s.sqrt((1-(s.sqrt(13)-3)**2)/2),0),
}.items():
    subs=dict(zip((a,b,c,d),vals))
    assert s.simplify(sum(v*s.conjugate(v) for v in map(s.sympify,vals))-1)==0
    cc=s.simplify(M[0,1].subs(subs))
    pp=s.simplify(p.subs(subs))
    cases[label]={"h":str(s.simplify(s.Abs(cc)/eta)),"p":str(pp)}
assert cases["silent_phase_flip"]["h"]==cases["original_optimal"]["h"]=="3/2"
assert cases["silent_phase_flip"]["p"]=="0" and cases["original_optimal"]["p"]=="1/55"
assert cases["max_r_zero_coherence"]["h"]=="0"
print(json.dumps({"source_coherence":"27/110","analytic_linear_gap_factor":"3*(r-1)**2/2","zero_coherence_interval":["3-sqrt(7)","sqrt(13)-3"],"controls":cases},sort_keys=True,indent=2))
