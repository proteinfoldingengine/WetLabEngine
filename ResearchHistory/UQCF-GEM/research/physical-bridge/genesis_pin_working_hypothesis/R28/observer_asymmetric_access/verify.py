import numpy as np
from itertools import combinations
TOL=1e-10
pairs=cases=0

def eq(x,y):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y)))<TOL

def D(x,y):
    return np.abs(np.linalg.eigvalsh(x-y)).sum()/2

def E(x,a):
    y=x.copy()*a
    y[0,0]=x[0,0]+(1-a)*np.trace(x[1:,1:])
    y[0,1:]=np.sqrt(a)*x[0,1:]
    y[1:,0]=np.sqrt(a)*x[1:,0]
    return y

for d in (2,3,4,5,9):
    I=np.eye(d,dtype=complex); z=I[:,0]; w=I[:,1]
    rays=[z,w,(z+w)/np.sqrt(2),(z+1j*w)/np.sqrt(2)]
    if d>=3: rays.append((w+I[:,2])/np.sqrt(2))
    A=[(I-np.outer(u,u.conj()))/(d-1) for u in rays]
    for t in (0,.1,.25,.5,.75,.9,1):
        a,b=max(t,1-t),min(t,1-t)
        V=np.zeros((d*d,d),complex); V[0,0]=1
        for j in range(1,d): V[j*d,j]=np.sqrt(1-t); V[j,j]=np.sqrt(t)
        W=V.reshape(d,d,d).transpose(1,0,2).reshape(d*d,d)
        eq(V.conj().T@V,I)
        for j in range(1,d):
            eq(W[j*d,j],np.sqrt(t)); eq(W[j,j],np.sqrt(1-t))
        G=[V@x@V.conj().T for x in A]
        L=[np.trace(g.reshape(d,d,d,d),axis1=1,axis2=3) for g in G]
        R=[np.trace(g.reshape(d,d,d,d),axis1=0,axis2=2) for g in G]
        for x,g,l,r in zip(A,G,L,R):
            eq(V.conj().T@g@V,x); eq(l,E(x,1-t)); eq(r,E(x,t))
            eq(E(E(x,a),b/a),E(x,b)); eq(np.eye(d*d)@g,g); eq(I@x,x)
        for i,j in combinations(range(len(A)),2):
            full=D(A[i],A[j]); dl=D(L[i],L[j]); dr=D(R[i],R[j]); eq(D(G[i],G[j]),full)
            assert (dl+TOL>=dr if t<=.5 else dr+TOL>=dl)
            if 0<t<1: assert min(dl,dr)>TOL
            if t in (0,1): eq(min(dl,dr),0)
            if t==.5: eq(dl,dr)
            if (i,j)==(0,1):
                eq(dl,(1-t)/(d-1)); eq(dr,t/(d-1))
                if t!=.5: assert abs(dl-dr)>TOL
            pairs+=1
        cases+=1
print(f'{cases} dimension/split cases; {pairs} ray pairs; all assertions passed')
