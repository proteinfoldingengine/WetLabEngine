"""State-only participation guard for pinned Genesis direct-sum writer.
Reconstructs the archived equations; does not claim an original runtime import.
"""
import json
import numpy as np

rng = np.random.default_rng(20261213)
checks = 0
max_residual = 0.0

def dag(a):
    return a.conj().T

def ck(a, b, tol=2e-10):
    global checks, max_residual
    err = float(np.max(np.abs(np.asarray(a) - np.asarray(b))))
    checks += 1
    max_residual = max(max_residual, err)
    assert err < tol, (checks, err)

def psqrt(a):
    s, v = np.linalg.eigh(a)
    assert min(s) > -1e-12
    return (v * np.sqrt(np.maximum(s, 0))) @ dag(v)

# event_commutant_handoff.py, blob 69d7dda4c9807cb82458e47257eb152f951479e3
I = np.eye(2)
M = np.array([[1/2, -1/3], [0, 2/3]])
Q = M @ np.linalg.inv(psqrt(dag(M) @ M))
Q_exact = np.array([[7, -2], [2, 7]]) / np.sqrt(53)
ck(Q, Q_exact)
W = np.block([[psqrt(I-M@dag(M)), M], [-Q@dag(M), Q@psqrt(I-dag(M)@M)]])
ck(dag(W)@W, np.eye(4))
D = W[2:, 2:]
P = dag(D)@D
ck(P, I-dag(M)@M)
lam = np.array([(29-np.sqrt(265))/72, (29+np.sqrt(265))/72])
ck(np.linalg.eigvalsh(dag(M)@M), lam)
ck(np.linalg.svd(D, compute_uv=False)**2, 1-lam)

def writer(target):
    out = np.eye(6)
    idx = [2*target, 2*target+1, 4, 5]
    out[np.ix_(idx, idx)] = W
    return out

W0, W1 = writer(0), writer(1)
E = np.eye(6)[:, 4:]
H = W0@E
T = W1@H
ck(dag(E)@E, I)
ck(dag(H)@H, I)
ck(dag(T)@T, I)
ck(dag(E)@H, D)
G = dag(H)@T
ck(G, I-P+P@D)

# Necessary/sufficient cross-Gram condition for two exact pure isometry actions.
def best_scalar(A, B):
    c = np.vdot(B, A) / np.vdot(B, B)
    c = c / max(1., abs(c))
    return c, float(np.linalg.norm(A-c*B))

c_idle, r_idle = best_scalar(D, I)
c_next, r_next = best_scalar(D, G)
non_normal = float(np.linalg.norm(dag(D)@D-D@dag(D)))
assert r_idle > .1 and r_next > .1 and non_normal > .1
# Positive control: two orthogonal sectors can be routed to identical outputs
# with separate fixed environment flags and no information loss on either code.
O = np.eye(4)[:, :2]; N = np.eye(4)[:, 2:]
ck(dag(O)@N, np.zeros((2,2)))
# Nonorthogonal positive control: E2^dag H2 = cI, which admits an exact reset.
c0 = .6; H2 = c0*O+np.sqrt(1-c0**2)*N
ck(dag(O)@H2, c0*I)
V2 = np.column_stack([np.vstack([H2, np.zeros_like(H2)]), np.vstack([c0*H2, np.sqrt(1-c0**2)*H2])])
X2 = np.column_stack([O,H2]); ck(dag(V2)@V2, dag(X2)@X2)
U2 = V2@np.linalg.inv(X2); ck(dag(U2)@U2, np.eye(4))

# Explicit optimal symmetric conclusive guard. The input code embeddings span
# four dimensions of the six-dimensional system; dual maps annihilate the
# other code and preserve all logical amplitudes on their own code.
X = np.column_stack([E,H]); Gram = dag(X)@X
p = float(1-np.sqrt(1-lam[0]))
ck(np.min(np.linalg.eigvalsh(Gram)), p)
Y = np.linalg.pinv(X)
ck(Y@X, np.eye(4))
A = np.sqrt(p)*H@Y[:2, :]
B = np.sqrt(p)*T@Y[2:, :]
F = dag(A)@A+dag(B)@B
assert np.linalg.eigvalsh(np.eye(6)-F)[0] > -1e-10
C = psqrt(np.eye(6)-F)
ck(dag(A)@A+dag(B)@B+dag(C)@C, np.eye(6))
ck(A@E, np.sqrt(p)*H); ck(A@H, np.zeros((6,2)))
ck(B@H, np.sqrt(p)*T); ck(B@E, np.zeros((6,2)))
# A higher common success p violates positivity on the worst Gram direction.
assert np.min(np.linalg.eigvalsh(Gram-(p+1e-6)*np.eye(4))) < -9e-7
# Single-sided detector: projection onto complement of the other entire code.
P_E, P_H = E@dag(E), H@dag(H)
F_fresh, F_used = np.eye(6)-P_H, np.eye(6)-P_E
ck(dag(E)@F_fresh@E, I-D@dag(D))
ck(dag(H)@F_used@H, dag(M)@M)
ck(np.linalg.eigvalsh(dag(E)@F_fresh@E), lam)
ck(np.linalg.eigvalsh(dag(H)@F_used@H), lam)
ck(F_fresh@H, np.zeros((6,2))); ck(F_used@E, np.zeros((6,2)))
# An optimally uniform one-sided successful exact action.
A1 = np.sqrt(lam[0])*H@Y[:2,:]
B1 = np.sqrt(lam[0])*T@Y[2:,:]
for op in (A1,B1):
    ck(np.linalg.norm(op,2),1.)
ck(A1@E,np.sqrt(lam[0])*H); ck(A1@H,0)
ck(B1@H,np.sqrt(lam[0])*T); ck(B1@E,0)

# Complex reference tests: preserving unknown logical state, not only basis rays.
for _ in range(256):
    v = rng.normal(size=4)+1j*rng.normal(size=4)
    v /= np.linalg.norm(v)
    f = np.kron(E,I)@v; o = np.kron(H,I)@v
    ck(np.kron(A,I)@f, np.sqrt(p)*o)
    ck(np.kron(A,I)@o, 0)
    ck(np.kron(B,I)@o, np.sqrt(p)*np.kron(T,I)@v)
    ck(np.kron(B,I)@f, 0)
    ck(np.kron(A1,I)@f,np.sqrt(lam[0])*o)
    ck(np.kron(B1,I)@o,np.sqrt(lam[0])*np.kron(T,I)@v)
    ck(sum(np.linalg.norm(np.kron(K,I)@f)**2 for K in (A,B,C)),1.)
    ck(sum(np.linalg.norm(np.kron(K,I)@o)**2 for K in (A,B,C)),1.)

# Pure or mixed input program flags independent of the logical state:
# any nonzero overlap multiplies D but cannot change its nonproportionality.
# Orthogonal flags allow controlled application of the two inherited writers.
Cflag = np.block([[W0, np.zeros((6,6))], [np.zeros((6,6)), W1]])
ck(dag(Cflag)@Cflag,np.eye(12))
Ef = np.vstack([E,np.zeros_like(E)])
Hf = np.vstack([np.zeros_like(H),H])
ck(Cflag@Ef,np.vstack([H,np.zeros_like(H)]))
ck(Cflag@Hf,np.vstack([np.zeros_like(T),T]))
flag_table = []
for alpha in (0.,.1,.25,.5,.75,1.):
    Htag = np.vstack([alpha*H,np.sqrt(1-alpha**2)*H])
    Xtag = np.column_stack([Ef,Htag])
    Gramtag = dag(Xtag)@Xtag
    ptag = 1-alpha*np.linalg.norm(D,2)
    ck(dag(Ef)@Htag,alpha*D)
    ck(np.min(np.linalg.eigvalsh(Gramtag)),ptag)
    if alpha > 0:
        _,err = best_scalar(alpha*D,G)
        assert err>1e-5
    flag_table.append({'input_flag_overlap':alpha,'common_exact_conclusive_success':float(ptag)})
# Asymmetric no-error heralded route tradeoff: (1-pf)(1-po)>=||D||^2.
tradeoff=[]
smax2=np.linalg.norm(D,2)**2
for pf in np.linspace(0,lam[0],11):
    po=max(0.,1-smax2/(1-pf))
    Bdiag=np.diag([pf,pf,po,po])
    ck(np.min(np.linalg.eigvalsh(Gram-Bdiag)),0.)
    assert np.min(np.linalg.eigvalsh(Gram-Bdiag-np.diag([0,0,1e-6,1e-6]))) < -1e-8
    tradeoff.append([float(pf),float(po)])

print(json.dumps(dict(checks=checks,max_residual=max_residual,transfer_eigenvalues=lam.tolist(),cross_gram_singular_values=np.linalg.svd(D,compute_uv=False).tolist(),idle_best_scalar=float(c_idle),idle_cross_gram_residual=r_idle,next_target_best_scalar=float(c_next),next_target_cross_gram_residual=r_next,non_normality_frobenius=non_normal,one_sided_uniform_success=float(lam[0]),two_sided_uniform_success=p,reference_tests=256,flag_overlap_controls=flag_table,asymmetric_tradeoff=tradeoff,source_scope='reconstructed pinned direct-sum writer equations; supplied target and authored guard'),indent=2,sort_keys=True))
