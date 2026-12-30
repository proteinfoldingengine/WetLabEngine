import numpy as np
from itertools import permutations
rng=np.random.default_rng(284)
B=np.eye(8)
for trial in range(32):
    U=np.linalg.qr(rng.normal(size=(8,8))+1j*rng.normal(size=(8,8)))[0]
    L=list(B)+[(B[i]+B[j])/np.sqrt(2) for i in range(8) for j in range(i) if (i^j) in (1,2,4)]+[(2*B[4]+B[2]+B[1])/np.sqrt(6)]
    R=U@np.array(L)[rng.permutation(21)].T*np.exp(1j*rng.uniform(0,6.28,21))
    A=abs(R.conj().T@R)>1e-8
    degree=A.sum(0)-1
    V=R[:,degree<=4]
    E=R[:,(degree>=6)&(degree<=7)]
    s=R[:,degree==12].ravel()
    h=np.linalg.svd(E.conj().T)[2][-1].conj()
    M=(abs(V.conj().T@E)>1e-8).astype(int)
    G=M@M.T==1
    S=abs(V.conj().T@s)>1e-8
    c,=np.where((G==S).all(axis=1))[0]
    for a,b,d in permutations(np.where(S)[0]):
        if abs(V[:,a].conj()@s)<.7: continue
        def common(x,y):
            z,=set(np.where(G[x]&G[y])[0])-{c}
            return z
        ids=[c,d,b,common(b,d),a,common(a,d),common(a,b)]
        ids.extend(set(range(8))-set(ids))
        F=(V*(V.conj().T@h)*np.sqrt(8))[:,ids]*[1,-1,-1,1,-1,1,1,-1]
        x=F.conj().T@s
        assert np.allclose(x/x[1],[0,1,1,0,2,0,0,0])
        for t in (1,2):
            y=x.reshape(2,2,2).swapaxes(t,2).reshape(4,2)
            assert np.isclose(np.linalg.norm(y[1]+y[2])**2/2,.75)
print("PASS 32 scrambled complex frames, both orderings, both Bell weights")