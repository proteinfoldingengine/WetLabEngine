"""Coordinator corroboration of exact Grok ref221 review, not independent reviewer code."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
def mat(a,b,c,d):return [[F(a),F(b)],[F(c),F(d)]]
def add(*ms):return [[sum(m[i][j] for m in ms) for j in range(2)] for i in range(2)]
def scale(m,a):return [[x*a for x in row] for row in m]
def mul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def T(m):return [list(row) for row in zip(*m)]
def pull(m,e):return mul(T(m),mul(e,m))
# Active-output restrictions of K1, K2, K3, K4. K0 and K3 have only anchor output.
k1=mat(F(1,2),0,0,0);k2=mat(0,F(1,3),0,F(1,3));k4=mat(F(1,2),F(-1,3),0,F(2,3))
C=pull(k4,mat(1,0,0,1));G=mat(0,0,0,F(1,3))
def dual(e,full):return add(*(pull(k,e) for k in ([k1,k2,k4] if full else [k1,k4])))
def val(e,a,b):return (e[0][0]*a*a+2*e[0][1]*a*b+e[1][1]*b*b)/(a*a+b*b)
out={}
for full,coef,blind in [(False,F(162,41),F(23,9)),(True,F(162,89),F(40,9))]:
 e1=dual(C,full);e2=dual(e1,full);d=add(e1,scale(C,F(-1,2)))
 assert add(scale(C,coef),scale(e1,-5*coef),scale(e2,6*coef))==G
 assert val(d,blind,F(1))==0 and val(G,blind,F(1))>0 and val(d,F(1),F(0))==0
 det=C[0][0]*e1[0][1]-e1[0][0]*C[0][1]
 assert det==F(-1,288) and 2*det==F(-1,144)
 out["M" if full else "N"]={"blind_g":str(val(G,blind,F(1))),"minor_undoubled":str(det),"minor_doubled":str(2*det),"contrast":[[str(v) for v in row] for row in d]}
assert val(C,F(1),F(0))/2==F(1,8)
# Check named grouping and exact values in frozen replay (symbolic radicals may occur).
# Do not claim independent reconstruction of all 48 states from these recorded rows.
r=json.loads(Path(sys.argv[1]).read_text())
assert len(r["rows"])==48 and sum(x["g"]!="0" for x in r["rows"].values())==18
assert all((x["g"]=="0")== (x["deltaN"]=="0")== (x["deltaM"]=="0") for x in r["rows"].values())
sample=r["rows"]["original/focus/optimal"]
assert [F(sample["g"]),*map(F,sample["N"][:2]),F(sample["deltaN"]),F(sample["deltaM"])]==[F(1,55),F(101,660),F(191,2376),F(23,5940),F(2,297)]
assert r["det_M"]=="-89/419904" and r["det_N"]=="-41/419904"
out.update(named_calls=48,positive=18,silent=30,focus_sample=sample,identity_x_contrast="1/8")
print(json.dumps(out,indent=2,sort_keys=True))
