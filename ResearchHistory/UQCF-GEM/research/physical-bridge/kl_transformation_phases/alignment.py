"""Check the preceding graph discriminator, separately from the isometry test."""
from graph import nodes,edges,branch,param,faces,act
from channel import ix
from itertools import product
import numpy as np

def same(x,y):
    assert np.max(abs(x-y))<1e-10
def orbit(v):
    a=np.array([s in {act(v,g) for g in range(4)} for s in nodes],float)
    return a/np.linalg.norm(a)
H=np.stack([orbit((0,2)),orbit((1,1)),orbit((1,-1))],axis=1)
plus=(H[:,1]+H[:,2])/np.sqrt(2)
minus=(H[:,2]-H[:,1])/np.sqrt(2)
same(H.T@H,np.eye(3))

def test(u,w):
    C=np.zeros((25,25),complex)
    for s,t in edges:
        j=branch(s,t)
        if param(s,t)<2:
            val=u[param(s,t)]
        elif abs(s[0])==abs(s[1])==1:
            val=w[0 if t[0]*t[1]>0 else 1]
        else:
            val=1
        C[ix[t],ix[s]]=val
    z=np.asarray(u*w,complex)
    for s,x,y,t in faces:
        ph=C[ix[x],ix[s]]*C[ix[t],ix[x]]*(C[ix[y],ix[s]]*C[ix[t],ix[y]]).conjugate()
        j=0 if t[0]*t[1]>0 else 1
        same(ph,z[j]**(abs(s[1])-abs(s[0])))
    K=C@C.conj().T-C.conj().T@C
    q=u[0]*u[1].conj()
    a,b=np.sqrt(2)*u.conj()*(1-z)
    G=np.array([[-1,a,b],[a.conj(),0,2*q],[b.conj(),2*q.conj(),0]])
    same(K@H,H@G)
    contrast=np.array([(plus@M@plus-minus@M@minus) for M in [K,K@K]])
    same(contrast,np.array([4*q.real,4*(q*(1-z[0].conj())*(1-z[1])).real]))
    vals,vecs=np.linalg.eigh(K)
    bias=(abs(plus@vecs)**2-abs(minus@vecs)**2)
    tv=sum(abs(bias[np.isclose(vals,v,atol=1e-8,rtol=0)].sum())
           for v in np.unique(np.round(vals,9)))/2
    return contrast.real,tv

if __name__=='__main__':
    unit=[1,1j,-1,-1j]
    for u0,u1,w0,w1 in product(unit,repeat=4):
        c,tv=test(np.array([u0,u1]),np.array([w0,w1]))
        assert (tv<1e-8)==(max(abs(c))<1e-8)
    print("256 fourth-root controls matched moments and grouped spectral blindness")
    gen=np.random.default_rng(20261215)
    for _ in range(200):
        u,w=np.exp(2j*np.pi*gen.random((2,2)))
        test(u,w)
    print("200 seeded continuous controls matched the reduction and moment formula")
    for zT,zS,q in [(1,1,1),(1,1,1j),(1j,1,1j),(1j,-1j,1j),(1j,-1j,-1j)]:
        u=np.array([q,1],complex)
        c,tv=test(u,np.array([zT,zS])/u)
        print("zT,zS,q",zT,zS,q,"moments",*(round(float(x)) for x in c),"TV %.8f"%tv)
    print("PASS")
