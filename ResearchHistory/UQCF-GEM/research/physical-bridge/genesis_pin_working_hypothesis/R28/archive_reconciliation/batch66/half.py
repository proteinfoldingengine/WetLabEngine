"""Two constructed zero-trace starts. Run at the root of the frozen checkout."""
from pathlib import Path
import numpy as np
a={}
exec(Path('Tmp/TOE/bridge_dark_sector_proxy_output/bridge_dark_sector_proxy_v4_seed_sweep.py').read_text().split('rows = []')[0],a)
dt=.01
def force(x,prev=None):
    now=a['baseline_acc'](x,1.,.08,.02,6.)[0]
    acc=a['bridge_acc'](x,now,now if prev is None else prev,np.zeros(300),np.zeros(300),.03,.25,3.2,1e-8,.02,6.,1.,.08)[0]
    return acc,now
X=np.zeros((300,2))
X[:,0]=np.r_[np.linspace(.1,.9,299),1.]
def path(d):
    x=X.copy()
    x[-1,0]-=d
    acc0,prev=force(x)
    v0=-.5*dt*acc0
    v0[-1,0]+=d/dt
    half=v0+.5*dt*acc0
    x1=x+dt*half
    def update(x,prev,s,f):
        now=a['baseline_acc'](x,1.,.08,.02,6.)[0]
        acc,s,f,_,_=a['bridge_acc'](x,now,prev,s,f,.03,.25,3.2,1e-8,.02,6.,1.,.08)
        return acc,now,s,f
    acc1,prev,s,f=update(x1,prev,np.zeros(300),np.zeros(300))
    v1=half+.5*dt*acc1
    incoming=v1+.5*dt*acc1
    x2=x1+dt*incoming
    acc2,_,_,_=update(x2,prev,s,f)
    v2=incoming+.5*dt*acc2
    x3=x2+dt*(v2+.5*dt*acc2)
    return x2,incoming,x3,acc2
A=path(0.)
def gap(d): return path(d)[1][-1,0]-A[1][-1,0]
lo,hi=1e-5,1e-4
print('bracket',gap(lo),gap(hi))
assert gap(lo)<0<gap(hi)
for _ in range(60):
    mid=(lo+hi)*.5
    if gap(mid)>0: hi=mid
    else: lo=mid
B=path(mid)
print('d',mid)
for i in (0,1): print('max phase discrepancy',np.max(abs(A[i]-B[i])))
for q in (A,B): print('outer x2 incoming x3 acc2',*(u[-1,0] for u in q))
print('next radius separation',B[2][-1,0]-A[2][-1,0])
assert all(np.max(abs(A[i]-B[i]))<1e-14 for i in (0,1))
assert abs(A[2][-1,0]-B[2][-1,0])>1e-8
