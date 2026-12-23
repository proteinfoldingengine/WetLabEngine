from pathlib import Path
import numpy as np, pandas as pd,sys
root=Path(sys.argv[1])/'Tmp/TOE/round12'
tables=[]
for name in ['12AUpdate','12b','12c','12d']:
    rows=[s.split('|') for s in (root/(name+'.md')).read_text().splitlines() if s.startswith('| WALLABY') and len(s.split('|'))==8]
    t=pd.DataFrame({x[1].strip():list(map(float,x[2:6])) for x in rows}).T.sort_index()
    assert len(t)==10 and np.allclose(t[1]-t[2],t[3],atol=2e-6,rtol=0)
    if tables: assert t[0].equals(tables[0][0])
    tables.append(t)
    print(name,int(t[0].sum()),np.round(t.mean().values[1:],6),int((t[3]>0).sum()))
a,b,c,d=tables
print('C to D: mean model RMSE decrease, baseline decrease, gains rising, model errors falling',round((c[2]-d[2]).mean(),6),round((c[1]-d[1]).mean(),6),sum(c[3]<d[3]),sum(c[2]>d[2]))
print('A flat vs D bridge: D lower',sum(d[2]<a[1]),'descriptive only')
# Only run the definitions from the trusted archived files, omitting filesystem setup.
for name in ['12b','12c','12d','frozen_runner']:
    src=(root/(name+'.py')).read_text().split('rows = []')[0].split('def score_galaxy')[0]
    ns={}
    exec('import numpy as np\nimport pandas as pd\nPARAMS = '+src.split('PARAMS = ',1)[1],ns)
    frozen=name=='frozen_runner'
    fn=ns['compute_bridge' if frozen else 'compute_round'+name+'_bridge']
    def run(first,later):
        frame=pd.DataFrame(dict(Rad=np.arange(1.,9.),Vobs=[first]+[later]*7,sd_proxy=np.arange(8.,0.,-1),Vgas=np.arange(1.,9.),Vdisk=2.,Vbul=0.))
        return fn(frame)['Vbridge' if frozen else 'Vpred_bridge'].to_numpy()
    y=run(20.,30.)
    assert np.isfinite(y).all() and np.array_equal(y,run(20.,300.))
    assert np.allclose(run(40.,30.),y if frozen else 2*y)
    print(name,'later changes inert, anchor multiplier',1 if frozen else 2)
