"""Unchanged v15.14 B2 prior/support controls; illustrative quantum fixture only."""
import hashlib
from dataclasses import replace
from pathlib import Path
import sys
import json
import numpy as np
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'demos/v15.14-record-dependencies/adaptive.py').is_file())
ARCH=ROOT/'demos/v15.14-record-dependencies'
sys.path.insert(0,str(ARCH))
import adaptive as m

for file, expected in (("adaptive.py","44a87e4cc5bcf531ef7798aadab5d9dbba3482cb"),
                       ("vendor/v1513.py","95d0303d617422d74e61ae017f0354233ec9454b")):
    raw=(ARCH/file).read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==expected

I=np.eye(16)
b=m.base
P=lambda q,x:b.projector(q,x)
K=lambda a,v,x:P(3,x)@m.instrument("B2",{"A1":a,"B1":v})
dist=b.distance
def red(state):
    return np.trace(state.reshape(4,4,4,4),axis1=0,axis2=2)
def accept(frame,x):
    try:return m.advance(frame,"B2",x)
    except ArithmeticError as e:
        assert str(e)=="state or retained-record invariant failed"
        return None
def marked(frame,rho,tau=None):
    return replace(frame,rho=m._frozen(rho),tau=m._frozen(rho*frame.mass if tau is None else tau))
def set_a(frame,k):
    return replace(frame,records=tuple((e,k if e=="A1" else h) for e,h in frame.records))
def round12(x):return round(float(x),12)

# All four actual A1/B1 prefixes in each admissible order, both outcome branches.
runs=[]; counterfeit=[]; mixtures=[]; masses=[]
for v in (0,1):
    for a in (0,1):
        f=m.advance(m.advance(m.start(),"A1",a),"B1",v)
        q=m.advance(m.advance(m.start(),"B1",v),"A1",a)
        assert dist(f.rho,q.rho)<1e-12
        lost=replace(f,records=tuple((e,h) for e,h in f.records if e!='A1'))
        assert 'B2' not in m.enabled(lost)
        try: m.advance(lost,'B2',0)
        except m.MissingRecord: pass
        else: raise AssertionError('sector alone authorized B2')
        real=[m.advance(f,"B2",x) for x in (0,1)]
        assert abs(sum(x.conditional_weight for x in real)-1)<1e-12
        runs.append([a,v,*map(round12,[x.conditional_weight for x in real])])
        # Recording an opposite A1 bit without its state changes neither B1 nor the quantum input.
        lie=set_a(f,1-a)
        assert all(accept(lie,x) is None for x in (0,1))
        # No A1=1-a operation occurred. Locally flip the A1 state register in a matched control.
        X=b.tensor_word("XIII")
        copy=marked(lie,X@f.rho@X,X@f.tau@X)
        assert dist(red(f.rho),red(copy.rho))<1e-12
        sx=[accept(copy,x) for x in (0,1)]
        assert all(z is not None and z.control_bit==1-a for z in sx)
        opposite=m.advance(m.advance(m.start(),"A1",1-a),"B1",v)
        assert dist(copy.rho,opposite.rho)>0.01
        counterfeit.append([a,v,round12(dist(f.rho,copy.rho)),round12(dist(copy.rho,opposite.rho)),*[round12(t.conditional_weight) for t in sx]])
        u=m.instrument("B2",{"A1":a,"B1":v}); declared=P(0,a)@P(2,v)
        assert np.linalg.norm(u@declared-declared@u)<1e-12
        for target in (0,1):
            wrong_a=1-a
            j=(wrong_a<<3)|(v<<1)|(1-target)
            wrong_out=np.eye(16)[:,j]
            bad=u.conj().T@wrong_out
            wrong_rho=np.outer(bad,bad.conj())
            w=0.4
            mixture=marked(f,(1-w)*f.rho+w*wrong_rho)
            yes=accept(mixture,target); no=accept(mixture,1-target)
            assert yes is not None and no is None
            assert dist(yes.rho,real[target].rho)<1e-12
            assert abs(yes.conditional_weight-(1-w)*real[target].conditional_weight)<1e-12
            mm=[np.trace((I-declared)@K(a,v,x)@mixture.rho@K(a,v,x).conj().T).real for x in (0,1)]
            assert abs(sum(mm)-w)<1e-12 and abs(mm[target])<1e-12
            mixtures.append([a,v,target,*map(round12,mm),round12(yes.conditional_weight)])
        # Does an intact rho but mismatched unnormalized archive tau escape the guard?
        wrong_tau=X@f.tau@X
        mismatched=marked(f,f.rho,wrong_tau)
        for x in (0,1):
            z=accept(mismatched,x)
            assert z is not None
            assert np.trace((I-declared)@z.tau).real>1e-6
            assert abs(np.trace((I-declared)@z.rho).real)<1e-12
            masses.append([a,v,x,round12(z.mass)])
print(json.dumps(dict(genuine=runs,opposite_metadata_only_rejected=8,
  sector_matching_alternatives=counterfeit,one_branch_contaminations=mixtures,
  mismatched_tau_accepted=masses),indent=2))
