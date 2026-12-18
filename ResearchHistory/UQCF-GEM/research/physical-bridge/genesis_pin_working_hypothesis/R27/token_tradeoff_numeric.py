"""Direct reconstruction from R27 sector coordinates, independent of Gram bound."""
import numpy as np
from scipy.optimize import brentq
u,v,w=8/9,1/24,5/72
F=np.array([[np.sqrt(u),x*np.sqrt(v),y*np.sqrt(w)] for x,y in [(1,1j),(1,-1j),(1j,1j)]])
r=31/36;a=np.sqrt(530)/24;b=np.sqrt(3490)/72
p=np.angle(np.vdot(F[0],F[2]))
M=F.conj(); M[2]*=np.exp(1j*p)
A0=abs(b-r*np.exp(-1j*p))**2/(2*v); B0=(a-b)**2/(4*w)
def solve(x,y):
    return np.linalg.solve(M,[b,a*np.exp(1j*x),r*np.exp(1j*y)])
def check(d):
    assert abs(np.linalg.norm(d)-1)<1e-11
    assert max(abs(abs(M@d)-[b,a,r]))<1e-11
    _,A,B=abs(d)**2
    assert (A-A0)/5.5430920138304e-5+np.sqrt(max(B-B0,0)/1.5057794768433e-7)>0.99999
    return A,B
t=np.arctan(1/136)
for f in (lambda l:(0,-l),lambda l:(l,0)):
    l=brentq(lambda l:np.linalg.norm(solve(*f(l)))-1,t,np.pi,xtol=1e-15)
    print('angles',f(l),'A,B',check(solve(*f(l))))
L=(a+b)/2;J=v*A0
theta=np.arccos((L*L+J-u*(1-A0-B0))/(2*L*np.sqrt(J)))
for angle in [theta,-theta]:
    m=np.sqrt(J)*np.exp(1j*angle)
    d=np.array([(L-m)/np.sqrt(u),m/np.sqrt(v),1j*(b-a)/(2*np.sqrt(w))])
    assert np.allclose(abs(d)**2,[1-A0-B0,A0,B0],rtol=0,atol=1e-12)
    assert np.max(abs(M[:2]@d-[b,a]))<1e-12
    print('removed 23 magnitude',abs(M[2]@d),'target',r)
for l in np.linspace(0,2*np.pi,361):
    f=lambda k:solve(t+k*np.cos(l),k*np.sin(l))
    k=brentq(lambda k:np.linalg.norm(f(k))-1,0,.5,xtol=1e-15)
    check(f(k))
print('361 normalized completions passed')
