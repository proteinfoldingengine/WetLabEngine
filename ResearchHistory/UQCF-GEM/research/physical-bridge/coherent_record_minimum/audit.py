"""Exact structural/numerical reconstruction of v15.15 coherent event gates.
Uses the already executed PR314 source-formula reconstruction as baseline.
Original full Python modules are not imported. No new event law.
"""
import argparse, hashlib, importlib.util, json, sys
from pathlib import Path
import numpy as np

p=argparse.ArgumentParser()
p.add_argument('--baseline',type=Path,default=Path(__file__).resolve().parent.parent/'event_local_readiness'/'audit.py')
args=p.parse_args()
raw=args.baseline.read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='6f39b584fe5d6d7bb07538ad6695e059c15b043a'
spec=importlib.util.spec_from_file_location('pr314',args.baseline)
a=importlib.util.module_from_spec(spec);sys.modules[spec.name]=a;spec.loader.exec_module(a)
D=16;N=256;TOL=1e-10
E=a.E

def bit(x,q):return (x>>(3-q))&1

def controller(e):
    out=np.zeros((N,N),complex)
    for m in range(D):
        u=a.u(e)
        if e=='B2':u=a.unitary(a.word('IIIY'),.6 if bit(m,0)==0 else -.6)@u
        out[m*D:(m+1)*D,m*D:(m+1)*D]=u
    return out

def copy(e):
    q=E.index(e);g=np.zeros((N,N),complex)
    for m in range(D):
        for s in range(D):g[(m^(bit(s,q)<<(3-q)))*D+s,m*D+s]=1
    return g

G={e:copy(e)@controller(e) for e in E}
assert all(np.linalg.norm(g.conj().T@g-np.eye(N))<TOL for g in G.values())

# Order of eight qubits: memory A1,A2,B1,B2; system A1,A2,B1,B2.
def partial(rho,keep):
    keep=list(keep);other=[i for i in range(8) if i not in keep];order=keep+other
    q=rho.reshape([2]*16).transpose(order+[i+8 for i in order])
    d=2**len(keep);f=2**len(other)
    return np.trace(q.reshape(d,f,d,f),axis1=1,axis2=3)

def embed_operator(g,keep):
    keep=list(keep);other=[i for i in range(8) if i not in keep];order=keep+other
    back=list(np.argsort(order));f=2**len(other)
    return np.kron(g,np.eye(f)).reshape([2]*16).transpose(back+[i+8 for i in back]).reshape(N,N)

# Factor the original gate: A1 memory, B2 memory, B1 system, B2 system.
keep=[0,3,6,7]
small=partial(G['B2'],keep)/(2**(8-len(keep)))
res=float(np.linalg.norm(G['B2']-embed_operator(small,keep)))
assert res<TOL
# The four-qubit reduced operator is unitary; A1 memory control cannot be dropped.
assert np.linalg.norm(small.conj().T@small-np.eye(16))<TOL
omissions={}
for i in keep:
    sub=[j for j in keep if j!=i]
    part=partial(G['B2'],sub)/(2**(8-len(sub)))
    omissions[str(i)]=float(np.linalg.norm(G['B2']-embed_operator(part,sub)))
    assert omissions[str(i)]>1e-3
# Exact block-controlled structure: B1 memory bit is unused in the gate,
# but its readiness condition in v15.14/v15.15 is a separate premise.
mem_blocks=controller('B2').reshape(D,D,D,D)
within=max(float(np.linalg.norm(mem_blocks[m,:,m,:]-mem_blocks[k,:,k,:])) for m in range(D) for k in range(D) if bit(m,0)==bit(k,0))
across=min(float(np.linalg.norm(mem_blocks[m,:,m,:]-mem_blocks[k,:,k,:])) for m in range(D) for k in range(D) if bit(m,0)!=bit(k,0))
assert within<TOL and across>1e-3

def joint(r):
    out=np.zeros((N,N),complex);out[:D,:D]=r;return out

def apply(r,e):return G[e]@r@G[e].conj().T

def project_memory(r,q,b):
    mask=np.array([bit(i//D,q)==b for i in range(N)])
    out=r*mask[:,None]*mask[None,:];w=float(np.trace(out).real)
    assert w>0;return out/w,w

def erase(r,q):
    # Diagnostic alternative input: trace out the record and put a blank in its place.
    # Not a native event or physical operation asserted by the source.
    keep=[i for i in range(8) if i!=q];v=partial(r,keep)
    order=[q]+keep;back=list(np.argsort(order))
    return np.kron(np.diag([1.,0.]),v).reshape([2]*16).transpose(back+[i+8 for i in back]).reshape(N,N)

def dephase(r,q):
    bits=np.array([bit(i//D,q) for i in range(N)])
    return r*(bits[:,None]==bits[None,:])

def receiver(r):return partial(r,[2,3,6,7])
def outcome0(r):return float(np.trace(partial(r,[3])@np.diag([1.,0.])).real)

cases=[]
for b in (0,1):
    f,_=a.advance(a.Frame((),a.initial(),a.initial(),1.),'B1',b)
    # Supplied product calibration, with the original B1 memory bit set.
    product=np.kron(a.marginalA(f.rho),a.marginalB(f.rho))
    prepared=np.zeros((N,N),complex);m=b<<1;prepared[m*D:(m+1)*D,m*D:(m+1)*D]=product
    source=apply(prepared,'A1')
    branches=[]
    for h in (0,1):
        r,w=project_memory(source,0,h)
        assert abs(np.trace(partial(r,[4])@np.diag([1-h,h])).real-1)<TOL
        normal=apply(r,'B2');dephased=apply(dephase(r,0),'B2')
        blank=apply(erase(r,0),'B2');noB1=apply(erase(r,2),'B2')
        # Also remove the system's A1 value, retaining its memory value.
        noSourceSystem=apply(erase(r,4),'B2')
        assert a.distance(receiver(normal),receiver(dephased))<TOL
        # B1 memory erase changes that memory itself, so compare B2 output plus B system only.
        assert a.distance(partial(normal,[3,6,7]),partial(noB1,[3,6,7]))<TOL
        assert a.distance(receiver(normal),receiver(noSourceSystem))<TOL
        assert abs(outcome0(normal)-outcome0(noB1))<TOL
        assert abs(outcome0(normal)-outcome0(noSourceSystem))<TOL
        branches.append(dict(h=h,weight=w,normal_p0=outcome0(normal),blank_A1_memory_p0=outcome0(blank),erase_B1_memory_p0=outcome0(noB1),erase_source_system_A1_p0=outcome0(noSourceSystem),before_receiver=receiver(r),after_receiver=receiver(normal),blank_receiver=receiver(blank)))
    pre=a.distance(branches[0]['before_receiver'],branches[1]['before_receiver'])
    post=a.distance(branches[0]['after_receiver'],branches[1]['after_receiver'])
    blank=a.distance(branches[0]['blank_receiver'],branches[1]['blank_receiver'])
    assert pre<TOL and post>1e-3 and blank<TOL
    # Unselected coherent source event vs dephased memory: B2 receiver output ignores
    # off-diagonal A1 memory terms, since A1 is preserved and traced out.
    coh=apply(source,'B2');deph=apply(dephase(source,0),'B2')
    assert a.distance(receiver(coh),receiver(deph))<TOL
    cases.append(dict(B1=b,initial_receiver_distance=pre,post_receiver_distance=post,blank_memory_receiver_distance=blank,coherent_vs_dephased_receiver_distance=a.distance(receiver(coh),receiver(deph)),branches=[{k:v for k,v in x.items() if not isinstance(v,np.ndarray)} for x in branches]))
# A1/B1 are separately supplied events. B1 is not a memory control but its
# system operation does not generally commute with B2. Do not remove readiness.
comm=float(np.linalg.norm(G['B2']@G['B1']-G['B1']@G['B2']))
assert comm>1e-3
print(json.dumps(dict(source_blobs={'coherent_records.py':'fdf5367b11729fc1e2bfccd8d8daa2a0c7209049','adaptive.py':'44a87e4cc5bcf531ef7798aadab5d9dbba3482cb','v1513.py':'95d0303d617422d74e61ae017f0354233ec9454b','pr314_baseline':'6f39b584fe5d6d7bb07538ad6695e059c15b043a'},factor_support=keep,factor_residual=res,omission_residuals=omissions,within_A1_blocks=within,across_A1_blocks=across,B1_B2_commutator=comm,cases=cases,scope='Independent reconstruction of inherited coherent gates; supplied memory, calibration and event call. Erasures are diagnostic alternative inputs only. Original full modules not executed. No P1 typing or physical acquisition.',native_bridge_status='NOT_DERIVED',gemini_called=False),indent=2,sort_keys=True))
