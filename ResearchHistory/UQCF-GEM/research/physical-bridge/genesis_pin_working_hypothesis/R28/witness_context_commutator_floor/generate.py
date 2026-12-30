import sympy as s
from itertools import product
import json
Q=s.Rational
I=s.I
e=[s.eye(3)[:,i] for i in range(3)]
FRAMES=[e,[e[0],(3*e[0]+4*e[1])/5,(3*e[1]+4*e[2])/5],[e[0],(3*e[0]+4*I*e[1])/5,(3*e[1]+4*e[2])/5]]
R=[e[0],e[1],(3*e[0]+4*e[1])/5,(3*e[0]+4*I*e[1])/5]
A=[Q(0),Q(1),Q(1,2),Q(9,25),Q(16,25)]
Z=[1,I,-1]
def real(x): return s.simplify(s.expand_complex(x))
def universe():
    rows=[]
    for f,r,a,z in product(range(3),range(4),range(5),range(3)):
        X=s.Matrix.hstack(*FRAMES[f]); v=R[r]; d=X.inv()*v
        gamma=real((d.H*d)[0]); eta2=A[a]*(1-A[a])
        p=[real((x.H*v)[0]*s.conjugate((x.H*v)[0])) for x in FRAMES[f]]
        individual=[2*eta2*t for t in p]
        rows.append([f,r,a,z,str(gamma),str(2*eta2/gamma),list(map(str,individual)),str(sum(individual))])
    return {"scope":"WCCF-20261228-frame3-r4-a5-phase3","rows":rows}
if __name__=="__main__":
    print(json.dumps(universe(),separators=(",",":"),sort_keys=True))
