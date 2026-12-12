#!/usr/bin/env python3
"""GPT-only quantum access test for the Genesis Pin physical-law junction.

This is a NEW finite two-qubit operational witness, not an inherited Genesis
source operation or a validated physical embedding of a tree-view receipt.
Source comparison:
  v15.15 coherent_records.py @ 0c77bf0 (event/record gate with supplied schedule)
  v15.24 composition_gate.py @ 0c77bf0 (conditional batch/no-signalling)
No Gemini, original-module runtime, event generator, or experiment is claimed.
"""
import json
import numpy as np

TOL=2e-12
eye2=np.eye(2,dtype=complex)
eye4=np.eye(4,dtype=complex)
zero=np.array([1,0],complex); one=np.array([0,1],complex)
q=(np.kron(zero,zero)+np.kron(one,one))/np.sqrt(2)
a=(np.kron(zero,zero)-np.kron(one,one))/np.sqrt(2)
b=np.kron(zero,one)
def pure(v):return np.outer(v,v.conj())
Pq,Pa,Pb=map(pure,(q,a,b))
def receiver(rho):
    return np.trace(np.asarray(rho).reshape(2,2,2,2),axis1=0,axis2=2)
def source(rho):
    return np.trace(np.asarray(rho).reshape(2,2,2,2),axis1=1,axis2=3)
def trace_distance(x,y):
    return float(np.abs(np.linalg.eigvalsh(x-y)).sum()/2)
def theta_gate(theta):
    c,s=np.cos(theta),np.sin(theta)
    # Unitary rotation on span{|Phi->,|01>} and identity on its orthogonal complement.
    return (eye4+(c-1)*(Pa+Pb)+s*(np.outer(b,a.conj())-np.outer(a,b.conj())))
def local_map(rho,ks,which):
    assert np.linalg.norm(sum(k.conj().T@k for k in ks)-eye2)<TOL
    ops=[np.kron(k,eye2) if which=="source" else np.kron(eye2,k) for k in ks]
    return sum((op@rho@op.conj().T for op in ops),np.zeros((4,4),complex))
def checks():
    quiet=pure(q);active=pure(a);half=eye2/2
    assert np.linalg.norm(source(quiet)-half)<TOL
    assert np.linalg.norm(source(active)-half)<TOL
    assert np.linalg.norm(receiver(quiet)-half)<TOL
    assert np.linalg.norm(receiver(active)-half)<TOL
    X=np.array([[0,1],[1,0]],complex)
    corr=np.kron(X,X)
    assert abs(np.trace(quiet@corr)-1)<TOL
    assert abs(np.trace(active@corr)+1)<TOL
    # Receiver-only CPTP must act identically on identical receiver marginals.
    gamma=.37
    damp=[np.array([[1,0],[0,np.sqrt(1-gamma)]],complex),
          np.array([[0,np.sqrt(gamma)],[0,0]],complex)]
    for ks in ((eye2,), (pure(zero),pure(one)), damp):
        outq=local_map(quiet,ks,"receiver")
        outa=local_map(active,ks,"receiver")
        assert np.linalg.norm(receiver(outq)-receiver(outa))<TOL
        # Nonselective source-only CPTP operation cannot transmit any change to R.
        sq=local_map(quiet,ks,"source")
        sa=local_map(active,ks,"source")
        assert np.linalg.norm(receiver(sq)-receiver(quiet))<TOL
        assert np.linalg.norm(receiver(sa)-receiver(active))<TOL
    tested=[]
    for name,t in (("identity",0.),("pi_over_six",np.pi/6),
                   ("pi_over_four",np.pi/4),("pi_over_two",np.pi/2)):
        U=theta_gate(t)
        assert np.linalg.norm(U.conj().T@U-eye4)<TOL
        qq=U@quiet@U.conj().T
        aa=U@active@U.conj().T
        assert np.linalg.norm(qq-quiet)<TOL  # full-joint exact quietness
        delta=trace_distance(receiver(aa),receiver(qq))
        s,c=np.sin(t),np.cos(t)
        analytic=np.sqrt(s**4/4+(s*c)**2/2)
        assert abs(delta-analytic)<TOL
        tested.append({"theta":name,"receiver_trace_distance":round(delta,12),
                       "quiet_full_state_error":round(float(np.linalg.norm(qq-quiet)),12),
                       "unitarity_error":round(float(np.linalg.norm(U.conj().T@U-eye4)),12)})
    assert abs(tested[0]["receiver_trace_distance"])<TOL
    assert abs(tested[-1]["receiver_trace_distance"]-.5)<TOL
    return {"input_receiver_marginals":"I/2 for both quiet and active",
       "input_source_marginals":"I/2 for both quiet and active",
       "joint_correlation_X_tensor_X":{"quiet":1,"active":-1},
       "receiver_only_CPTP_controls":3,
       "source_only_nonselective_CPTP_controls":3,
       "joint_unitary_family":tested,
       "verdict":"LOCAL_ACCESS_INSUFFICIENT_JOINT_ACCESS_CONDITIONALLY_SUFFICIENT",
       "status":"NEW_TWO_QUBIT_WITNESS_NOT_NATIVE_GENESIS_NOT_PHYSICALLY_DERIVED",
       "supplied":["tensor factorization","quiet and active preparation",
                   "joint coupling generator","coupling parameter theta","invocation"],
       "not_supplied_by_inherited_genesis":["native source-to-receiver coupling",
                  "event-owned quantum encoding","physical transition probability or rate"],
       "gemini_called":False,"native_bridge_status":"NOT_DERIVED"}
if __name__=="__main__":print(json.dumps(checks(),indent=2,sort_keys=True))
