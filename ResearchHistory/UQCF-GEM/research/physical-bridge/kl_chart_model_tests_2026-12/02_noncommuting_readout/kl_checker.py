"""Generic Knill-Laflamme erasure checker + controls.
KL for erasure of subsystem set S, code with orthonormal codewords {c_a}:
   P O_S P = c(O) P  for all O_S   <=>   R_ab := Tr_{S^c} |c_a><c_b| = delta_ab * R  (one common R).
Two independent implementations: (1) partial trace, (2) brute force over matrix units E_ij on S.
'Diagonal readout' = O_S diagonal in the computational (incidence) basis; 'non-commuting readout' = everything else."""
import numpy as np, itertools, json

def reduced_blocks(code, dims, S):
    n=len(dims); Sc=[k for k in range(n) if k not in S]
    dS=int(np.prod([dims[k] for k in S])) if S else 1
    T=[c.reshape(dims).transpose(list(S)+Sc).reshape(dS,-1) for c in code]
    return {(a,b): T[a]@T[b].conj().T for a in range(len(code)) for b in range(len(code))}  # = Tr_{S^c}|c_a><c_b|

def kl_partial_trace(code, dims, S, tol=1e-10):
    R=reduced_blocks(code,dims,S); R0=R[(0,0)]
    diag_dev=0.0; full_dev=0.0; tn=0.0
    for (a,b),M in R.items():
        D=M-(R0 if a==b else 0)
        diag_dev=max(diag_dev,float(np.abs(np.diag(D)).max()))
        full_dev=max(full_dev,float(np.abs(D).max()))
        tn=max(tn,float(np.linalg.svd(D,compute_uv=False).sum()))
    return dict(kl_holds=full_dev<tol, diagonal_readout_violation=diag_dev>tol,
                noncommuting_only=(full_dev>tol and diag_dev<=tol),
                max_entry_dev=round(full_dev,12), max_trace_norm_dev=round(tn,12))

def kl_matrix_units(code, dims, S, tol=1e-10):
    n=len(dims); P=sum(np.outer(c,c.conj()) for c in code); trP=np.trace(P).real
    worst=0.0; worst_diag=0.0
    dS=[dims[k] for k in S]
    for idx_i in itertools.product(*[range(d) for d in dS]):
        for idx_j in itertools.product(*[range(d) for d in dS]):
            ops=[]
            for k in range(n):
                if k in S:
                    t=S.index(k); E=np.zeros((dims[k],dims[k])); E[idx_i[t],idx_j[t]]=1; ops.append(E)
                else: ops.append(np.eye(dims[k]))
            O=ops[0]
            for o in ops[1:]: O=np.kron(O,o)
            M=P@O@P; c=np.trace(M)/trP; dev=float(np.abs(M-c*P).max())
            worst=max(worst,dev)
            if idx_i==idx_j: worst_diag=max(worst_diag,dev)
    return dict(kl_holds=worst<tol, max_dev_all_units=round(worst,12), max_dev_diagonal_units=round(worst_diag,12))

def ket(digits,d):
    v=np.zeros(d**len(digits)); v[int(''.join(map(str,digits)),d)]=1; return v

def controls():
    out={}
    codes={
     'coherent_xor_2qubit (should FAIL full KL, PASS diagonal)':([(ket([0,a],2)+ket([1,1-a],2))/np.sqrt(2) for a in (0,1)],[2,2]),
     'repetition_3bit (should FAIL both)':([ket([0,0,0],2),ket([1,1,1],2)],[2,2,2]),
     '[[4,2,2]] (should PASS all single erasures, FAIL some pairs)':(
        [(ket(a,2)+ket([1-x for x in a],2))/np.sqrt(2) for a in ([0,0,0,0],[0,0,1,1],[0,1,0,1],[0,1,1,0])],[2,2,2,2]),
     'CGL_qutrit_((2,3)) (should PASS single, FAIL pairs)':(
        [sum(ket([b,(a+b)%3,(2*a+b)%3],3) for b in range(3))/np.sqrt(3) for a in range(3)],[3,3,3]),
    }
    for name,(code,dims) in codes.items():
        n=len(dims); res={}
        for k in (1,2):
            rows=[]
            for S in itertools.combinations(range(n),k):
                pt=kl_partial_trace(code,dims,list(S)); mu=kl_matrix_units(code,dims,list(S))
                assert pt['kl_holds']==mu['kl_holds'], (name,S)
                rows.append(dict(S=list(S),**pt,mu_max_dev=mu['max_dev_all_units'],mu_max_dev_diag=mu['max_dev_diagonal_units']))
            res[f'erasures_size_{k}']=dict(total=len(rows),kl_fail=sum(not r['kl_holds'] for r in rows),
                 diag_readout_fail=sum(r['diagonal_readout_violation'] for r in rows),
                 noncommuting_only_fail=sum(r['noncommuting_only'] for r in rows),
                 max_entry_dev=max(r['max_entry_dev'] for r in rows),
                 max_matrix_unit_dev=max(r['mu_max_dev'] for r in rows),
                 partial_trace_and_matrix_unit_agree=True)
        out[name]=res
    return out

if __name__=='__main__':
    print(json.dumps(controls(),indent=1))
