"""Separate direct inverse point check of the denominator-cleared border identity.
Uses prior direct model, compares all three scaled minors, not an interval cover.
"""
import importlib.util
from pathlib import Path
p=Path(__file__).with_name("verify.py")
spec=importlib.util.spec_from_file_location("polycert",p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
from mpmath import iv
from certify import block,g_original
from calibration import adjoint,conj,determinant,inverse,submatrix
from moving import phase
from late_separator import interval
from verify import target,dot
M=iv.mpf
def overlap(a,b):return not(a.a>b.b or b.a>a.b)
iv.dps=75
for v in (m.L,m.MID,m.R):
    b,*_=block(interval(v)); a=iv.matrix([g_original[2]*phase(interval(v)),g_original[3]])
    ell,mu,s=-M(13)/5,M(4)/3,1
    J=s*b+mu*inverse(iv,b)
    H=J[:2,:2]+ell*iv.eye(2)
    V=J[:2,2:]*a
    N=dot(g_original[:2,0],g_original[:2,0])
    L=dot(a,J[2:,2:]*a)-ell*N-mu-s*target(b)
    M0=iv.matrix([[H[0,0],H[0,1],V[0]],[H[1,0],H[1,1],V[1]],[conj(iv,V[0]),conj(iv,V[1]),L]])
    bb,d,A,e,n,TT,anti=m.chart(v,v)
    scale=m.val(m.mul(m.mul(d,d),m.mul(d,m.real(m.det(bb)))),M(0)).real
    ev=m.val(e,M(0)).real
    P=m.border(bb,d,A,e,n,TT,ell,mu,s)
    for k,p in enumerate(m.leading(P),1):
        observed=m.val(p,M(0)).real
        expected=determinant(iv,submatrix(iv,M0,range(k),range(k))).real*scale**k*(ev**2 if k==3 else 1)
        assert observed>0 and expected>0 and overlap(observed,expected),(v,k)
    # Check direct gap strictly positive; determinant equality also catches a mistaken target sign.
    gap=L-dot(V,inverse(iv,H)*V)
    assert gap>0
print("PASS separate direct bordered matrix: three scaled leading minors at each of three exact points.")
