import hashlib,itertools,json
from pathlib import Path
import numpy as np
import coherent_records as old
p=old.prior; base=p.base; D=16; E=old.EVENTS
I=np.eye(D,dtype=complex)
def J(done):
    mask=sum(1<<(3-E.index(e)) for e in done)
    out=np.zeros((256,16),complex)
    for s in range(16): out[(s&mask)*16+s,s]=1
    return out
def T(e,wrong=False,guess=False):
    out=np.zeros_like(I)
    for bits in itertools.product(range(2),repeat=len(p.READS[e])):
        reads=dict(zip(p.READS[e],bits))
        proj=I.copy()
        for k,b in reads.items(): proj=proj@base.projector(E.index(k),b)
        if e=='B2':
            if wrong: reads['A1']=1-reads['A1']
            if guess: reads['A1']=0
        out+=proj@p.instrument(e,reads)
    return out
assert hashlib.sha1(b'blob '+str(Path(old.__file__).stat().st_size).encode()+b'\0'+Path(old.__file__).read_bytes()).hexdigest()=='fdf5367b11729fc1e2bfccd8d8daa2a0c7209049'
hashes=old.verify_baseline()
audit=old.audit()
old.verify_result(audit)
rho=base.initial_state()
keys=['intertwiner','encoding','unitarity','prior_flag_commutation','branch_maps','probabilities','coherent_reembedding','wrong_match']
mx={k:0. for k in keys}
def record(k,value):mx[k]=max(mx[k],float(value))
n=0;m=0;edges=0;wrong_err=0.;guess_err=0.;marginal_gap=0.;coherence_gap=0.
for schedule in p.schedules():
    stages=old.encoding(schedule); bad=old.encoding(schedule,True)
    W=I.copy();Wwrong=I.copy();Wguess=I.copy();done=[]
    for idx,stage in enumerate(stages):
        if idx:
            e=schedule[idx-1]; u=T(e); edges+=1
            record('unitarity',np.linalg.norm(u.conj().T@u-I))
            for q in done:
                P=base.projector(E.index(q),0)
                record('prior_flag_commutation',np.linalg.norm(P@u-u@P))
            record('intertwiner',np.linalg.norm(old.event_gate(e)@J(done)-J(done+[e])@u))
            done.append(e);W=u@W;Wwrong=T(e,wrong=True)@Wwrong;Wguess=T(e,guess=True)@Wguess
        v=stage['V'];j=J(done);n+=1
        record('encoding',np.linalg.norm(v-j@W))
        record('wrong_match',np.linalg.norm(bad[idx]['V']-j@Wwrong))
        A=v@rho@v.conj().T; B=W@rho@W.conj().T
        record('coherent_reembedding',np.linalg.norm(A-j@B@j.conj().T))
        marginal=np.trace(A.reshape(16,16,16,16),axis1=0,axis2=2)
        marginal_gap=max(marginal_gap,base.distance(B,marginal))
        coherence_gap=max(coherence_gap,base.distance(marginal,j.conj().T@A@j))
        for rec in range(16):
            P=np.diag([int((s&sum(1<<(3-E.index(e)) for e in done))==rec) for s in range(D)]).astype(complex)
            k=P@W; vb=v[rec*D:(rec+1)*D]
            record('branch_maps',np.linalg.norm(k-vb))
            record('probabilities',abs(np.trace(P@B).real-np.trace(vb@rho@vb.conj().T).real))
            wrong_err=max(wrong_err,old.choi_difference(k,P@Wwrong))
            guess_err=max(guess_err,old.choi_difference(k,P@Wguess))
            m+=1
assert all(x<1e-11 for x in mx.values()),mx
assert wrong_err>.01 and guess_err>.01 and marginal_gap>.05
print(json.dumps({'source_blobs':{'coherent_records.py':'fdf5367b11729fc1e2bfccd8d8daa2a0c7209049',**hashes},'numpy':np.__version__,'original_audit_passed':True,'schedules':len(p.schedules()),'prefix_occurrences':n,'event_edges':edges,'branch_blocks':m,'max_residuals':mx,'max_wrong_controller_choi_gap':wrong_err,'max_constant_controller_choi_gap':guess_err,'max_original_system_marginal_vs_compressed_trace_distance':marginal_gap,'max_marginal_vs_decoded_joint_trace_distance':coherence_gap,'old_audit':audit},indent=2,sort_keys=True,allow_nan=False))
