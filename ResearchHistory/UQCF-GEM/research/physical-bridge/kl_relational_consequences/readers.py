"""Single-leaf channels, joint signs and auxiliary coherence reconstruction."""
from pathlib import Path
import runpy
from io import StringIO
from contextlib import redirect_stdout
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
with redirect_stdout(StringIO()):
    z=runpy.run_path(str(Path(__file__).with_name("invariants.py")))
S,T,ix,validate,same,adj,inert,prob,read=[z[k] for k in ("S","T","ix","validate","same","adj","inert","prob","read")]
q=2**-.5
A=q*np.array([1,0,0,1])
B=q*np.array([0,1,1,0])
tags=np.eye(4)
blank,x,y,w=tags
base=inert(-q,-q)
def law(sign):
    V=np.pad(base,((0,0),(0,1),(0,0)))
    V[:,:,-1]=np.outer(q*(A+sign*1j*B),w)
    validate(V,tags,tags[[0,2,1,3]])
    same(prob(V),prob(base))
    return V

def reductions(V):
    chart=np.einsum("ati,btj->abij",V,V.conj()).reshape(2,2,2,2,9,9)
    return (np.einsum("abcbij->acij",chart),np.einsum("abadij->bdij",chart),
            np.einsum("aati->ati",chart.reshape(4,4,9,9)),
            np.einsum("ati,auj->tuij",V,V.conj()))

Vp,Vm=law(1),law(-1)
Rplus,Rminus=map(reductions,(Vp,Vm))
for a,b in zip(Rplus[:3],Rminus[:3]):
    same(a,b)
for j in range(9):
    same(Rplus[3][:,:,j,j],Rminus[3][:,:,j,j])
Y=np.array([[0,-1j],[1j,0]])
P=np.kron(Y,np.diag([1,-1]))
for sign,V in [(1,Vp),(-1,Vm)]:
    same(read(V,P)[-1,-1],sign)
    same(P@V[:,:,-1],sign*V[:,:,-1])
    same(V[:,:,ix],Vp[:,:,ix])
# One coherent test of the tag reveals an old channel difference.
probe=np.zeros(9)
probe[-1]=q
probe[ix]=q*B
delta=np.einsum("abij,i,j->ab",Rplus[3]-Rminus[3],probe,probe)
same(np.linalg.norm(delta,ord="nuc")/2,q)
print("Both swaps, unitary completions, all 81 basis probabilities checked.")
print("All 81 input matrix units: two local channels and ordinary output distributions coincide.")
print("Same tag for every basis preparation. Joint Y tensor Z on 33 gives +1 and -1.")
print("Coherent (33 + split)/sqrt(2) exposes tag distance 1/sqrt(2).")
# The 33 flag is fixed in both implementations. Check its entire effect.
same(read(Vp,np.eye(4)),np.eye(9))
for V in (Vp,Vm):
    same(np.einsum("ati,buj,ab,tu->ij",V.conj(),V,np.eye(4),np.outer(w,w)),np.diag([0]*8+[1]))

def test_extension(V,W):
    # V[t,r,i], W[t,r,e,i]. Every terminal t keeps tag blank and extra e0.
    k=V.shape[1]
    same(np.einsum("atei,atej->ij",W.conj(),W),np.eye(9))
    old=np.zeros_like(W)
    old[:,:,0,:]=V
    same(W[:,:,:,ix],old[:,:,:,ix])
    recovered=np.zeros_like(V)
    for a,i in product(range(4),range(9)):
        # Evaluate the old tag channel on |i><t| using four physical projectors.
        f,g=np.eye(9)[[i,ix[a]]]
        D=np.zeros((k,k),complex)
        for phase in [1,-1,1j,-1j]:
            v=f+phase*g
            raw=np.einsum("btej,j->bte",W,v)
            D+=phase*np.einsum("bte,bue->tu",raw,raw.conj())/4
        recovered[a,:,i]=D[:,0]
    same(recovered,W[:,:,0,:])
    overlap=np.vdot(V,recovered)
    loss=np.linalg.norm(W-old)**2
    same(loss,2*(9-overlap.real))
    assert loss<=2*np.sqrt(5)*np.linalg.norm(V-recovered)+1e-11
    return loss

for V in [Vp,Vm,base]:
    same(test_extension(V,V[:,:,None,:]),0)
rng=np.random.default_rng(20261215)
for _ in range(100):
    # Arbitrary extra tags on the five damaged columns, terminal blanks kept fixed.
    E=np.zeros((4,4,3,9),complex)
    E[:,:,0,:]=Vp
    L=rng.normal(size=(44,5))+1j*rng.normal(size=(44,5))
    Q=np.linalg.qr(L)[0]
    Eflat=E.reshape(48,9)
    Eflat[np.ix_([j for j in range(48) if j%12],[2,5,6,7,8])]=Q
    assert test_extension(Vp,E)>0
print("Reconstruction and norm identity pass for original lifts and 100 arbitrary larger isometries.")
print("PASS")
