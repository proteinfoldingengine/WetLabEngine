from pathlib import Path
import runpy
import numpy as np
import pandas as pd
root=Path('Tmp/TOE')
a=runpy.run_path(str(root/'bridge_repro_sequence_rounds_3_to_6/bridge_vs_mond_sparc_runner.py'))
archive=pd.read_csv(root/'Sparc_runner/sparc_full_sample_summary.csv').set_index('galaxy')
names=['bar','bridge','simple','standard','rar']
rows=[]
for name in ['NGC2403','NGC3198','NGC6503']:
    _,d=a['load_rotmod'](root/'great_grok_challenge_bridge_sparc_holdout_pack'/(name+'_rotmod.dat'))
    def curves(d):
        return np.stack([a['baryonic_baseline'](d).Vbar]+[a[k](d).Vmodel for k in ['bridge_curve_diskweighted','mond_simple_curve','mond_standard_curve','rar_empirical_curve']],axis=1)
    v=curves(d)
    assert np.array_equal(v,curves(d.assign(Vobs=0.)))
    e=v-d.Vobs.to_numpy()[:,None]
    rmse=np.sqrt((e**2).mean(0))
    np.testing.assert_allclose(rmse[:2],archive.loc[name,['rmse_bar','rmse_bridge']].values,rtol=0,atol=1e-9)
    rows.append(e)
    print(name,len(e),rmse.round(5),'nearest counts',np.bincount(abs(e).argmin(1),minlength=5),'normalized RMS',np.sqrt(((e/d.errV.to_numpy()[:,None])**2).mean(0)).round(4))
    print('inner outer',*[np.sqrt((e[q]**2).mean(0)).round(4) for q in [d.R<=d.R.median(),d.R>d.R.median()]])
print(names,'mean',np.mean([np.sqrt((e**2).mean(0)) for e in rows],0).round(6),'pooled',np.sqrt((np.vstack(rows)**2).mean(0)).round(6))

# Independent review control. Test all nonempty inner prefixes with outer data left.
e=rows[1]
for n in range(1,len(e)):
    bar,bridge=np.sqrt((e[:n,:2]**2).mean(0))
    if n in (22,24,25): print('NGC3198 inner',n,round(bar,6),round(bridge,6),round(bridge-bar,6))
    if n>=25: assert bridge<bar
