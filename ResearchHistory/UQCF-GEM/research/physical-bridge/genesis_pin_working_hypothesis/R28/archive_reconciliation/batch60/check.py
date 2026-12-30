from pathlib import Path
import sys
import pandas as pd
import numpy as np
root=Path(sys.argv[1])/'Tmp/TOE/round13'
pilot=root/'round13a_packet'
src=(pilot/'run_round13a_gaspilot.py').read_text()
line='actual_add = np.minimum(proposed_add, allowed_add)'
assert src.count(line)==1
def build(code):
    ns={'__name__':'pilot_replay'}
    exec(compile(code,'archived_pilot','exec'),ns)
    return ns['compute_bridge_prediction']
original=build(src)
uncapped=build(src.replace(line,'actual_add = proposed_add'))
data=pd.read_csv(pilot/'round13_locked_corpus.csv')
scores=[]
for name,g in data.groupby('galaxy'):
    g=g.sort_values('Rad').reset_index(drop=True)
    d=original(g.copy())
    u=uncapped(g.copy())
    o,b,c,v=[np.array(t) for t in (g.Vobs,d.Vbar,d.Vbridge,u.Vbridge)]
    assert np.allclose(c,b+np.minimum(v-b,.65*np.maximum(o-b,0)))
    altered=g.copy()
    altered.loc[1:,'Vobs']=0
    assert np.allclose(uncapped(altered.copy()).Vbridge,v)
    def gain(x,i):
        return np.mean((o[i:]-b[i:])**2)**.5-np.mean((o[i:]-x[i:])**2)**.5
    scores.append([gain(c,0),gain(c,1),gain(v,1)])
print('pilot galaxies, rows',len(scores),len(data))
for label,s in zip(['original','later capped','later uncapped'],np.array(scores).T):
    print(label,'mean',round(s.mean(),6),'better tied worse',sum(s>1e-8),sum(abs(s)<=1e-8),sum(s< -1e-8))
e=(root/'Round13Closeout/CHALLENGE13_SUPPORTING_EVIDENCE.md').read_text()
rows=[s.split('|') for s in e.split('## 4.')[0].splitlines() if s.startswith('| WALLABY')]
assert len(rows)==10 and not set(data.galaxy)&{x[1].strip() for x in rows}
print('holdout listed points, mean gain, flat below observed',sum(int(x[2]) for x in rows),round(np.mean([float(x[7]) for x in rows]),6),sum(float(x[9])<float(x[8]) for x in rows))
top=[s.split('|') for s in e.split('## 5.')[1].splitlines() if s.startswith('| WALLABY')]
print('three reported fractional RMSE reductions',[round(1-float(x[4])/float(x[3]),6) for x in top])
