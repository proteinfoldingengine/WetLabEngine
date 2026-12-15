"""Post-hoc exact control. Two identical holders of two records."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import importlib.util
from hashlib import sha1
path=Path(__file__).resolve().parents[1]/'kl_leaf_access/stock/atomic.py'
raw=path.read_bytes()
assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='c10ac57f988a439144e21898bd2b33ece0838a9b'
spec=importlib.util.spec_from_file_location('atomic',path)
a=importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
S=((0,1,2),)*2
for q in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
    law={t:(q if t[0]==t[1] else 1-q)/2 for t in product(range(2),repeat=2)}
    assert sum(law.values())==1
    for j in range(2):
        assert sum(v for t,v in law.items() if t[j]==0)==Q(1,2)
    expected=0
    for (i,j),v in law.items():
        assert v==law[j,i]==law[1-i,1-j]
        for order in ((1,2),(2,1)):
            s=S
            for x in order:
                d=a.atomic((-1,0,0),s,1-(i,j)[x-1],x)
                s=d['after']
            assert s==[[0]+[x for x,h in enumerate((i,j),1) if h==k] for k in range(2)]
        expected+=v*d['h_after']
    assert expected==2-q
    print('same holder probability',q,'expected terminal cover',expected)
