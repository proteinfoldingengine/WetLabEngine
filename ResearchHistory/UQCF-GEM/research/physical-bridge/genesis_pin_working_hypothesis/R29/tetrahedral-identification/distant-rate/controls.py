"""Archived-projector controls. The complex examples are from #838 at
3438cefff9f7ab48bba7989e3b2a212f0cf9d483. All probabilities are computed
by direct composition, independently of the polynomial certificates.
"""
from hashlib import sha256
from itertools import product, permutations
from fractions import Fraction as Q
from pathlib import Path
from types import ModuleType
import sys
import numpy as np

raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='176feab6e5b6865043636de7802848b7159ace42aee866bbc063c3ff19aaf1fe'
src=ModuleType('archived')
exec(compile(raw,'history_algebra.py','exec'),src.__dict__)
P=np.array(src.tetrahedral_projectors())
k=src.tetrahedral_weight()
S=-np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
J=np.eye(3)
Z=np.array([[0.,0.,1.],[0.,0.,-1.],[-1.,1.,0.]])
a2,a3,a6=np.sqrt([2,3,6])
d0=-129/500+2*a3/25
beta=20*(-129*a6/1000+21*a2/100)/(3*a2)
ends=np.array([
    [1599/1400+36*a3/175,-2691/7000+24*a3/175,543/700+54*a3/175,
     -216/875-8*a3/175,-3*a2/20+99*a6/1000,-9*a2/100+69*a6/1000,0],
    [81/200,27/1000-3*a3/25,9/100,-21/250+a3/25,
     -9*a2/200+27*a6/500,-39*a2/200+57*a6/500,-3*a6/20+7*a2/20]])
def near(x,y,tol=2e-12):
    assert np.max(np.abs(x-y))<tol
def adj(X):
    return X.conj().swapaxes(-1,-2)
def M(v):
    a,b,c=v
    return np.array([[0,c,np.conj(b)],[np.conj(c),0,a],[b,np.conj(a),0]])
def U(d):
    a,b,c=d
    return np.array([a-b+a3*c,b-a+a3*c,0])/np.sqrt(8)
def cay(e):
    return np.linalg.solve(J-e*Z/2,J+e*Z/2)
K=np.stack([2*J,*map(M,J)])/np.sqrt(6)
w=[2*np.cross(s,U(.3*s*(Z@s)))/3 for s in S]
wm=np.mean(w,axis=0)
def kraus(e,weight):
    h,j,l,m,r,t,L=(1-weight)*ends[0]+weight*ends[1]
    model=[]
    for i,s in enumerate(S):
        a,b,c=s
        z=.3*Z@s
        u=w[i]-s*(s@wm)+L*s
        d=e*s*z+e**2*d0*c*np.array([1,1,-2])
        alpha=.25+e**2*m*c
        H=-s/4+e*z/2+e**2*np.array([a*h+b*j,b*h+a*j,c*l])
        C=(.75-2*alpha)*J+np.diag(d)+M(H+1j*cay(beta*e)@U(d))
        v=3*cay(e)@s/16-H/4+.5j*e*u+1j*e**2*np.array([r*c,-r*c,t*(a-b)])
        B=np.array([[alpha,*v.conj()],*[[vi,*row] for vi,row in zip(v,C)]])
        near(B,adj(B))
        lam,V=np.linalg.eigh(B)
        assert min(lam)>0
        model.append(np.einsum('ij,iab,j->jab',V,K,np.sqrt(lam)))
    return model
def phi(X):
    return k*np.sum(P@X@P,axis=0)
def act(A,X):
    return np.sum(A@X@adj(A),axis=0)
def strength(G):
    result=0
    for i in range(4):
        a,b,c=np.delete(G,i,axis=0)
        comm=(a-b)@(a-c)-(a-c)@(a-b)
        result+=np.linalg.norm(comm)**2
    return result
def verify(model):
    for X in np.eye(9).reshape(9,3,3):
        near(sum(act(A,X) for A in model),phi(X))
    G=np.stack([act(A,J) for A in model])
    for i,X in enumerate(G):
        Y=X/3
        for lag in range(1,9):
            for j,A in enumerate(model):
                near(np.trace(act(A,Y)),1/16+(5/6)**(lag-1)*(3 if i==j else -1)/96)
            Y=phi(Y)
    words={}
    for w3 in product(range(4),repeat=3):
        Y=J/3
        for i in w3:
            Y=act(model[i],Y)
        words[w3]=np.trace(Y)
    near(sum(words.values()),1)
    assert min(q.real for q in words.values())>0
    rate=sum(q.real for w3,q in words.items() if len(set(w3))==2)
    delta=[]
    for i,Gi in enumerate(G):
        normals=np.trace((J-P)@Gi,axis1=1,axis2=2).real*24
        delta.append(min(normals))
        u=8*Gi.real[[1,2,0],[2,0,1]]
        near(min(normals),min(np.linalg.norm(s-u)**2 for s in S))
        F=24**3*(3*words[i,i,i].real-27/256)
        assert F>=5*delta[-1]-2.e-10
    assert 131/192-rate>=5*sum(delta)/24**3-1.e-12
    return G,strength(G),rate
native=[np.sqrt(k)*p[None,:,:] for p in P]
reverse=[np.stack([J/np.sqrt(8),np.sqrt(k)*(J-p)]) for p in P]
for pi in permutations(range(4)):
    for model,q in [(native,131/192),(reverse,113/192)]:
        G,T,value=verify([model[i] for i in pi])
        near(T,3/32)
        near(value,q)
print('Archive hash and all 24 relabelings of both orientations passed')
for e in [.01,.003,.001,.0003]:
    outputs=[]
    for theta in [.25,.75]:
        G,T,value=verify(kraus(e,theta))
        assert np.linalg.eigvalsh(G).min()>0 and 0.68225<value<131/192
        if outputs:
            near(G,outputs[0])
            assert value<previous
        previous=value
        outputs.append(G)
        if e==.01:print('Rounded control at weight',theta,'q %.12f'%value)
print('Eight complex full-support controls passed. Direct triples across all models:',56*64)
# Changing the rule can violate the premise even at the original unread channel.
mix=[np.concatenate([A,B])/np.sqrt(2) for A,B in zip(native,reverse)]
for E in np.eye(9).reshape(9,3,3):
    near(sum(act(A,E) for A in mix),phi(E))
agree=sum(np.trace(act(A,act(A,J/3))) for A in mix)
near(agree,1/4)
assert abs(agree-3/8)>.1
print('Channel-preserving half mixture rejected by adjacent calibration')

# Exact checks for the strength of the rounding corollary.
loss=Q(131,192)-Q(68225,100000)
assert loss==Q(1,24000)
assert 24**3*loss/5==Q(72,625)<Q(9,64)
rho=loss*2048/3
assert rho==Q(32,1125)
assert rho*Q(3,8)/18==Q(2,3375)
print('Rounded threshold, frame bound and native-line weights checked')
