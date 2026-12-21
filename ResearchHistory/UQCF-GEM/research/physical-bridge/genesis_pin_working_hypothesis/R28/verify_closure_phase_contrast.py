"""Deterministic finite exact controls. Python 3.12, SymPy 1.14, no seed."""
from sympy import Matrix, eye, zeros, sqrt, Rational as R, I, simplify, conjugate
import json

z,x,u=eye(3).columnspace()
P=lambda v: v*v.H
X,T=P(x),P(u)
C=Matrix([[0,0,0],[0,R(1,4),-R(1,6)],[0,-R(1,6),R(5,9)]])
dplus,dminus=(x+u)/sqrt(2),(x-u)/sqrt(2)
ps=[P(x),P(dplus),P(dminus)]
checks={}
def eq(name,a,b):
    if isinstance(a,Matrix):
        assert (a-b).applyfunc(simplify)==zeros(*a.shape),name
    else: assert simplify(a-b)==0,(name,a,b)
    checks[name]=True
def mass(A,rho): return simplify((A*rho).trace())
def out(ks,rho): return sum((K*rho*K.H for K in ks),zeros(3)).applyfunc(simplify)
def tp(ks): return sum((K.H*K for K in ks),zeros(3))
def adj(ks,A): return sum((K.H*A*K for K in ks),zeros(3))
def unit(z1,u1,x1=x): return Matrix.hstack(z1,x1,u1)
def readings(name,ks,expect=True):
    eq(name+"_tp",tp(ks),eye(3))
    rx,rp,rm=[out(ks,p) for p in ps]
    delta=simplify(mass(C,rm)-mass(C,rp))
    p=mass(T/3,rp)
    if expect:
        eq(name+"_fixed_precursor",rx,X)
        A=adj(ks,C); B=adj(ks,T)
        eq(name+"_delta",delta,-2* (x.H*A*u)[0].as_real_imag()[0])
        eq(name+"_p",p,(u.H*B*u)[0]/6)
        overlap=sum(conjugate((x.H*K*x)[0])*(u.H*K*u)[0] for K in ks)
        eq(name+"_stinespring_overlap",delta, simplify(overlap.as_real_imag()[0]/3))
        eq(name+"_receiver_component",p,sum(abs((u.H*K*u)[0])**2 for K in ks)/6)
        assert simplify(p-R(3,2)*delta**2)>=0
        assert simplify(abs(delta))<=R(1,3)
    return [str(delta),str(p),str(mass(C,rp)),str(mass(T,rx))]
eq("reflection",(2*X-eye(3))*dplus,dminus)
eq("original_precursor_closure",mass(C,X),R(1,4))
eq("original_focus_closure",mass(C,P(dplus)),R(17,72))
eq("original_twin_closure",mass(C,P(dminus)),R(41,72))
results={}
# Direct Kraus action and exact Heisenberg cross-element comparisons.
for a in [R(-1),R(-3,5),R(0),R(3,5),R(1)]:
    b=sqrt(1-a*a); U=unit(a*z-b*u,a*u+b*z)
    name="real_"+str(a)
    results[name]=readings(name,[U])
    eq(name+"_saturation",mass(T/3,out([U],P(dplus))),a*a/6)
    eq(name+"_contrast",mass(C,out([U],P(dminus)))-mass(C,out([U],P(dplus))),a/3)
    eq(name+"_global_recovery",U.H*U,eye(3))
# Full positive contrast implies identity on all 4 active matrix units;
# direct exact controls of both signs, and quadrature blindness.
U=unit(z,I*u)
results["i_phase"]=readings("i_phase",[U])
eq("i_phase_zero_real_contrast",mass(C,out([U],P(dminus)))-mass(C,out([U],P(dplus))),0)
eq("i_phase_nonzero_response",mass(T/3,out([U],P(dplus))),R(1,6))
di=(x+I*u)/sqrt(2); dni=(x-I*u)/sqrt(2)
eq("i_phase_other_quadrature",mass(C,out([U],P(dni)))-mass(C,out([U],P(di))),-R(1,3))
for i in (x,u):
    for j in (x,u): eq("identity_unit_"+str(i.T)+str(j.T),out([eye(3)],i*j.H),i*j.H)
# Both original closure retests still allow silence (an exact globally
# isometric extension; Kraus outputs indexed by environment).
K0=Matrix.hstack(zeros(3,1),x,z/3)
K1=Matrix.hstack(z,zeros(3,1),sqrt(8)*x/3)
ks=[K0,K1]
results["silent_retests"]=readings("silent_retests",ks)
eq("silent_retests_focus",mass(C,out(ks,P(dplus))),R(17,72))
eq("silent_retests_twin",mass(C,out(ks,P(dminus))),R(17,72))
eq("silent_retests_response",mass(T,out(ks,P(dplus))),0)
# Remove precursor closure alone: rotate into quiet subspace.
U=unit(u,(x+z)/sqrt(2),(z-x)/sqrt(2))
results["no_precursor_closure"]=readings("no_precursor_closure",[U],False)
eq("no_precursor_closure_silent",mass(T,out([U],X)),0)
eq("no_precursor_closure_gap",mass(C,out([U],P(dminus)))-mass(C,out([U],P(dplus))),R(1,4))
eq("no_precursor_closure_p",mass(T,out([U],P(dplus))),0)
# Remove precursor silence alone: d+->x, d-->phase*u and x has C=1/4.
phase=(11+I*sqrt(23))/12
U=unit(z,(x-phase*u)/sqrt(2),(x+phase*u)/sqrt(2))
results["no_precursor_silence"]=readings("no_precursor_silence",[U],False)
eq("no_precursor_silence_retest",mass(C,out([U],X)),R(1,4))
eq("no_precursor_silence_p",mass(T,out([U],P(dplus))),0)
eq("no_precursor_silence_gap",mass(C,out([U],P(dminus)))-mass(C,out([U],P(dplus))),R(11,36))
# Remove common channel: reset each probe separately (each has a unitary
# realization on that input; not one common linear map).
eq("separate_focus_silent",mass(T,P(z)),0)
eq("separate_gap",mass(C,P(u))-mass(C,P(z)),R(5,9))
# Simultaneous basis permutation & phase frame change: direct trace invariant.
F=Matrix.hstack(I*u,z,x)
Q=unit(R(3,5)*z-R(4,5)*u,R(3,5)*u+R(4,5)*z)
for A in (C,T):
    for p in ps:
        eq("frame_"+str(A)+str(p),mass(F*A*F.H,out([F*Q*F.H],F*p*F.H)),mass(A,out([Q],p)))
# Exact source support audit: all nonzero Z tensor P0 success blocks
# on two old rays after upstream pointer P0 are proportional to d+.
S=X+T
n2=(z+x+u)/sqrt(3); n0=z
eq("source_raw_ray",S*n2,sqrt(R(2,3))*dplus)
eq("source_anchor_killed",S*n0,zeros(3,1))
eq("source_twin_orthogonal", (dplus.H*dminus)[0],0)
print(json.dumps({"checks_passed":len(checks),"cases_delta_response_closure_precursor_u":results,
                  "source":"raw d+ only; settled zero; twin not a supported success ray"},sort_keys=True,indent=2))

