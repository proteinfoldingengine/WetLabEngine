from pathlib import Path
import sys, numpy as np, pandas as pd
root=Path(sys.argv[1])
sys.path.insert(0,str(root))
from challenge14_reproduction_sample import simple_bridge
d=pd.read_csv(root/'per_galaxy_summary.csv')
q=pd.read_csv(root/'rar_points.csv')
assert len(d)==d.galaxy.nunique()==171 and len(q)==d.n_points.sum()==3375
assert q.groupby('galaxy').size().eq(d.set_index('galaxy').n_points).all()
print('positive, tied, mean',sum(d.hybrid_improvement>0),sum(d.hybrid_improvement==0),round(d.hybrid_improvement.mean(),8))
for col in ['log10_vflat_obs','log10_vflat_bridge']:
    x,y=d.log10_m_baryon,d[col]
    print(col,round(np.mean((y-np.polyval(np.polyfit(x,y,1),x))**2)**.5,8))
print('missing',q[q.log10_g_bar.isna()].galaxy.tolist())
assert q.log10_g_bar.isna().sum()==2
t=q.dropna()
o,b,c=[np.sqrt(10**t['log10_g_'+i]*t.Rad) for i in ['obs','bar','bridge']]
cap=b+.65*np.maximum(o-b,0)
eps=1e-7
assert ((c>=b-eps)&(c<=cap+eps)).all()
move=c>b+eps
print('common rows, moved, at cap',len(t),sum(move),sum(move & (abs(c-cap)<eps)))
for v in [b,c,cap]:
    print('common log RMSE',round(np.mean((np.log10(v*v/t.Rad)-t.log10_g_obs)**2)**.5,8))
# Recover galaxy scores where all radii are present.
def rmse(x):
    return np.sqrt(((o-x)**2).groupby(t.galaxy).mean())
gain=(rmse(b)-rmse(c)).drop('UGC01281')
assert np.allclose(gain,d.set_index('galaxy').hybrid_improvement.loc[gain.index],atol=1e-7,rtol=0)
print('complete galaxy scores matched',len(gain))
for target in [20,40]:
    print('target, sample output',target,simple_bridge([1,2],[100,target],[10,10],[0,0],[0,0])[1][1])
