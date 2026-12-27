"""Direct high-precision five-ray matrix controls for the certified splice."""
import json
from pathlib import Path
from mpmath import mp
from calibration import fixture, trace
mp.dps=65
M=mp.mpf
v=M(3)/4
p,q,z,ratio,ell,ya,yb,za,zb,u,*_=fixture(mp,v)
B=mp.matrix([[1,q,ell,ell],[q,1,za,zb],[ell,mp.conj(za),1,u],[ell,mp.conj(zb),mp.conj(u),1]])
g=mp.matrix([p,z,mp.conj(ya),mp.conj(yb)])
B0=mp.matrix(B)
B0[2,3]=mp.mpc(1,8)/9
B0[3,2]=mp.conj(B0[2,3])
norm=mp.sqrt(p*p+z*z)
tol=M("1e-52")
def gram(b,column):
    return mp.matrix([[b[i,j] if i<4 and j<4 else column[i] if i<4 else mp.conj(column[j]) if j<4 else M(1) for j in range(5)] for i in range(5)])

origin=gram(B0,g)
tr2,tr3=trace(origin**2),trace(origin**3)
switch=[M(x)/10**6 for x in (-532549,-706160,-519471,0)]
right=[M(x)/10**6 for x in json.loads(Path(__file__).with_name("coeff.txt").read_text())[12]]
def from_rotation(r,sh):
    a,b,c,h=sh
    T=v*(1-v)*r
    tangent=mp.matrix([mp.mpc(-a*z,b),mp.mpc(a*p,c)])
    tnorm=mp.norm(tangent)
    angle=2*mp.atan(T*tnorm/norm)
    site=mp.cos(angle)*g[:2,0]+norm*mp.sin(angle)*tangent/tnorm
    return mp.matrix([site[0],site[1],g[2]*mp.exp(2j*mp.atan(T*h)),g[3]])

def sample(sh):
    lo,hi=M(95)/100,M(125)/100
    def err(r):
        return trace(gram(B,from_rotation(r,sh))**3)-tr3
    assert err(lo)>0 and err(hi)<0
    for _ in range(190):
        mid=(lo+hi)/2
        if err(mid)>0:
            lo=mid
        else:
            hi=mid
    col=from_rotation((lo+hi)/2,sh)
    G=gram(B,col)
    assert abs(trace(G**2)-tr2)<tol and abs(trace(G**3)-tr3)<tol
    assert abs(abs(col[2])-abs(g[2]))<tol and col[3]==g[3]
    ev=mp.eighe(G,eigvals_only=True)
    assert ev[0]>0
    perm=(4,3,1,2,0)
    unit=[mp.exp(mp.j*M(k)/19) for k in range(5)]
    moved=mp.matrix([[unit[i]*G[perm[i],perm[j]]*mp.conj(unit[j]) for j in range(5)] for i in range(5)])
    baseline=mp.matrix([[unit[i]*origin[perm[i],perm[j]]*mp.conj(unit[j]) for j in range(5)] for i in range(5)])
    assert abs(moved[0,3]/baseline[0,3]-mp.conj(col[2]/g[2]))<tol
    assert max(abs(x-y) for x,y in zip(mp.eighe(moved,eigvals_only=True),ev))<tol
    assert abs(trace(moved**2)-tr2)<tol and abs(trace(moved**3)-tr3)<tol
    return col,G

for k in range(5):
    t=M(k)/4
    col,G=sample([(1-t)*x+t*y for x,y in zip(switch,right)])
    if k==0:
        assert abs(mp.im(col[2]/g[2]))<tol
    else:
        assert mp.im(col[2]/g[2])>0
    if k==2:
        col[2]=g[2]
        assert abs(trace(gram(B,col)**3)-tr3)>M("1e-6")
col,_=sample([*switch[:3],-M(1)/100])
assert mp.im(col[2]/g[2])<0
print("PASS six direct full-Gram point controls, exact anchors, two trace checks and rephase/permutation covariance")
print("PASS forced phase-reset rejects cubic target; both anchored phase signs occur in the connected fiber")
