"""Independent source-formula reconstruction of v15.13/v15.14.
Not an import/execution of the complete original modules.
Tests prefixes directly, not run(schedule, future outcome script).
"""
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
import numpy as np
import json
E=('A1','A2','B1','B2')
READS={'A1':(), 'A2':('A1',), 'B1':(), 'B2':('A1','B1')}
P={'I':np.eye(2,dtype=complex),'X':np.array([[0,1],[1,0]],complex),'Y':np.array([[0,-1j],[1j,0]],complex),'Z':np.diag([1.,-1.]).astype(complex)}
TOL=1e-10

def word(w):
    out=np.ones((1,1),complex)
    for c in w:out=np.kron(out,P[c])
    return out

def unitary(g,t):
    vals,vecs=np.linalg.eigh(g)
    return (vecs*np.exp(-1j*t*vals))@vecs.conj().T

@lru_cache(None)
def u(e):
    g,t={'A1':(.47*word('YIII')+.19*word('ZXII'),.65),'A2':(.41*word('IYII')+.17*word('ZXII'),.55),'B1':(.37*word('IIYI')+.23*word('IIZX'),-.45),'B2':(.43*word('IIIY')+.13*word('IIZX'),.70)}[e]
    return unitary(g,t)

@lru_cache(None)
def proj(e,b):
    i=E.index(e)
    return (np.eye(16)+(1 if b==0 else -1)*word('I'*i+'Z'+'I'*(3-i)))/2

def initial():
    v=np.ones(16,complex)/4
    rho=.9*np.outer(v,v.conj())+.1*np.eye(16)/16
    a=unitary(.39*word('ZIZI')+.27*word('IZIZ')+.17*word('YIII'),.9)
    return a@rho@a.conj().T

@dataclass(frozen=True)
class Frame:
    records:tuple
    rho:np.ndarray
    tau:np.ndarray
    mass:float
    @property
    def done(self):return tuple(e for e,b in self.records)

def enabled(f):return tuple(e for e in E if e not in f.done and all(k in f.done for k in READS[e]))

def instrument(f,e):
    assert e in enabled(f)
    if e=='B2':return unitary(word('IIIY'),.6 if dict(f.records)['A1']==0 else -.6)@u(e)
    return u(e)

def advance(f,e,b):
    k=proj(e,b)@instrument(f,e)
    raw=k@f.rho@k.conj().T
    w=float(np.trace(raw).real);assert w>0
    rho=raw/w;tau=k@f.tau@k.conj().T
    d=dict(f.records);d[e]=b
    pairs=tuple((e,d[e]) for e in E if e in d)
    r=np.eye(16,dtype=complex)
    for k,v in pairs:r=r@proj(k,v)
    assert np.linalg.norm(r@rho@r-rho)<TOL
    return Frame(pairs,rho,tau,float(np.trace(tau).real)),w

def distance(a,b):
    d=a-b;return float(np.abs(np.linalg.eigvalsh((d+d.conj().T)/2)).sum()/2)

def marginalB(a):return np.trace(a.reshape(4,4,4,4),axis1=0,axis2=2)
def marginalA(a):return np.trace(a.reshape(4,4,4,4),axis1=1,axis2=3)

def main():
    rho=initial();root=Frame((),rho,rho,1.)
    contexts={():root};frontier=[root];edges=[]
    while frontier:
        f=frontier.pop()
        for e in enabled(f):
            for bit in (0,1):
                n,w=advance(f,e,bit)
                if n.records in contexts:
                    old=contexts[n.records]
                    assert distance(n.rho,old.rho)<TOL and abs(n.mass-old.mass)<TOL
                else:contexts[n.records]=n;frontier.append(n)
                edges.append(dict(before=f.records,event=e,outcome=bit,after=n.records,weight=w,newly_enabled=sorted(set(enabled(n))-set(enabled(f)))))
    # Same prefix with fixed realized B1 value; append A1, no future call or outcome supplied.
    cases=[]
    for b in (0,1):
        f=contexts[(('B1',b),)]
        assert 'B2' not in enabled(f)
        fs=[];probs=[];eff=[]
        for h in (0,1):
            a,w=advance(f,'A1',h);assert 'B2' in enabled(a);fs.append((a,w))
            op=instrument(a,'B2');ef=op.conj().T@proj('B2',0)@op
            eff.append(ef)
            probs.append(float(np.trace(ef@a.rho).real))
        # Source-only nonselective update cannot change the complete B marginal.
        mean=sum(w*marginalB(a.rho) for a,w in fs)
        assert distance(mean,marginalB(f.rho))<TOL
        # Effect difference at the shared B1 sector, on the B2 qubit only.
        # The A1-dependent rotation is the only differing supplied control parameter.
        inds=[b*2,b*2+1]
        local=[]
        for ef in eff:
            eB=np.trace(ef.reshape(4,4,4,4),axis1=0,axis2=2)/4
            local.append(eB[np.ix_(inds,inds)])
        norm=float(np.linalg.norm(local[0]-local[1],2))
        assert abs(norm-np.sin(1.2))<TOL
        # Matched product preparation: same B state in both branches even conditionally.
        # No new dynamics; diagnostic independent A and B from historical prefix marginals.
        rprod=np.kron(marginalA(f.rho),marginalB(f.rho));g=Frame(f.records,rprod,rprod,1.)
        gp=[advance(g,'A1',h) for h in (0,1)]
        assert distance(marginalB(gp[0][0].rho),marginalB(gp[1][0].rho))<TOL
        pg=[]
        for h,(a,w) in enumerate(gp):
            op=instrument(a,'B2');pg.append(float(np.trace(op.conj().T@proj('B2',0)@op@a.rho).real))
        # A1 is absent if only B1 exists; both bits make B2 ready. The pre-existing READS
        # declaration is essential. The test does not change the original controller.
        cases.append(dict(B1=b,old_ready=enabled(f),new_ready=[enabled(a) for a,w in fs],A1_weights=[w for a,w in fs],B2_zero_probability=probs,receiver_conditional_distance=distance(marginalB(fs[0][0].rho),marginalB(fs[1][0].rho)),nonselective_receiver_distance=distance(mean,marginalB(f.rho)),effect_operator_norm=norm,product_preparation_receiver_distance=distance(marginalB(gp[0][0].rho),marginalB(gp[1][0].rho)),product_preparation_B2_zero_probability=pg))
    # Presence versus value: every edge adding A1 or B1 can make B2 available iff the other exists and B2 is not done.
    b2opens=[x for x in edges if 'B2' in x['newly_enabled']]
    for x in edges:
        old=dict(x['before']); expected=(x['event']=='A1' and 'B1'in old) or (x['event']=='B1' and 'A1'in old)
        assert ('B2'in x['newly_enabled'])==expected
    return dict(source_pins={'adaptive.py':'44a87e4cc5bcf531ef7798aadab5d9dbba3482cb','v1513.py':'95d0303d617422d74e61ae017f0354233ec9454b'},contexts=len(contexts),branch_edges=len(edges),B2_opening_edges=len(b2opens),B2_opening_by_event={e:sum(x['event']==e for x in b2opens) for e in ('A1','B1')},B2_opening_branches=b2opens,terminal_contexts=sum(not enabled(f) for f in contexts.values()),cases=cases,scope='Independent source-formula numerical reconstruction. Original full Python modules not imported. Current prefix plus event/outcome supplied, no future schedule or endpoint. Original declared READS and rotation are retained. Product preparation diagnostic, not a native occurrence. No P1-to-quantum or fixed six-vertex typing earned.',native_bridge_status='NOT_DERIVED',gemini_called=False)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
