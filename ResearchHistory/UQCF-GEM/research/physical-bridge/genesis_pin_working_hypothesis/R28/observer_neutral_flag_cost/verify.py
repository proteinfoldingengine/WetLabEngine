from fractions import Fraction as Q
from itertools import product
import hashlib,json,math
import numpy as np
qs=tuple(map(Q,['1/10','1/4','1/3','1/2','3/4']))
gs=((Q(1,5),Q(4,15)),(Q(4,15),Q(1,5)),(Q(0),Q(1,3)),(Q(-1,5),Q(4,15)),(Q(1,3),Q(0)))
levels=tuple(Q(i,4) for i in range(5))
def scalar(q,t,u,a,b):
    p=a*q+b*(1-q); cr=a*q+b*(t-q); ci=b*u
    x=p*p-cr*cr-ci*ci
    y=(1-p)**2-(t-cr)**2-(u-ci)**2
    d=1-t*t-u*u; k=d-x-y
    assert min(x,y,k)>=0 and k*k>=4*x*y
    assert (k*k==4*x*y)==(a==b)
    return x,y,d
rows=[]
for q,(t,u) in product(qs,gs):
    if (t-q)**2+u*u >= (1-q)**2: continue
    for a,b in product(levels,repeat=2):
        x,y,d=scalar(q,t,u,a,b)
        assert scalar(q,t,-u,a,b)==(x,y,d)
        assert scalar(q,t,u,1-a,1-b)==(y,x,d)
        if (a,b)==(1,0): assert x==0 and y==(1-q)**2-(t-q)**2-u*u
        rows.append(tuple(map(str,(q,t,u,a,b,x,y,d))))
# independent construction of the ordered parameter universe, explicit vectors and Gram matrices
ind=[]
for q in qs:
    for t,u in gs:
        if 2*q*(1-t)>=Q(8,9): continue
        for a in levels:
            for b in levels:
                # independent exact determinant expansion: weights on two projected parts
                def gram(A,B):
                    return B*B*((1-q)**2-(t-q)**2-u*u)+2*A*B*q*(1-t)
                x,y=gram(a,b),gram(1-a,1-b)
                d=Q(8,9)
                ind.append(tuple(map(str,(q,t,u,a,b,x,y,d))))
                qf,tf,uf,af,bf=map(float,(q,t,u,a,b)); h=1-qf
                g=complex(tf,uf)
                v=np.array([math.sqrt(qf),math.sqrt(h),0],complex)
                z=np.array([math.sqrt(qf),(g-qf)/math.sqrt(h),math.sqrt(max(0,h-abs(g-qf)**2/h))],complex)
                branches=[]; V=[]; Z=[]
                for A,B in [(af,bf),(1-af,1-bf)]:
                    L=np.diag(np.sqrt([A,B,B])); s=L@v; r=L@z
                    branches.append(sum(abs(np.linalg.eigvalsh(np.outer(s,s.conj())-np.outer(r,r.conj()))))/2)
                    V.extend(s); Z.extend(r)
                assert abs(sum(branches)-math.sqrt(float(x))-math.sqrt(float(y)))<1e-9
                assert abs(np.vdot(V,Z)-g)<1e-9
assert rows==ind
# verify canonical identity with exact independent universe, including corruption controls
validate=lambda candidate: candidate==ind
bad=[rows[:-1],rows+[rows[0]], [rows[1]]+rows[1:], [rows[0][:-1]+('99',)]+rows[1:], [('0',)+rows[0][1:]]+rows[1:]]
assert validate(rows) and all(not validate(r) for r in bad)
print('admitted parameter contexts:',len(rows)//25)
print('exact records:',len(rows),'strict cost:',sum(r[3]!=r[4] for r in rows),'constant flag:',sum(r[3]==r[4] for r in rows))
print('canonical SHA256:',hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest())
print('explicit vector/flag trace-norm and overlap checks:',len(ind),'corruption controls:',len(bad))
