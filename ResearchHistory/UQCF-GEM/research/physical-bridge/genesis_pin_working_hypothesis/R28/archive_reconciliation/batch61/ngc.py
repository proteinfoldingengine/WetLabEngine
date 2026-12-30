from pathlib import Path
import sys, pandas as pd, numpy as np
d=pd.read_csv(Path(sys.argv[1])/'Tmp/TOE/Round11/things_ngc5055/ngc5055_residual_aware_ablation_by_radius.csv')
need=d.Vobs-d.Vbar
assert np.allclose(need,d.residual_need,atol=1e-10,rtol=0)
assert np.array_equal(need>0,d.residual_gate>0)
print('rows, positive gates',len(d),sum(d.residual_gate>0))
for key in ['Vbar','Vbridge_frozen','Vbridge_resid']:
    print(key,round(np.mean((d[key]-d.Vobs)**2)**.5,6))
