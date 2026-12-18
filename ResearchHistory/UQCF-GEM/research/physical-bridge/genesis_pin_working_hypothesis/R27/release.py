"""Full-Gram token release. Interval contraction certificate, run without -O."""
from mpmath import iv
import numpy as np
iv.dps=45
R,C=iv.mpf,iv.mpc
seeds=[
([-1,-1,1,1],[-.4966592019886033,-.4331388936900404,-.5587842748002684,.43925927824188254]),
([1,1,-1,-1],[-.9356980648454992,.12595582053805277,.4139282624007642,.4296028590978372]),
([1,-1,-1,-1],[-.0020173412139102725,-.001559477004559458,.9263429361452556,-.04600556101591841])]
def conj(x):return C(x.real,-x.imag)
def sq(x):return x.real**2+x.imag**2
def phase(t):return C((1-t*t)/(1+t**2),2*t/(1+t**2))
def dot(a,b):return sum(conj(x)*y for x,y in zip(a,b))
w=[R(i)/72 for i in (64,3,5)]
p=[iv.sqrt(x) for x in w]
orig=[[C(1),m,n] for m,n in [(1,1),(1,-1),(C(0,1),1),(C(0,1),-1)]]
G=[[sum(h*conj(x)*y for h,x,y in zip(w,v,u)) for u in orig] for v in orig]
b,a,r=[iv.sqrt(sq(row[3])) for row in G[:3]]
A0=12*(b*b+r*r-2*b*r*23/iv.sqrt(530))
B0=(a-b)**2*72/20
def equations(k,t,radius):
    i,j=[l for l in range(3) if l!=k]
    e=R([-1,1])*radius
    A,B=A0+e,B0+e
    d=[iv.sqrt(x) for x in (1-A-B,A,B)]
    x,y,z,f=[s*phase(u) for s,u in zip(seeds[k][0],t)]
    u=[p[0],p[1]*x,p[2]*y];v=[d[0],d[1]*z,d[2]*f]
    m,n,l=dot(p,u),dot(p,v),dot(u,v)
    delta=m*l*conj(n)-G[i][j]*G[j][3]*G[3][i]
    F=[sq(m)-sq(G[i][j]),sq(n)-sq(G[i][3]),delta.real,delta.imag]
    cols=[]
    for c in range(4):
        du,dv=[0]*3,[0]*3
        h=1+c%2
        (du if c<2 else dv)[h]=(u if c<2 else v)[h]*C(0,2/(1+t[c]**2))
        dm,dn,dl=dot(p,du),dot(p,dv),dot(du,v)+dot(u,dv)
        dt=(dm*l+m*dl)*conj(n)+m*l*conj(dn)
        cols.append([2*(conj(m)*dm).real,2*(conj(n)*dn).real,dt.real,dt.imag])
    return iv.matrix(F),iv.matrix(cols).T
def certify(k,radius,width):
    x=[R(str(t)) for t in seeds[k][1]]
    f,J=equations(k,x,radius)
    _,D=equations(k,[u+R([-1,1])*width for u in x],radius)
    L=iv.matrix(np.linalg.inv(np.array([[float(t.mid) for t in row] for row in J.tolist()])).tolist())
    E=iv.eye(4)-L*D
    eta=max(abs(t).b for t in L*f)
    q=max(sum(abs(E[i,j]) for j in range(4)).b for i in range(4))
    print(k,'residual correction',float(eta),'contraction',float(q),'ratio',float((eta/width+q).b))
    assert eta/width+q<1
if __name__=='__main__':
    for k in range(3):certify(k,R('1e-6'),R('0.00025'))
