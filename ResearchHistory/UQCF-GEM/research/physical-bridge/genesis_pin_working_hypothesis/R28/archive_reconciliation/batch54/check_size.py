from pathlib import Path
from stage_c_contract import load_contract
from stage_c_nonuniqueness import find_witness
from stage_c_verify import verify_witness
c=load_contract(Path.cwd().parents[3])
for n in (2,5,6):
    w=find_witness(c)
    a=list(range(n))
    w['left']['node_site_bijection']=a
    w['right']['node_site_bijection']=[1,0]+a[2:]
    print(n,verify_witness(c,w)['status'])
