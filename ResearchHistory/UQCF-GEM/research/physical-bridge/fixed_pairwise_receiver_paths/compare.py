import numpy as np, runpy
from scipy.linalg import expm
from pathlib import Path
models=[]
for file in ('verify.py','second.py'):
    m=runpy.run_path(str(Path(__file__).with_name(file)))
    models.append(m)
K,W=[models[0][key] for key in ('K','W')]
def rho(m,i,time):
    H=m['H'][15*i:15*(i+1),15*i:15*(i+1)]
    out=(expm(-1j*time*H)@W[:,1]).reshape(5,3)
    return out.T@out.conj()
def law(r):
    return np.array([np.trace(op@r@op.conj().T).real for op in K])
def tv(p,q):return np.linalg.norm(p-q,1)/2
Z=np.diag([1,-1,1]);U=np.diag([1,1,-1])
for m in models:
    print('coupling norm in turns',np.hypot(m['g'],m['h']),'z drive magnitude',abs(m['k']))
    # For logical x only, the unguarded part has no u, so full rho_xu equals guarded rho_xu.
    for i in range(3):
        for time in np.linspace(0,1,51):
            r=rho(m,i,time)
            assert abs(law(r).sum()-1)<1.e-11
            assert np.max(abs(law(r)-law(Z@U@r@U@Z)))<1.e-12
            assert abs((law(r)-law(U@r@U))[3]-2*r[1,2].real/3)<1.e-12
for i in range(3):
    for time in (0,.1,.25,.5,1):
        a,b=[rho(m,i,time) for m in models]
        print('pointer',i,'time',time,'TV between models',tv(law(a),law(b)),'tag3',law(a)[3],law(b)[3],'TV spare flip model A',tv(law(a),law(U@a@U)))
        if time in (0,1): assert tv(law(a),law(b))<1e-11
        if time==.1 and i==0: assert tv(law(a),law(b))>1e-5
for m in models:
    # Tag 2 probability is rho_uu/3. For input x, active amplitude -1/2, plus component 1/sqrt(2).
    coeff=(2*np.pi*m['h'])**2/24
    print('tag 2 quadratic coefficient',coeff)
    for i in range(3):assert abs(law(rho(m,i,1e-6))[2]/1e-12-coeff)<.001
# Disturbance of a supplied binary spare-level test when its result is discarded.
for m in models:
    H=m['H'][:15,:15]
    psi=expm(-.25j*H)@W[:,1]
    p=np.linalg.norm(psi[2::3])**2
    split=psi.copy();split[2::3]=0
    tail=expm(-.75j*H)
    target=m['T'][:15,1]
    fidelity=sum(abs(np.vdot(target,tail@branch))**2 for branch in (split,psi-split))
    print('quarter spare probability',p,'post-test fidelity',fidelity)
    assert abs(fidelity-(1-2*p*(1-p)))<1e-11
from mpmath import iv as iv
for file,lo,hi in [('verify.py','11.5770','11.5771'),('second.py','11.5887','11.5888')]:
    ns={}
    exec(Path(__file__).with_name(file).read_text().split('S=sum(J)')[0],ns)
    c=(2*iv.pi*ns['h'])**2/24
    assert iv.mpf(lo)<c and c<iv.mpf(hi)
    print(file,'certified curvature coefficient',c)
