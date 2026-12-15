"""Run OPENBLAS_NUM_THREADS=1 python necessity.py in the same directory as relational.py."""
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    import relational as r
import numpy as np
from itertools import permutations
p=r.p
I=np.eye(81)
same=sum(np.kron(r.G[i],p.pr(r.I[i])) for i in range(3))
other=r.H
checks=[]
def ck(v,w):
    e=np.linalg.norm(np.asarray(v)-np.asarray(w))
    assert e<1e-11,e
    checks.append(e)
ck(same@other,0)
for H in (same,other):
    ck(H@H,H);ck(H@np.kron(r.V,r.I),0)
print('rank match, different',np.linalg.matrix_rank(same),np.linalg.matrix_rank(other))
for d,i,j in permutations(range(3)):
    A=r.axes(d,i,j)
    for t in np.linspace(0,np.pi/2,9):
        for ph in [0,.47,1.4]:
            q=np.cos(t)*r.I[i]+np.exp(1j*ph)*np.sin(t)*r.I[d]
            quiet=np.cos(t)*r.I[i]+np.exp(1j*ph)*np.sin(t)*r.I[j]
            F=r.write(q)@A
            for H in (same,other):
                ck(H@r.write(quiet)@A,0)
                ck(H@r.write(r.I[d])@A,0)
                ck(F.conj().T@H@F,np.diag([0,np.cos(t)**2*np.sin(t)**2/3]))
    F=r.write(p.unit(r.I[d]+r.I[i]))@A
    for name,M in [('original',r.M),('altered',np.array([[9,-6],[-6,5]])/14)]:
        s=r.act(F,M);s=s/p.tr(s)
        pair=r.tr_old(s);old=r.tr_pair(s)
        result=r.act(r.R,s)
        error=r.dist(r.tr_old(r.act(r.R,np.kron(pair,old))),r.tr_old(result))
        ck(error,0.10080941507026529 if name=='original' else 0.1308393470673333)
        if (d,i,j)==(0,1,2): print(name,'product error',error)
        for a,b in [(0,0),(1,0),(0,1),(1,1),(.25,.75),(.5,.5)]:
            U=I+(np.exp(-1j*np.pi*a)-1)*same+(np.exp(-1j*np.pi*b)-1)*other
            out=r.act(U,s)
            ck(r.tr_pair(out),old)
            change=np.diag(p.red(r.tr_old(out)-pair))
            expected=np.zeros(3)
            expected[i]=2/33*np.sin(np.pi*a/2)**2
            expected[d]=2/33*np.sin(np.pi*b/2)**2
            expected[j]=-expected[i]-expected[d]
            ck(change,expected)
            if (d,i,j)==(0,1,2) and name=='original':
                print('phases/pi match, different',a,b,'population changes d,i,j',change.real.round(8))
print('PASS',len(checks),'additional checks; maximum residual',max(checks))
