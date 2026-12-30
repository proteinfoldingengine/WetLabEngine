"""Independent retrospective check of the archived symmetric shift.
Python 3.10+ with NumPy. No claim of replaying the historical workflows.
"""
import json
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")

E = [(0,1),(1,2),(2,0)]
I = np.eye(2)
S = [np.array(x,complex) for x in ([[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
def tensor(d):
    return np.kron(np.kron(d.get(0,I),d.get(1,I)),d.get(2,I))
ones = np.array([[tensor({i:a}) for a in S] for i in range(3)])
pairs = np.array([[[tensor({i:a,j:b}) for b in S] for a in S] for i,j in E])
hidden = tensor(dict.fromkeys(range(3),S[0]))/np.sqrt(8)
base = np.array([[.11,-.045,0],[.025,.085,0],[0,0,.06]])
def conn(m,p):
    return p-np.array([np.outer(m[i],m[j]) for i,j in E])
def observe(rho):
    m = np.einsum('ij,abji->ab',rho,ones).real
    p = np.einsum('ij,eabji->eab',rho,pairs).real
    return m,conn(m,p)
def polar(C):
    l,s,r = np.linalg.svd(C)
    return l@r,s
def norm(a):
    return float(np.linalg.norm(a))
def ensemble():
    rng = np.random.default_rng(20260928)
    selected = []
    for i in range(5000):
        m = rng.normal(0,.035,(3,3))
        p = base+rng.normal(0,.055,(3,3,3))
        rho = (np.eye(8)+np.einsum('ab,abij->ij',m,ones)+np.einsum('eab,eabij->ij',p,pairs))/8
        C = conn(m,p)
        O,s = polar(C)
        if np.linalg.eigvalsh(rho).min()<.025 or s.min()<.020 or min(np.linalg.det(O))<=0:
            continue
        if np.trace(O[0]@O[1]@O[2])>1+2*np.cos(.15):
            continue
        if max(norm(C[k]-C[0]) for k in (1,2))<.06:
            continue
        if max(norm(m[a]-m[b]) for a,b in E)<.025 or any(norm(rho-r)<.02 for _,r in selected):
            continue
        selected.append((i,rho))
        if len(selected)==12:
            break
    ids = [i for i,r in selected]
    assert ids==[13,16,22,25,27,29,37,39,46,50,66,77]
    return selected

def check():
    selected = ensemble()
    ids = [i for i,r in selected]
    angles = 0
    eta = 1e-4
    grid = [.01,.003,.001,.0003,.0001,.00003]
    for i,rho in selected:
        m,C = observe(rho)
        O,s = polar(C)
        assert s.min()>.020 and np.linalg.eigvalsh(rho).min()>.025
        Y = np.einsum('eab,eabij->ij',O,pairs)/(8*np.sqrt(3))
        assert abs(norm(Y)**2-3/8)<1e-14 and abs(np.trace(Y))<1e-14
        dm,dC = observe(Y)
        assert norm(dm)<1e-14 and norm(dC-O/np.sqrt(3))<1e-14
        for o,c,d in zip(O,C,dC):
            H = o.T@c
            Q = o.T@d-d.T@o
            L = np.kron(H,np.eye(3))+np.kron(np.eye(3),H.T)
            solve = lambda A: np.linalg.solve(L,A.reshape(9)).reshape(3,3)
            W = solve(Q)
            assert norm(Q)<1e-12 and norm(W)<1e-12 and norm(H@W+W@H-Q)<1e-13
            K = np.array([[0.,-1,0],[1,0,0],[0,0,0]])
            assert norm(solve(K-K.T))>1 and norm(polar(c+1e-4*o@K)[0]-o)>1e-5
        for t in grid:
            for eps in [-eta,eta]:
                for tau in [-t,t]:
                    sigma = rho+eps*hidden
                    a = np.trace(hidden@(sigma-rho)).real/np.trace(hidden@hidden).real
                    state = sigma+tau*a*Y
                    assert abs(a-eps)<1e-15 and abs(np.trace(state)-1)<1e-14
                    assert np.linalg.eigvalsh(state).min()>.0248
                    means,blocks = observe(state)
                    R,V = polar(blocks)
                    assert norm(means-m)<1e-14 and V.min()>.01999
                    assert norm(blocks-C-eps*tau*O/np.sqrt(3))<1e-14
                    assert norm(blocks-C)>1e-9 and norm(R-O)<1e-12
                    angles += 3
    assert angles==864
    print(json.dumps(dict(candidate_indices=ids,source_magnitudes=grid,
        finite_states=angles//3,edge_comparisons=angles,rotation_difference_below=1e-12,
        sylvester_and_skew_below=1e-12,skew_controls=36,all_assertions_passed=True),indent=2))
if __name__=="__main__":
    check()
