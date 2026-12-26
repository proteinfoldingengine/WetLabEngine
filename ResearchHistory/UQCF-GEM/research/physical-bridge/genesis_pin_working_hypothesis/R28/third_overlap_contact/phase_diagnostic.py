from itertools import combinations
from mpmath import mp
from verify import terms, trace, target_value

mp.dps=35
B,g,_,_=terms(mp)
C=B**-1
tau=target_value(mp,B,g)
for released in [2,3]:
    for k in [1,2,3]:
        for group in combinations([0,1,released],k):
            if released not in group:
                continue
            x=mp.matrix([g[i] if i in group else 0 for i in range(4)])
            a=g-x
            X=(a.H*B*x)[0]
            M=((a.H*B*a)[0]+(x.H*B*x)[0]).real
            h=(tau-M)/(2*abs(X))
            if abs(h)>1:
                print(released,group,"no root",float(h));continue
            for sign in [1,-1]:
                z=mp.conj(X)/abs(X)*(h+sign*mp.j*mp.sqrt(1-h*h))
                v=a+z*x
                sl=(1-(v.H*C*v)[0]).real
                print(released,group,sign,complex(z),float(sl))
