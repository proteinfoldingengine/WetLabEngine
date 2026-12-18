"""Independent full-Gram determinants, rank-three crossings and random gauge tests."""
import numpy as np
rng=np.random.default_rng(2718)
t=np.arctan(1/136)
def gram(x,y):
    u,v,w=8/9,1/24,5/72
    a,b,r=abs(u+w+1j*v),abs(u-w+1j*v),1-2*w
    g=np.array([[1,r,a,b],[r,1,b,a],[a,b,1,r],[b,a,r,1]],complex)
    for i,j,angle in [(1,2,t),(1,3,x),(2,3,y)]:
        g[i,j]*=np.exp(1j*angle)
        g[j,i]=g[i,j].conjugate()
    return g
def phases(g):
    return np.angle([g[i,j]*g[j,k]*g[k,i] for i,j,k in [(0,1,2),(0,1,3),(0,3,2),(1,2,3)]])
for f in (lambda a:(0,-t+a),lambda a:(t-a,0),lambda a:(t+a,a)):
    lo,hi=0.,np.pi
    def det(a):return np.linalg.det(gram(*f(a))).real
    assert det(lo)>0 and det(hi)<0
    for _ in range(60):
        m=(lo+hi)/2
        if det(m)>0:lo=m
        else:hi=m
    g=gram(*f(lo))
    ev=np.linalg.eigvalsh(g)
    assert abs(ev[0])<1e-12 and ev[1]>1e-4
    print('boundary phases',phases(g))
count=0
for x,y in rng.uniform(-0.05,0.05,(10000,2)):
    g=gram(x,y)
    if np.linalg.eigvalsh(g)[0]<=0:continue
    count+=1
    d=np.exp(2j*np.pi*rng.random(4))
    angles=phases(d.conj()[:,None]*g*d)
    assert abs(angles[0]-t)<1e-12 and max(np.sin(angles[1:3]))>0.00005673
print(count,'feasible random rephasings of 10000 trials')
