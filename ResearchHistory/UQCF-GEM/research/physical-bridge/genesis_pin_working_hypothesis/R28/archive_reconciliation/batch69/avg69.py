from pathlib import Path
import numpy as np
import pandas as pd
root=Path('Tmp/TOE/bridge_dark_sector_proxy_output/bridge_dark_sector_proxy_v4_seed_sweep')
src=root.with_suffix('.py').read_text().split('rows = []')[0]
a={}
for marker,indent in [('for _ in range(n_steps):',4),('vel_b = vel_half_b + 0.5*dt*acc_b',8)]:
    assert src.count(marker)==1
    line='snap.append((pos_b.copy(),vel_b.copy(),m_s.copy(),m_f.copy()))'
    src=src.replace(marker,(line+'\n'+' '*indent+marker) if indent==4 else (marker+'\n'+' '*indent+line))
exec(src,a)
runs={}
def L(x,v): return x[...,0]*v[...,1]-x[...,1]*v[...,0]
rows=pd.read_csv(root.with_suffix('.csv'))
for row in rows.itertuples():
    a['snap']=[]
    result=a['run'](row.beta_bridge,row.seed)
    assert abs(result['outer_ratio']-row.outer_ratio)<1e-9
    x,v,s,f=map(np.array,zip(*a['snap']))
    assert x.shape==(301,300,2) and np.isfinite(x).all() and np.isfinite(v).all()
    runs[row.beta_bridge,row.seed]=(x,v,s,f)
assert len(rows)==len(runs)==10
from scipy.spatial.distance import pdist
def forward(x,v,s,f,b,n):
    x,v,s,f=[u.copy() for u in (x,v,s,f)]
    def acc(x,s,f):
        den=s+f+1e-8
        lam=s/den
        mass=a['enclosed_mass'](x,.02,6.,extra_weight=b*(f/den))[1]
        return lam[:,None]*base(x)+(1-lam)[:,None]*a['radial_acc_from_mass'](x,mass-6.,1.,.08,power=1.)
    def base(x):return a['baseline_acc'](x,1.,.08,.02,6.)[0]
    force=acc(x,s,f)
    for _ in range(n):
        half=v+.005*force
        y=x+.01*half
        u=np.linalg.norm(base(y)-base(x),axis=1)
        s,f=.97*s+.03*u,.75*f+.25*u
        x=y
        force=acc(x,s,f)
        v=half+.005*force
    return x,v
def rms(x):return np.linalg.norm(x)/np.sqrt(300)
def rad(x):return np.linalg.norm(x,axis=-1)
for b in (3.2,3.4):
    X,V,S,F=[np.concatenate(t) for t in zip(*(z for (beta,k),z in runs.items() if beta==b))]
    R=rad(X)
    def dist(t):return pdist(t.reshape(len(t),-1))/np.sqrt(300)
    dr,dx,dv=map(dist,[R,X,V])
    i,j=np.triu_indices(len(X),1)
    print(b,'min',dr.min(),dx.min(),dv.min())
    for tol in [.005,.01,.02,.05,.1]:
        m=(dr<=tol)
        print(tol,m.sum(),((dx<=tol)&(dv<=tol*10)).sum())
    for mode,tol,mask in [('radius',.01,dr<=.01),('phase',.025,(dx<=.025)&(dv<=.25))]:
        if mode=="phase":continue
        n=20
        keep=mask&(i%301<=300-n)&(j%301<=300-n)
        I,J=i[keep],j[keep]
        print("sensitivity",[(dr<=q).sum() for q in (.0095,.01,.0105)])
        print(mode,'total eligible cross-seed lag range',mask.sum(),len(I),sum(I//301!=J//301),min(J-I),max(J-I))
        def gap(z,w):
            x,v=z
            y,u=w
            if mode=='radius':return rms(rad(x)-rad(y))/tol
            return max(rms(x-y)/tol,rms(v-u)/.25)
        def test(k,l):
            return forward(X[k],V[k],(S[k]+S[l])*0.5,(F[k]+F[l])*0.5,b,n)
        stats=[]
        for k,l in zip(I,J):
            A,B=(X[k+n],V[k+n]),(X[l+n],V[l+n])
            for idx,z in [(k,A),(l,B)]:
                assert all(np.array_equal(u,v) for u,v in zip(test(idx,idx),z))
            C,D=test(k,l),test(l,k)
            assert gap(C,D)>1
            stats.append([gap(A,B),gap(A,D),gap(C,B),gap(A,C),gap(D,B)])
            if stats[-1][-1]>1: print("switch",b,rows[rows.beta_bridge==b].iloc[k//301].seed,k%301,l%301,stats[-1][-1])
        t=np.array(stats)
        print('counts above one: natural A-vs-meanB meanA-vs-B switchA switchB',np.sum(t>1,axis=0))
        print('medians',np.median(t,axis=0))
        split=t[:,0]>1
        print('splits erased both, persist both, mixed',sum(split&(t[:,1]<=1)&(t[:,2]<=1)),sum(split&(t[:,1]>1)&(t[:,2]>1)),sum(split&((t[:,1]>1)!=(t[:,2]>1))))
        print('max natural minus worse common',max(t[:,0]-t[:,1:3].max(axis=1)))
