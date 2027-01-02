import hashlib,json,itertools
from pathlib import Path
import numpy as np
import coherent_records as old
p=old.prior; base=p.base; E=old.EVENTS; I=np.eye(16,dtype=complex)
def blob(f):
    b=Path(f).read_bytes()
    return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
assert blob(old.__file__)=='fdf5367b11729fc1e2bfccd8d8daa2a0c7209049'
hashes=old.verify_baseline()
def osvals(U):
    return np.linalg.svd(U.reshape(4,4,4,4).transpose(0,2,1,3).reshape(16,16),compute_uv=False)
def rho(v):return np.outer(v,v.conj())
def B_marg(R):return np.trace(R.reshape(4,4,4,4),axis1=0,axis2=2)
def A_marg(R):return np.trace(R.reshape(4,4,4,4),axis1=1,axis2=3)
def cdist(A,B):return base.distance(A,B)
P=[base.projector(0,a) for a in (0,1)]
Q=base.projector(3,0)
u=[p.instrument('B2',{'A1':a,'B1':0}) for a in (0,1)]
T=sum(P[a]@u[a] for a in (0,1))
vals=osvals(T); predicted=np.sqrt(8*(1+np.array([1,-1])*np.cos(1.2)))
assert np.max(abs(vals[:2]-predicted))<1e-12 and np.max(vals[2:])<1e-12
local={e:osvals(base.event_unitary(e)).tolist() for e in E}
assert all(v[1]<1e-12 for v in local.values())
pretime=osvals(base._pretime_unitary())
assert pretime[1]>.01
# B-side on original B1=0 sector, use A1=0 same matrix block for both instrument maps.
ub=[x[:2,:2] for x in u]
q=np.diag([1.,0.])
fx=[x.conj().T@q@x for x in ub]
d,V=np.linalg.eigh(fx[0]-fx[1]); b=V[:,-1]
assert abs(d[-1]-np.sin(1.2))<1e-12
root_checks=[]; actual=[]
for schedule in p.schedules():
    # B2 may precede A2 in an original legal schedule. Use all legal pre-B2 prefixes.
    pref=schedule[:schedule.index('B2')]
    W=I.copy()
    for e in pref:W=base.event_unitary(e)@W
    out=[]
    for a in (0,1):
        # supply a diagnostic root input, not inherited preparation.
        s=np.kron(np.eye(4)[:,2*a],np.r_[b,0,0])
        src=W.conj().T@s
        record=f'{a}000'
        k=old.branch_operator(pref,record)
        v=k@src
        assert np.linalg.norm(v-s)<1e-12
        stage=old.encoding(schedule)[len(pref)]
        Jv=np.zeros(256,complex)
        mask=sum(1<<(3-E.index(e)) for e in pref)
        for ix in range(16):Jv[(ix&mask)*16+ix]=v[ix]
        vv=stage['V']@src
        assert np.linalg.norm(vv-Jv)<1e-12
        kg=old.branch_operator(pref+('B2',),record)
        computed=np.linalg.norm(kg@src)**2
        post=T@v
        prob=np.real(np.vdot(post,Q@post))
        assert abs(computed-prob)<1e-12
        out.append((rho(v),rho(post),float(prob)))
    bbefore=cdist(B_marg(out[0][0]),B_marg(out[1][0]))
    bafter=cdist(B_marg(out[0][1]),B_marg(out[1][1]))
    gap=out[0][2]-out[1][2]
    assert bbefore<1e-12 and abs(gap-np.sin(1.2))<1e-12
    root_checks.append({'schedule':schedule,'prefix':pref,'input_B_distance':bbefore,'output_B_distance':bafter,'read_probabilities':[x[2] for x in out],'gap':gap})
    # inherited actual selected density fixture. Check only genuinely realized contexts, with identical A2/B1 labels.
    for a2,b1 in itertools.product(range(2),repeat=2):
        bf=[];af=[]
        for a in (0,1):
            rec=f'{a}{a2}{b1}0'
            k=old.branch_operator(pref,rec); R=k@base.initial_state()@k.conj().T; R/=np.trace(R)
            bf.append(B_marg(R))
            U=p.instrument('B2',{'A1':a,'B1':b1})
            af.append(float(np.trace(Q@U@R@U.conj().T).real))
        actual.append({'schedule':schedule,'prefix':pref,'a2':a2 if 'A2' in pref else None,'b1':b1,'actual_B_input_distance':cdist(*bf),'actual_prob_gap':abs(af[0]-af[1])})
# Same-source contractivity bound: on actual historical fixture, each pair has
# different conditional B input, yet the observed response difference exceeds
# its available B-side distinguishability. No common B-local CPTP channel can
# reproduce both actual conditional outputs and one common final read.
for row in actual:
    row['contractivity_excess']=row['actual_prob_gap']-row['actual_B_input_distance']
    row['minimax_read_error_lower_bound']=row['contractivity_excess']/2
assert all(row['contractivity_excess']>.08 for row in actual)
unique={(x['a2'],x['b1']):x for x in actual}
assert len(unique)==6
local_bound={'min_excess':min(x['contractivity_excess'] for x in unique.values()),
             'max_excess':max(x['contractivity_excess'] for x in unique.values()),
             'max_minimax_lower_bound':max(x['minimax_read_error_lower_bound'] for x in unique.values()),
             'unique_matched_actual_contexts':len(unique)}
# Entanglement witness, same valid carrier code and native controlled operator.
A=(np.eye(4)[:,0]+np.eye(4)[:,2])/np.sqrt(2)
B0=np.array([1,0,0,0],complex)
B=base.event_unitary('B2')[:4,:4].conj().T@B0
psi=T@np.kron(A,B)
s=np.linalg.svd(psi.reshape(4,4),compute_uv=False)
expected=np.sqrt((1+np.array([1,-1])*np.cos(1.2))/2)
assert np.max(abs(s[:2]-expected))<1e-12 and s[2]<1e-12
entropy=-sum(x*x*np.log2(x*x) for x in s if x>1e-12)
# Sharp read-law approximation using the average local instrument (not inherited execution).
Favg=(fx[0]+fx[1])/2
avg_errors=[float(np.linalg.norm(Favg-f,ord=2)) for f in fx]
assert np.max(abs(np.array(avg_errors)-np.sin(1.2)/2))<1e-12
print(json.dumps({'source_blobs':{'coherent_records.py':blob(old.__file__),**hashes},'numpy':np.__version__,'controlled_operator_schmidt_values':vals.tolist(),'predicted_nonzero_schmidt_values':predicted.tolist(),'local_event_operator_schmidt_values':local,'pretime_operator_schmidt_values':pretime.tolist(),'diagnostic_legal_prefixes':root_checks,'inherited_actual_fixture_context_comparisons':actual,'inherited_fixture_contractivity':local_bound,'native_read_minimax_lower_bound':float(np.sin(1.2)/2),'average_local_read_worst_errors':avg_errors,'entanglement_schmidt_values':s.tolist(),'entanglement_entropy_bits':float(entropy)},indent=2,sort_keys=True,allow_nan=False))
