import numpy as np
from itertools import combinations, permutations
rng = np.random.default_rng(20270102)
pauli = [np.array([[0,1],[1,0]],complex), np.array([[0,-1j],[1j,0]],complex), np.diag([1,-1]).astype(complex)]
count = 0
worst = 0.
def eq(a,b):
    global count,worst
    e = float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    assert e < 1e-10, e
    worst=max(worst,e); count+=1
def ge(a,b):
    global count
    assert a >= b-1e-10,(a,b)
    count+=1
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q @ np.diag(np.diag(r)/abs(np.diag(r)))
def proj(v):
    i=np.eye(len(v)); return np.block([[.8*i,.4*v],[.4*v.conj().T,.2*i]])
def diag(a,b):
    return np.block([[a,np.zeros_like(a)],[np.zeros_like(b),b]])
def cost(c,t):
    return sum(np.linalg.norm(a-b,'fro')**2 for a,b in zip(c,t))/(4*len(t[0]))
def conj(b,vs): return [b@v@b.conj().T for v in vs]
def criterion(t):
    m=len(t[0]); return (sum(np.trace(v@v).real for v in t)/(3*m), np.trace(t[0]@t[1]@t[2]).imag/m)
configs=0
for d in range(1,7):
    m=2*d; i=np.eye(m); v=[np.kron(np.eye(d),p) for p in pauli]; p=[proj(w) for w in [i]+v]; rho=(proj(i)+proj(-i))/(2*m)
    for k in range(d+1):
        configs+=1; signs=np.diag([1]*(d-k)+[-1]*k); t0=[v[0],v[1],np.kron(signs,pauli[2])]; b=haar(m); t=conj(b,t0); w0=haar(m); w=[w0]+[w0@z for z in t]; partner=[proj(z) for z in w]; u=diag(w0@b,b)
        eq(u@rho@u.conj().T,rho); eq(u@p[0]@u.conj().T,partner[0]); eq(cost(conj(b,v),t),k/d); eq(criterion(t),(1,1-2*k/d)); eq(-1j*t[0]@t[1]@t[2], b@np.kron(signs,np.eye(2))@b.conj().T)
        for j in range(3): eq(t[j]@t[j],i)
        for j,l in combinations(range(3),2): eq(t[j]@t[l]+t[l]@t[j],0)
        for perm in permutations(range(3)):
            a=[t[j] for j in perm]; z=[v[j] for j in perm]; eq(np.trace(a[0]@a[1]@a[2])/np.trace(z[0]@z[1]@z[2]),1-2*k/d)
        for _ in range(20):
            g=haar(m); ge(cost(conj(g,v),t),k/d)
        # Pairwise matched full projector data, including input/partner cross pairs.
        good=p+[proj(1j*z) for z in [i]+v]; bad=p+[proj(1j*z) for z in [i]+t0]
        for j,l in combinations(range(8),2):
            eq(np.trace(good[j]@good[l]),np.trace(bad[j]@bad[l]))
        eq(abs(np.trace(rho@(good[3]@good[7]-bad[3]@bad[7]))),.192*k/d)
        if k != 1:
            phase=np.kron(np.diag([1]*(d-k)+[np.exp(2j*np.pi*j/k) for j in range(k)]),np.eye(2))
            good2=p+[proj(phase@z) for z in [i]+v]; bad2=p+[proj(phase@z) for z in [i]+t0]
            for j,l in combinations(range(8),2):
                eq(np.trace(good2[j]@good2[l]),np.trace(bad2[j]@bad2[l])); eq(np.trace(rho@good2[j]@good2[l]),np.trace(rho@bad2[j]@bad2[l]))
        for f,g in zip(good,bad): eq(np.trace(rho@f),np.trace(rho@g))
        # Reference recovery is checked on a generic joint matrix, not just on rho.
        ur=np.kron(u,np.eye(2)); z=rng.normal(size=(4*m,4*m))+1j*rng.normal(size=(4*m,4*m)); z=z@z.conj().T; z/=np.trace(z); eq(ur.conj().T@(ur@z@ur.conj().T)@ur,z)
    eq(criterion(v),(1,1)); eq(criterion([v[0],v[0],v[0]])[1],0); eq(criterion([1j*v[0],v[1],v[2]])[0],1/3)
    h=np.kron(haar(d),np.eye(2)); silent=diag(h,h)
    for f in p: eq(silent@f@silent.conj().T,f); eq(np.eye(2*m)@f,f)
print(f'configurations={configs}; random_cost_trials={20*configs}; assertions={count}; maximum_equality_residual={worst:.3e}')
