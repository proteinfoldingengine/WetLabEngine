"""Check the closed-form reduced state of the E1 lift (proof of L4, RESULT.md section 1) entry-by-entry against exact
partial traces, and search for counterexamples to 'class-profile equality is necessary' outside the pair-mixed case."""
import numpy as np, itertools, json, random, time, sys
from math import factorial
from collections import Counter, defaultdict
t0=time.time()
def log(*a): print(f'[{time.time()-t0:6.1f}s]',*a,flush=True)
def lift(W):
    n,M=W.shape; vecs=set(tuple(W[:,p].reshape(-1)) for p in itertools.permutations(range(M)))
    v=np.zeros(2**(n*M))
    for bits in vecs: v[int(''.join(map(str,bits)),2)]=1
    return v/np.linalg.norm(v)
def rho_brute(v,n,M,S):
    Sc=[i for i in range(n) if i not in S]
    q=[i*M+m for i in S for m in range(M)]; qc=[i*M+m for i in Sc for m in range(M)]
    T=v.reshape([2]*(n*M)).transpose(q+qc).reshape(2**len(q),-1)
    return T@T.T
def classes(W,S):
    n,M=W.shape; Sc=[i for i in range(n) if i not in S]; g=defaultdict(Counter)
    for m in range(M): g[tuple(W[Sc,m])][tuple(W[list(S),m])]+=1
    return g
def pair_mixed(g): return all(len(c)==1 or (len(c)==2 and set(c.values())=={1}) for c in g.values())
def ff(a,d):
    r=1
    for i in range(d): r*=(a-i)
    return r
def rho_formula(W,S):
    n,M=W.shape; g=classes(W,S)
    hist=Counter(); mu=Counter()
    for c in g.values():
        hist.update(c)
        if len(c)==2: mu[frozenset(c)]+=1
    pats=list(itertools.product((0,1),repeat=len(S)))
    seqs=[s for s in itertools.product(pats,repeat=M) if Counter(s)==hist]
    def idx(s):  # chart-major bits: for i in S, for m in range(M): s[m][i]
        bits=[s[m][k] for k in range(len(S)) for m in range(M)]
        return int(''.join(map(str,bits)),2)
    R=np.zeros((2**(len(S)*M),)*2)
    def matchings(D,s,t):
        if not D: yield Counter(); return
        m1=D[0]
        for m2 in D[1:]:
            if s[m1]!=s[m2] and t[m1]==s[m2] and t[m2]==s[m1]:
                rest=[m for m in D if m not in (m1,m2)]
                for mt in matchings(rest,s,t):
                    mt=Counter(mt); mt[frozenset((s[m1],s[m2]))]+=1; yield mt
    for s in seqs:
        for t in seqs:
            D=[m for m in range(M) if s[m]!=t[m]]
            e=Counter(s[m] for m in D)
            pre=1.0
            for r,nr in hist.items(): pre*=factorial(nr-e[r])
            pre/=factorial(M)
            tot=sum(np.prod([ff(mu[k],d) for k,d in mt.items()]) for mt in matchings(D,s,t))
            R[idx(s),idx(t)]=pre*tot
    return R
random.seed(20261207); stats=Counter(); cex=[]
while time.time()-t0<180:
    n=3; M=random.choice([3,4])
    base=[]
    while len(base)<M:
        c=[random.randint(0,1) for _ in range(n)]
        base+= [c,c] if len(base)+2<=M and random.random()<0.7 else [c]
    W=np.array(base[:M]).T.copy()
    for _ in range(random.randint(0,3)): W[random.randrange(n),random.randrange(M)]=0
    v=lift(W)
    for k in (1,2):
        for S in itertools.combinations(range(n),k):
            S=list(S); g=classes(W,S)
            if not pair_mixed(g): stats['non_pair_mixed_skipped']+=1; continue
            Rb=rho_brute(v,n,M,S); Rf=rho_formula(W,S)
            ok=np.allclose(Rb,Rf,atol=1e-12); stats['formula_match' if ok else 'FORMULA_MISMATCH']+=1
            stats['with_offdiag_entries']+= int(np.abs(Rb-np.diag(np.diag(Rb))).max()>1e-12)
    stats['worlds']+=1
    if stats['worlds']%5000==0: log(dict(stats))
# Counterexample search: pairs of worlds with equal S-hist, equal rho_S, but different full class profiles
log('counterexample search'); found=0; tested=0
t1=time.time()
while time.time()-t1<45 and found<3:
    n,M=3,4
    def rw():
        W=np.array([[random.randint(0,1) for _ in range(M)] for _ in range(n)]); return W
    A,B=rw(),rw(); S=[0]
    gA,gB=classes(A,S),classes(B,S)
    hA=sum(gA.values(),Counter()); hB=sum(gB.values(),Counter())
    if hA!=hB: continue
    tested+=1
    pA=Counter(frozenset(c.items()) for c in gA.values()); pB=Counter(frozenset(c.items()) for c in gB.values())
    if pA==pB: continue
    if np.allclose(rho_brute(lift(A),n,M,S),rho_brute(lift(B),n,M,S)):
        found+=1; cex.append(dict(A=A.tolist(),B=B.tolist(),S=S,profileA=str(dict(pA)),profileB=str(dict(pB))))
stats['cex_pairs_tested']=tested; stats['profile_not_necessary_examples']=found
json.dump(dict(stats=stats,counterexamples=cex),open('l4_proof_check.out.json','w'),indent=1,default=str)
log('DONE',dict(stats))
