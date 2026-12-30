from pathlib import Path
import runpy, numpy as np
root=Path('Tmp/TOE')
code=root/'bridge_repro_sequence_rounds_3_to_6'
for script in ['bridge_sparc_colab_runner','bridge_vs_mond_sparc_runner','bridge_round4_structure_runner','bridge_round5_structure_diagnostics']:
    env=runpy.run_path(str(code/(script+'.py')))
    fn=env.get('bridge_curve_diskweighted') or env['bridge_curve']
    key='Vbridge' if script=='bridge_sparc_colab_runner' else 'Vmodel'
    def predict(d): return fn(d)[key].to_numpy()
    print(script)
    for name in ['NGC2403','NGC3198','NGC6503']:
        _,d=env['load_rotmod'](root/'great_grok_challenge_bridge_sparc_holdout_pack'/(name+'_rotmod.dat'))
        y=predict(d)
        assert np.isfinite(y).all()
        for j in range(len(d)):
            q=d.copy()
            q.iloc[j,q.columns.get_loc('Vobs')]+=100
            assert np.array_equal(predict(q),y)
        n=len(d)//2
        delta=max(abs(predict(d.iloc[:n].copy())-y[:n]))
        v=np.sqrt(d.Vgas**2+d.Vdisk**2+d.Vbul**2)
        def err(x): return np.mean((d.Vobs-x)**2)**.5
        print(name,len(d),*(round(float(x),6) for x in [err(v),err(y),err(v)-err(y),delta]))

import pandas as pd
pack=root/'great_grok_challenge_bridge_sparc_holdout_pack'
env=runpy.run_path(str(code/'bridge_sparc_colab_runner.py'))
grid=pd.read_csv(pack/'sparc_bridge_challenge_push_iter7/iter7_param_summary.csv')
loo=pd.read_csv(pack/'sparc_bridge_iter8_leave_one_out/leave_one_out_summary.csv')
gains=[]; scores=[]
for i,row in grid.iterrows():
    metrics=[]
    for k,gal in loo.iterrows():
        name=gal.holdout_galaxy
        _,d=env['load_rotmod'](pack/(name+'_rotmod.dat'))
        t=env['bridge_curve_diskweighted'](d,*row.iloc[:5])
        if i==0:
            old=pd.read_csv(pack/'sparc_bridge_iter8_leave_one_out'/(name+'_holdout_curve.csv'))
            np.testing.assert_allclose(t[old.columns],old,rtol=0,atol=1e-10)
            np.testing.assert_allclose(row.iloc[:5],gal.iloc[1:6].astype(float))
        gain=np.mean((t.Vobs-t.Vbar)**2)**.5-np.mean((t.Vobs-t.Vbridge)**2)**.5
        if i==0: assert abs(gain-gal.rmse_improvement)<1e-10
        metrics.append([gain,np.corrcoef(t.delta_v_obs,t.delta_v_bridge)[0,1],np.mean(np.sign(t.delta_v_obs)==np.sign(t.delta_v_bridge))])
    a=np.array(metrics)
    np.testing.assert_allclose(a.mean(0),row.iloc[5:8],rtol=0,atol=1e-10)
    gains.append(a[:,0]); scores.append(a@[1,3.5,.5])
    assert abs(scores[-1].mean()-row.score)<1e-10
for label,x in [('gain',gains),('compatible score',scores)]:
    for k,name in enumerate(loo.holdout_galaxy):
        train=np.delete(x,k,axis=1).mean(1)
        j=train.argmax()
        print(label,name,j+1,round(x[j][k],6),round(gains[j][k],6))
