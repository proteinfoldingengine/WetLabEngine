import sys
from check import d,q,t,o,b,c,rmse,np
assert not q.duplicated(['galaxy','Rad']).any()
missing=q[q.log10_g_bar.isna()]
assert list(missing.Rad)==[0.08,0.23] and set(missing.galaxy)=={'UGC01281'}
ties=d[d.hybrid_improvement==0]
assert len(ties)==10 and (ties.vflat_bridge>ties.vflat_obs).all()
print('Flat velocity above observation in all ten radial ties')
print('UGC01281 stored vs complete rows',round(d.set_index('galaxy').loc['UGC01281','hybrid_improvement'],6),round((rmse(b)-rmse(c)).loc['UGC01281'],6))
for fraction in (.5,.65,1):
    v=b+fraction*np.maximum(o-b,0)
    print(fraction,round(np.mean((np.log10(v*v/t.Rad)-t.log10_g_obs)**2)**.5,8))
