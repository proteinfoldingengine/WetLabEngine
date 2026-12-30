import numpy as np, pandas as pd
from pathlib import Path
root=Path('Tmp/TOE/bridge_dark_sector_proxy_output')
stem='bridge_dark_sector_proxy_v4_seed_sweep'
ns={}
exec((root/(stem+'.py')).read_text().split('rows = []')[0],ns)
data=pd.read_csv(root/(stem+'.csv'))
original=ns['bridge_acc']
curve=ns['radial_curve']
def fixed(pos,now,prev,s,f,slow,fast,beta,eps,m,c,G,h):
    # No history. Preserve the two force laws and the beta coupling.
    half=np.full(len(pos),0.5)
    _,mass=ns['enclosed_mass'](pos,m,c,extra_weight=beta*half)
    branch=ns['radial_acc_from_mass'](pos,mass-c,G,h,power=1.)
    return 0.5*(now+branch),s,f,half,half
def capture(p,v):
    snapshots.append((p.copy(),v.copy()))
    return curve(p,v)
ns['radial_curve']=capture
def common(pair,domain,fixed_grid=False):
    # Same edges for both curves. Use only occupied pairs in outer nine bins.
    R=[np.linalg.norm(p,axis=1) for p,v in domain]
    edges=np.linspace(max(.2,*[r.min() for r in R]),min(r.max() for r in R),19)
    if fixed_grid: edges=np.linspace(.2,6.,19)
    def bins(p,v,r):
        u=(p[:,0]*v[:,1]-p[:,1]*v[:,0])/r
        return [u[(r>=l)&(r<h)].mean() if ((r>=l)&(r<h)).any() else np.nan for l,h in zip(edges[9:-1],edges[10:])]
    a,b=np.array([bins(p,v,r) for (p,v),r in zip(pair,[np.linalg.norm(p,axis=1) for p,v in pair])])
    ok=np.isfinite(a+b)
    if not fixed_grid and len(domain)==4:
        for p,v in domain:
            ok &= np.isfinite(bins(p,v,np.linalg.norm(p,axis=1)))
    if not ok.any(): return np.nan
    return b[ok].mean()/(a[ok].mean()+1e-8)
def angular(p,v): return p[:,0]*v[:,1]-p[:,1]*v[:,0]
errors=[]
results=[]
for row in data.itertuples():
    snapshots=[]
    ns['bridge_acc']=original
    t=ns['run'](row.beta_bridge,row.seed)
    results.append([row.beta_bridge,row.seed,row.outer_ratio,t['outer_ratio']])
    before=snapshots.copy()
    snapshots=[]
    ns['bridge_acc']=fixed
    u=ns['run'](row.beta_bridge,row.seed)
    simple=snapshots.copy()
    snapshots=[]
    def matched(*args):
        if matched.first:
            matched.first=False
            return original(*args)
        return fixed(*args)
    matched.first=True
    ns['bridge_acc']=matched
    ns['run'](row.beta_bridge,row.seed)
    domain=before+simple[1:]+snapshots[1:]
    j0=angular(*ns['sample_disk'](300,2.,6.,6.,1.,row.seed))
    for p,v in domain:
        r=np.linalg.norm(p,axis=1)
        vt=-v[:,0]*np.sin(np.arctan2(p[:,1],p[:,0]))+v[:,1]*np.cos(np.arctan2(p[:,1],p[:,0]))
        errors.append((max(abs(angular(p,v)-j0)),max(abs(vt-j0/r))))
    print("max radii",*[round(np.linalg.norm(p,axis=1).max(),3) for p,v in domain])
    results[-1].extend([u['outer_ratio'],common(before,domain),common(simple,domain),common(snapshots,domain),common(before,before),common(before,domain,True),common(simple,domain,True)])
    assert abs(row.outer_ratio-t['outer_ratio'])<1e-9
out=pd.DataFrame(results,columns=['beta','seed','saved','replay','fixed','shared_memory','shared_fixed','matched_start','pair_only','grid_memory','grid_fixed'])
print(out.round(6).to_string(index=False))
print(out.groupby('beta').mean().round(6).to_string())
print('available',out.iloc[:,2:].count().tolist())
print('above one', (out.iloc[:,2:]>1).sum().tolist())

# Same current position and same present acceleration change, different stored inputs.
pos=np.array([[1.,0.]])
acc=ns['baseline_acc'](pos,1.,.08,.02,6.)[0]
for lag in [0,10]:
    # A unit pulse, lag zero updates, then the present zero change.
    q=original(pos,acc,acc,np.array([.03*.97**lag]),np.array([.25*.75**lag]),.03,.25,3.2,1e-8,.02,6.,1.,.08)
    print('lag',lag,'lambda, acceleration',q[3][0],q[0][0,0])
print('particle endpoints, max angular momentum and tangential speed errors',len(errors)*300,np.max(errors,axis=0))
assert np.max(errors)<1e-8
