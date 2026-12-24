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
for b in (3.2,3.4):
    X,V,S,F=map(np.array,zip(*(z for (beta,k),z in runs.items() if beta==b)))
    ell=L(X,V)[:,:,0]
    gap=min(np.min(abs(u[:,None]-v)) for i,u in enumerate(ell) for v in ell[:i])
    drift=np.max(abs(ell-ell[:,0:1]))
    # Choose a fixed label per run and check every pair via an increasing angle.
    j=np.argmax(np.linalg.norm(X[:,0],axis=-1),axis=1)
    y=X[np.arange(5),:,j]
    angle=np.unwrap(np.arctan2(y[...,1],y[...,0]),axis=1)
    delta=np.diff(angle,axis=1).min()
    span=np.ptp(angle,axis=1).max()
    assert gap>0 and delta>0 and span<2*np.pi
    print(b,'L gap/drift, labels, min angle step/max span',gap,drift,j,delta,span)
    for z in (X,np.linalg.norm(X,axis=-1),np.concatenate([X,V],axis=-1)):
        assert len(np.unique(z.reshape(1505,-1),axis=0))==1505
    print('1505 unique positions, radii and phase snapshots')
    # Compare with zeroing both traces before the drift, holding x,v fixed.
    errors=[]
    for x,v in zip(X,V):
        for k in range(1,300):
            u=x[k]
            acc=a['bridge_acc'](u,*[a['baseline_acc'](u,1.,.08,.02,6.)[0]]*2,
                np.zeros(300),np.zeros(300),.03,.25,b,1e-8,.02,6.,1.,.08)[0]
            z=u+.01*(v[k]+.005*acc)
            errors.append(np.linalg.norm(np.linalg.norm(z,axis=1)-np.linalg.norm(x[k+1],axis=1))/np.sqrt(300))
    print('reset RMS radius min median max',len(errors),np.min(errors),np.median(errors),np.max(errors))
    assert np.min(errors)>0
for beta,k in runs:
    if beta!=3.2: continue
    x,v,s,f=runs[beta,k]
    X,V,S,F=runs[3.4,k]
    assert all(np.array_equal(u[:2],w[:2]) for u,w in [(x,X),(s,S),(f,F)])
    assert np.array_equal(v[0],V[0]) and not np.array_equal(v[1],V[1])
    assert not np.array_equal(x[2],X[2])
print('five cross-coupling first drift matches, velocities differ')
