"""Use pinned archived helpers on the joint qutrit preparation."""
import sys
if not __debug__:
    raise SystemExit("Optimized Python refused")
import argparse, hashlib, importlib, itertools, json, platform, subprocess
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
SHA='33710b92f7d89e6bdc73c31d49f0fe50c6010c38'
CONTRACT='2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef'
TOL=2e-12
TAGS=['mixed','absorbed','absorbed_diag','loss','pass','pooled']
KINDS=['joint','R_dephased','C_dephased','product']
EXPECTED=[f'{i}/{j}' for i in TAGS for j in KINDS]+['loss/'+n for n in ['binary_shadow','phase_fixed','phase_carried']]
checks={}
def digest(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def gate(value,reason):
    if not value: raise ValueError(reason)
def near(key,x,y=0):
    d=float(np.linalg.norm(np.asarray(x)-np.asarray(y)))
    checks[key]=d
    gate(np.isfinite(d) and d<=TOL,f'{key}: {d}')
def load_archive(path,index):
    gate(hashlib.sha256(index.read_bytes()).hexdigest()=='5ce98496f81d7f6406a15dcf0d53b5cfd7da4f91cea72eb5f69ba95e6eb43c9d','index')
    d=json.loads(index.read_text())
    gate(d['source_sha']==SHA,'source')
    blobs={f['name']:f['git_blob'] for f in d['files']}
    names='record_dilation relative_commutant atomic_actualization subspace_holonomy primitive_systemhood predictive_consumer writer_gauge record_tradeoff'.split()
    def validate(n,b): gate(digest(b)==blobs[n+'.py'],'invalid source identity '+n)
    for n in names: validate(n,(path/(n+'.py')).read_bytes())
    try: validate(names[0],(path/(names[0]+'.py')).read_bytes()+b' ')
    except ValueError: pass
    else: raise ValueError('corruption accepted')
    sys.path.insert(0,str(path.resolve()))
    modules=[importlib.import_module(n) for n in names]
    for n,m in zip(names,modules):
        gate(Path(m.__file__).resolve()==(path/(n+'.py')).resolve(),'import path')
    return modules,{n:blobs[n+'.py'] for n in names}
def tr(x):
    z=np.trace(x)
    gate(abs(z.imag)<=TOL,'complex probability')
    return float(z.real)
def mat(x): return {'re':x.real.tolist(),'im':x.imag.tolist()}
def R(x): return np.trace(x.reshape(3,3,3,3),axis1=1,axis2=3)
def C(x): return np.trace(x.reshape(3,3,3,3),axis1=0,axis2=2)
def diagonal(x): return np.diag(np.diag(x))
def validate(rows):
    gate(sorted(r['id'] for r in rows)==sorted(EXPECTED),'case identity')
    for r in rows:
        v=r['table']
        gate(len(v)==4 and min(v)>=-TOL and abs(sum(v)-1)<=TOL,'bad joint probability')
        gate(abs(r['unconditional']-r['ignored'])<=TOL,'false unconditional response')
        if r['id']=='absorbed/joint':
            gate(abs(v[0]-46/243)<=TOL and abs(r['next'][0]-r['next'][1]-1/27)<=TOL,'wrong primary weight')
        if r['id']=='loss/binary_shadow':
            gate(abs(r['e']-1/3)<=TOL,'shadow misclassified')
        if r['id']=='loss/product':
            gate(abs(v[0]-4/9)<=TOL,'product substituted')
def rejected(rows):
    try: validate(rows)
    except ValueError: return True
    return False

def main(src,index,out):
    (rec,com,atomic,_,prim,pc,wg,trade),blobs=load_archive(src,index)
    I=np.eye(3,dtype=complex)
    kron=np.kron
    K=rec.coordinate_plane_instrument()
    V=rec.isometry_from_kraus(K)
    P=com.active_qutrit_projectors()[2]
    keep,A=atomic.minimal_face_path(P,1)
    near('projector_index',keep,pc.active_event_projectors()[2])
    near('projector_archive',keep,trade.qutrit_holonomy_records()[2])
    near('Fourier_first_column',A,np.outer(rec.fourier_matrix(3)[:,0],rec.fourier_matrix(3)[:,0].conj()))
    B=pc.full_qutrit_closure_amplitude()
    E=sum(kron(p,p) for p in rec.record_projectors(3))
    pairR=[kron(p,I) for p in rec.record_projectors(3)]
    pairC=[kron(I,p) for p in rec.record_projectors(3)]
    X=I/3
    H=pc.apply_channel(pc.qutrit_absorbing_channel_kraus(pc.closure_contraction()),X)
    near('absorbed',H,np.array([[79,0,0],[0,13,-8],[0,-8,16]])/108)
    L=atomic.apply_branch(A,X)
    T=atomic.apply_branch(keep,X)
    near('probabilities',[tr(L),tr(T)],[1/3,2/3])
    inputs=dict(zip(TAGS,[X,H,diagonal(H),L/tr(L),T/tr(T),L+T]))
    near('unselected',inputs['pooled'],X)
    near('V_isometry',V.conj().T@V,I)
    near('no_matching',E@V)
    binary=[A,keep]
    def seq(s,events): return prim.sequential_unnormalized(s,events)
    def cond(s,a=A): return [C(seq(s,[kron(p,I)])) for p in [a,I-a]]
    def wt(z): return tr(atomic.apply_branch(B,z))
    unit_ids=[]
    for i,j in itertools.product(range(3),repeat=2):
        z=np.outer(I[:,i],I[:,j])
        s=V@z@V.conj().T
        c,d=cond(s)
        key=f'unit/{i}{j}'
        unit_ids.append(key)
        near(key+'/A',c,2*z/3)
        near(key+'/other',d,(3*diagonal(z)-z)/6)
        near(key+'/ignored',c+d,C(s))
        near(key+'/channel',C(s),rec.instrument_channel(K,z))
    perms=[]
    for perm in itertools.permutations(range(3)):
        key='perm/'+''.join(map(str,perm))
        U=I[:,perm]
        near(key+'/V',kron(U,U)@V,V@U)
        near(key+'/A',U@A@U.conj().T,A)
        perms.append(key)
    rows=[]
    for tag,rho in inputs.items():
        s=atomic.apply_branch(V,rho)
        near(tag+'/archived_pointer',R(s),rec.pointer_state(K,rho))
        near(tag+'/archived_carrier',C(s),rec.instrument_channel(K,rho))
        states={'joint':s,'R_dephased':sum(seq(s,[p]) for p in pairR),
                'C_dephased':sum(seq(s,[p]) for p in pairC),'product':kron(R(s),C(s))}
        if tag=='loss':
            phases=[0,2*np.pi/3,4*np.pi/3]
            gauge=np.diag(np.exp(1j*np.array(phases)))
            shifted=rec.isometry_from_kraus(wg.phase_gauge(K,phases))
            states['binary_shadow']=2*kron(A,A)/3+kron(keep/2,keep/2)/3
            states['phase_fixed']=states['phase_carried']=atomic.apply_branch(shifted,rho)
            near('shadow_pointer',R(states['binary_shadow']),R(s))
            near('shadow_carrier',C(states['binary_shadow']),C(s))
        for kind,Z in states.items():
            name=tag+'/'+kind
            ar=gauge@A@gauge.conj().T if kind=='phase_carried' else A
            gate(np.linalg.eigvalsh(Z).min()>=-TOL,'positivity')
            near(name+'/trace',tr(Z),1)
            c,d=cond(Z,ar)
            table=[tr(seq(Z,[kron(p,I),kron(I,q)])) for p in [ar,I-ar] for q in binary]
            near(name+'/joint_read',table,[tr(A@c),tr(keep@c),tr(A@d),tr(keep@d)])
            near(name+'/carrier_unchanged',c+d,C(Z))
            near(name+'/archived_pinch',C(trade.pinch(kron(ar,I),Z)),C(Z))
            near(name+'/consumer',pc.event_readings(C(Z))[2],table[1]+table[3])
            probs=[tr(c),tr(d)]
            w=[wt(t)/p if p>TOL else None for t,p in zip((c,d),probs)]
            unconditional=wt(C(Z))
            ignored=sum(wt(t) for t in (c,d))
            near(name+'/averaged',ignored,unconditional)
            near(name+'/weighted',sum(x*y for x,y in zip(probs,w) if y is not None),unconditional)
            obj=dict(id=name,e=tr(E@Z),table=table,next=w,unconditional=unconditional,
                ignored=ignored,branch_probabilities=probs,branch_matrices=[mat(c),mat(d)],
                R=mat(R(Z)),C=mat(C(Z)),state=mat(Z))
            if kind=='joint':
                x=tr(A@rho)
                near(name+'/prediction',table,[2*x/3,2*(1-x)/3,(1-x)/6,(1+x)/6])
                near(name+'/quiet',obj['e'])
                pt=Z.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
                minors={}
                for i,j in itertools.combinations(range(3),2):
                    val=float(np.linalg.det(pt[np.ix_([4*i,4*j],[4*i,4*j])]).real)
                    near(f'{name}/minor{i}{j}',val,-abs(rho[i,j])**2/4)
                    minors[f'{i}{j}']=val
                obj['minors']=minors
                if tag in ['mixed','absorbed','absorbed_diag','pooled']:
                    values=[]
                    for idx,m in enumerate([c/probs[0],d/probs[1],C(Z)]):
                        readings=pc.event_readings(m)
                        near(name+'/lift'+str(idx),pc.canonical_qutrit_lift(pc.active_block(m)),m)
                        computed=pc.next_success_weight_from_readings(readings)
                        near(name+'/predictive'+str(idx),computed,wt(m))
                        values.append(float(computed))
                    obj['from_archive_readings']=values
            rows.append(obj)
    validate(rows)
    byid={r['id']:r for r in rows}
    near('absorbed_conditional',byid['absorbed/joint']['next'],[533/3888,389/3888])
    near('absorbed_average',byid['absorbed/joint']['unconditional'],485/3888)
    near('phase_fixed',byid['loss/phase_fixed']['table'][0],0)
    near('phase_carried',byid['loss/phase_carried']['table'],byid['loss/joint']['table'])
    near('shadow',byid['loss/binary_shadow']['table'],byid['loss/joint']['table'])
    near('pooled_weight',np.array(byid['loss/joint']['table'])/3+2*np.array(byid['pass/joint']['table'])/3,byid['pooled/joint']['table'])
    def mutate(name,**kw):
        return [dict(r,**kw) if r['id']==name else r for r in rows]
    rejects=dict(corrupt_source=True,missing=rejected(rows[:-1]),duplicate=rejected(rows+[rows[0]]),
           substituted=rejected(mutate('loss/joint',id='other/joint')),
           wrong_value=rejected(mutate('absorbed/joint',table=[.25]*4)),
           shadow_equals_quiet=rejected(mutate('loss/binary_shadow',e=0)),
           product_equals_joint=rejected(mutate('loss/product',table=byid['loss/joint']['table'])),
           conditional_equals_unconditional=rejected(mutate('absorbed/joint',ignored=byid['absorbed/joint']['next'][0])))
    op=subprocess.run([sys.executable,'-O',str(Path(__file__).resolve())],capture_output=True,text=True)
    rejects['optimized']=op.returncode!=0 and 'Optimized Python refused' in op.stderr
    gate(all(rejects.values()),str(rejects))
    result=dict(status='PASS_SCOPED_JOINT',source=SHA,contract=CONTRACT,blobs=blobs,inputs={k:mat(x) for k,x in inputs.items()},
        python=platform.python_version(),numpy=np.__version__,rows=rows,linear_basis=unit_ids,permutations=perms,
        preparation_weights=[tr(L),tr(T)],checks=checks,maximum=max(checks.values()),rejects=rejects,
        selection='Composition, pointer access, phase alignment and calls supplied',initiation='NOT_DERIVED')
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(result['status'],len(rows),'rows',len(unit_ids),'matrix units',len(perms),'permutations. Maximum residual',result['maximum'])
    print('Rejecting controls',rejects)
    for row in rows:
        print(row['id'],row['e'],row['table'],row['next'],row['unconditional'])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source-dir',type=Path,default=ROOT.parent/'genesis_covariant_actualization')
    p.add_argument('--index',type=Path,default=ROOT.parent/'native_capacity_access_audit'/'source_cache_index.json')
    p.add_argument('--output',type=Path,default=ROOT/'joint.json')
    a=p.parse_args()
    main(a.source_dir,a.index,a.output)
