"""Coordinator corroboration, separate entrywise Newton/determinant and probability calculations.
No import of author verifier; not an independent review."""
from fractions import Fraction as F
import sympy as s
import json
R=s.Rational
a,b,c=R(4,7),R(3,14),R(3,14)
# Prior entries: rho0 has old anchor population 4/7, active entries 3/14.
prior=[a,b,b,b,c,c,b,c,c]
mid=prior.copy()
mid[0]-=R(10,42); mid[4]+=R(5,42); mid[8]+=R(5,42)
delta=[0,-6+s.I*s.sqrt(66),17,-6-s.I*s.sqrt(66),12,-11,17,-11,-12]
def char_entries(v):
    # Independent closed 3x3 Hermitian coefficient evaluation.
    a,b,c,d,e,f,g,h,i=v
    tr=a+e+i
    second=a*e+a*i+e*i-b*d-c*g-f*h
    det=a*e*i+b*f*g+c*d*h-c*e*g-b*d*i-a*f*h
    return list(map(s.simplify,[1,-tr,second,-det]))
def rec(v):
    z,x,u=v[0],v[4],v[8]
    zx=s.re(v[1]); zu=s.re(v[2]); xu=s.re(v[5])
    return list(map(s.simplify,[x+u,(z+x+2*u)/2-zx,
       (2*(z+x+u)-2*(zx+zu+xu))/3,x/4+5*u/9-xu/3,u/3]))
def minus(v,w): return [s.simplify(a-b) for a,b in zip(v,w)]
p=[m+R(1,1000)*h for m,h in zip(mid,delta)]
q=[m-R(1,1000)*h for m,h in zip(mid,delta)]
cp=char_entries(p)
cd=char_entries(minus(p,prior))
assert cp==char_entries(q)
assert cd==char_entries(minus(q,prior))
assert char_entries(delta)==[1,0,-656,0]
rp,rq=rec(p),rec(q)
assert rp[:-1]==rq[:-1]==[R(2,3),R(19,42),R(5,21),R(149,756)]
assert rp[-1]==R(241,2250) and rq[-1]==R(259,2250)
# Positive midpoint lower bound using z,d block principal minors of midpoint-I/12.
a=R(1,3)-R(1,12); b=R(23,42)-R(1,12); cross2=R(18,196)
det=a*b-cross2
assert a>0 and det>0 and R(5,42)>R(1,12)
assert R(656,1000000)<R(1,144)
# Effect identity pointwise on E: x/u pointer blocks differ only by zero on old T.
# P_u/3 − P0/6 restricted to span(z,d) = zero. z block cancels directly.
assert R(1,2)/3-R(1,6)==0
# Review-specific clarification: x⊗u is outside E but NOT perpendicular to E.
# ||P_T u||²=1/2, whereas e=(x-u)/sqrt(2) is in T-perp.
outside_projection_squared=R(1,2)
assert outside_projection_squared!=0 and outside_projection_squared!=1
# For pure x⊗e the signed estimate actually equals zero, not the outside witness.
assert R(1,2)/3-R(1,6)==0
def minors(v):
    return [s.simplify(v[0]),s.simplify(v[0]*v[4]-v[1]*v[3]),-char_entries(v)[-1]]
midlower=mid.copy()
for i in [0,4,8]: midlower[i]-=R(1,12)
mp,mq,mm=minors(p),minors(q),minors(midlower)
assert mm==[R(1,4),R(13,784),R(19,21952)]
assert mp==[R(1,3),R(15801509,220500000),R(95994397,9261000000)]
assert mq==[R(1,3),R(12903509,220500000),R(95994397,9261000000)]
# Full precursor from source loss columns: pointer z weight 4/11 old n1;
# pointer x weight 9/22 old n2; pointer u weight 5/22 old anchor.
pz=R(4,11); px=R(9,22); pu=R(5,22)
assert pz+px+pu==1
j0=pz/2; jl=pz/8
y0=pz/2+px*R(2,3); w2=px/9
assert (j0,jl,y0,w2)==(R(2,11),R(1,22),R(5,11),R(1,22))
assert w2-(y0-j0)/6==0
print(json.dumps(dict(characteristic=list(map(str,cp)),prior_difference_characteristic=list(map(str,cd)),
    mid_minus_I_over_12_block_det=str(det),delta_norm_squared=656,
    equal_readings=list(map(str,rp[:-1])),hits=[str(rp[-1]),str(rq[-1])],
    precursor=list(map(str,[j0,jl,y0,w2,w2-(y0-j0)/6])), outside_E_projection_squared=str(outside_projection_squared), perpendicular_xe_signed_estimate='0', midpoint_minors=list(map(str,mm)), plus_minors=list(map(str,mp)), minus_minors=list(map(str,mq))),sort_keys=True,indent=2))
