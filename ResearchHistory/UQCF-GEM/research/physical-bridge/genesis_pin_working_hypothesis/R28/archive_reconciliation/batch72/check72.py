"""Run beside the pinned runner.py and scores.csv with numpy and pandas."""
import csv, itertools, collections, sys
import runner as r
import numpy as np
import pandas as pd
rows=list(csv.DictReader(open('scores.csv')))
assert len(rows)==840
F=sorted({x['source_family'] for x in rows})
def errors(bits,cap):
    d=collections.defaultdict(collections.Counter)
    for x in rows:
        d[x['v921_observable_quotient'],cap and x['steps']=='64',bits[F.index(x['source_family'])]][x['true_class']]+=1
    return sum(sum(c.values())-max(c.values()) for c in d.values())
for cap in [False,True]:
    scores=[min(errors(b,cap) for b in itertools.product(range(n),repeat=4)) for n in range(1,5)]
    print('cap',cap,scores)
    assert scores==([312,70,0,0] if not cap else [124,0,0,0])
cfg=r.RunConfig(nt=10,defects=5,train_nx=20)
def frame(seed,mode):
    c=r.RunConfig(nt=10,defects=5,train_nx=20,seed=seed)
    return r.compute_feature_frame(r.FrozenPhysics(c).render(20,mode),c)
train={m:frame(832,m) for m in cfg.train_modes}
law=r.fit_compact_law(pd.concat(train.values(),ignore_index=True))
metrics=[]
for m in cfg.test_modes:
    df=frame(832,m)
    if m in train: assert df.equals(train[m])
    rows0,compat=r.evaluate_law(df,law)
    metrics.append([np.mean([x['r2'] for x in rows0]),compat])
    print(m,len(df),m in train,*metrics[-1])
print('mean',np.mean(metrics,axis=0))
assert np.allclose(np.mean(metrics,axis=0),[.86181964635,.89194419348],rtol=0,atol=1e-8)
# Inspect the original computed arrays on return, without changing the runner.
res=[]
def capture(frame,event,arg):
    if event!='return' or frame.f_code is not r.compute_feature_frame.__code__:return
    v=frame.f_locals
    D,dx,K=v['D'],v['dx'],v['K']
    a,b=v['Mx'],v['My']
    res.append([np.max(abs(v['K2']-K*K/2)),np.max(abs(a+D(K,dx,axis=1)/2)),np.max(abs(b+D(K,dx,axis=2)/2)),np.max(abs(D(b,dx,axis=1)-D(a,dx,axis=2)))])
test=[]
for seed in range(833,853):
    for m in cfg.test_modes:
        sys.setprofile(capture)
        try:df=frame(seed,m)
        finally:sys.setprofile(None)
        results,compat=r.evaluate_law(df,law)
        test.append([np.mean([x['r2'] for x in results]),compat])
assert len(res)==100 and np.max(res)<1e-10
print('max identity and curl residuals',np.max(res,axis=0))
print('new seeds mean/min/max',np.mean(test,axis=0),np.min(test,axis=0),np.max(test,axis=0))
print('new pulse mean',np.mean(test[4::5],axis=0))
# Relax only the defining gradient equation. Keep H, J and divergence.
counter=[]
def test_relaxation(frame,event,arg):
    if event!='return' or frame.f_code is not r.compute_feature_frame.__code__:return
    v=frame.f_locals
    D,dx=v['D'],v['dx']
    a,b=v['Mx'],v['My']
    d1=lambda x:D(x,dx,axis=1)
    d2=lambda x:D(x,dx,axis=2)
    p,q=a-b,b+a
    counter.append([np.max(abs((d1(p)+d2(q))-(d1(a)+d2(b)))),np.max(abs(d1(q)-d2(p)))])
for mode in cfg.test_modes:
    sys.setprofile(test_relaxation)
    try:frame(832,mode)
    finally:sys.setprofile(None)
print('divergence change and new absolute curl, maxima by mode',counter)
assert len(counter)==5 and all(d<1e-12 and c>0.01 for d,c in counter)
# Directly test both signs on the same grid, without changing field definitions upstream.
pairs=[]
def check_pair(frame,event,arg):
    if event!='return' or frame.f_code is not r.compute_feature_frame.__code__:return
    v=frame.f_locals
    D,dx,a,b=(v[k] for k in ('D','dx','Mx','My'))
    d1=lambda x:D(x,dx,axis=1)
    d2=lambda x:D(x,dx,axis=2)
    div=lambda x,y:d1(x)+d2(y)
    curl=lambda x,y:d1(y)-d2(x)
    peak=lambda x:float(np.max(abs(x)))
    p,q=a-b,b+a
    u,w=a+b,b-a
    pairs.append([peak(div(p,q)-div(a,b)),peak(div(u,w)-div(a,b)),
                  peak(np.hypot(p,q)-np.hypot(u,w)),peak(curl(p,q)+curl(u,w)),
                  peak(curl(p,q)-div(a,b))])
for mode in cfg.test_modes:
    sys.setprofile(check_pair)
    try:frame(832,mode)
    finally:sys.setprofile(None)
assert len(pairs)==5 and np.max(pairs)<1e-12
print('max divergence differences (+,-), norm difference, curl sum, curl minus divergence',np.max(pairs,axis=0))
