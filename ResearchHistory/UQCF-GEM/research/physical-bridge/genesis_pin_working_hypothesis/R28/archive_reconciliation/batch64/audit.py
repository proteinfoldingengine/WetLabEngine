from pathlib import Path
import runpy, numpy as np, pandas as pd
p=Path('Tmp/TOE')
r=p/'bridge_round9_results'
a=runpy.run_path(str(r/'bridge_round9_coherence_displacement_test.py'))
d=pd.read_csv(r/'round9_derived_observables.csv')
assert len(d)==d.galaxy.nunique()==175
m=['mean_disk_frac_bridge','mean_bulge_frac_bridge','concentration_proxy_bridge']
old=m+['mean_component_weight_bridge','mean_lambda_bridge','mean_retained_weight_bridge','mean_corr_field_bridge']
D,F,T,O,S=list(d.columns[-6:-1])
y='delta_v_corrcoef_vs_obs_bridge'
targets=[y,'delta_v_sign_match_fraction_bridge','rmse_improvement_bridge','onset_radius_kpc_bridge']
assert (a['assign_residual_class'](d)==d.residual_class).all()
derived=a['build_derived_observables'](d.drop(columns=[D,F,T,O,S]))
np.testing.assert_allclose(derived[[D,F,T,O,S]],d[[D,F,T,O,S]],atol=1e-10)
print('inverse max error',abs(d[S]*(d.mean_outer_delta_v_bridge+1e-9)-d[y]).max())
assert np.allclose(d[S]*(d.mean_outer_delta_v_bridge+1e-9),d[y])
reg=pd.read_csv(r/'round9_regression_summary.csv').set_index(['target','feature_set'])
cls=pd.read_csv(r/'round9_classification_summary.csv').set_index('feature_set')
print('R2 correlation, sign, RMSE gain, onset, macro F1, balanced accuracy')
for label,features in [('morphology_only',m),('combined_old',old),('combined_new',old+[D,F,T,O,S]),('without_two',old+[D,F,O]),('displacement_added',old+[D]),('no_displacement',old+[F,O])]:
    scores=[a['eval_regression'](d,t,features,label)['mean_r2'] for t in targets]
    c=a['eval_classification'](d,'residual_class',features,label)
    scores.extend([c['macro_f1'],c['balanced_accuracy']])
    if label in cls.index:
        np.testing.assert_allclose(scores[:4],[reg.loc[(t,label),'mean_r2'] for t in targets],atol=1e-7)
        np.testing.assert_allclose(scores[4:],cls.loc[label].values,atol=1e-6)
    print(label,np.round(scores,6))
code=p/'bridge_repro_sequence_rounds_3_to_6'
b=runpy.run_path(str(code/'bridge_round5_structure_diagnostics.py'))
z=runpy.run_path(str(code/'bridge_round4_structure_runner.py'))
for name in ['NGC2403','NGC3198','NGC6503']:
    _,x=b['load_rotmod'](p/'great_grok_challenge_bridge_sparc_holdout_pack'/(name+'_rotmod.dat'))
    original=b['bridge_curve'](x)
    np.testing.assert_allclose(original.Vmodel,z['bridge_curve'](x).Vmodel)
    def rebuild(x):
        out={}
        for k,fn in [('bridge','bridge_curve'),('mond','mond_standard_curve')]:
            t=b['per_galaxy_metrics'](x,b[fn](x),k)
            out.update({u+'_'+k:v for u,v in t.items()})
        return a['build_derived_observables'](pd.DataFrame([out]))
    cols=old+[D,F,T,O,S]
    raw=rebuild(x)
    np.testing.assert_allclose(raw[cols],d.loc[d.galaxy==name,cols],atol=1e-9)
    v=b['baryonic_components'](x).Vbar
    alt=x.assign(Vobs=2*v-x.Vobs)
    assert np.array_equal(original.Vmodel,b['bridge_curve'](alt).Vmodel)
    q=rebuild(alt)
    np.testing.assert_allclose(raw[old+[D,F,O]],q[old+[D,F,O]])
    np.testing.assert_allclose(raw[[S,y]],-q[[S,y]])
    print(name,len(x),'displacement, selectivity before/after',raw[D][0],raw[S][0],q[S][0])

# Compare the index with its source summaries under the same split.
B='mean_outer_delta_v_bridge'
M='mean_outer_delta_v_mond'
d['ratio']=d[B]/(d[M]+1e-9)
for cols in [[B],[M],[B,M],['ratio'],['ratio',D],[B,M,D]]:
    print(cols,round(a['eval_classification'](d,'residual_class',old+cols,'control')['macro_f1'],6))
print(d.residual_class.value_counts())

# Sensitivity to shuffling. Reuse identical folds for each classifier.
from sklearn.model_selection import StratifiedKFold,cross_val_predict
from sklearn.metrics import f1_score
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
L=d.residual_class
scores=[]
for seed in range(20):
    folds=list(StratifiedKFold(n_splits=5,shuffle=True,random_state=seed).split(d,L))
    row=[]
    for features in [old,old+[D],old+['ratio'],old+[B,M],old+[B,M,D]]:
        model=make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),LogisticRegression(class_weight='balanced',max_iter=5000))
        row.append(f1_score(L,cross_val_predict(model,d[features],L,cv=folds),average='macro'))
    scores.append(row)
s=np.array(scores)
print('20 means',s.mean(0).round(6))
for i,j in [(1,0),(2,1),(3,1),(4,3)]:
    diff=s[:,i]-s[:,j]
    print(i,j,'higher, tied, lower',sum(diff>0),sum(diff==0),sum(diff<0),'mean',round(diff.mean(),6))
