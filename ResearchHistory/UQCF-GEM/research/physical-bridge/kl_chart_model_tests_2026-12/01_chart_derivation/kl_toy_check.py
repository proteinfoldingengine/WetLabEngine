"""Knill-Laflamme erasure check on two textbook codes, and the diagonal (commuting) restriction.
KL for erasure of subsystem S: P (O_S (x) I) P = c(O) P for every operator O_S on S."""
import numpy as np, itertools, json
def kron(*a):
    r=np.array([[1.0+0j]])
    for x in a: r=np.kron(r,x)
    return r
def op_on(O,site,n,d):
    return kron(*[O if k==site else np.eye(d) for k in range(n)])
def basis_ops(d):
    for i,j in itertools.product(range(d),repeat=2):
        E=np.zeros((d,d),complex); E[i,j]=1; yield (i,j),E
def kl_report(code,n,d):
    P=sum(np.outer(v,v.conj()) for v in code)
    res={}
    for s in range(n):
        worst_all=0; worst_diag=0
        for (i,j),E in basis_ops(d):
            M=P@op_on(E,s,n,d)@P
            c=np.trace(M)/np.trace(P)
            dev=np.abs(M-c*P).max()
            worst_all=max(worst_all,dev)
            if i==j: worst_diag=max(worst_diag,dev)
        res[f'erase_site_{s}']=dict(KL_violation_all_ops=round(float(worst_all),12),
                                    KL_violation_diagonal_ops_only=round(float(worst_diag),12))
    return res
def ket(digits,d):
    v=np.zeros(d**len(digits),complex); v[int(''.join(map(str,digits)),d)]=1; return v
out={}
# 3-bit repetition code: classical bit survives erasure of any 2 bits, but no quantum protection
rep=[ket([0,0,0],2),ket([1,1,1],2)]
out['repetition_3bit']=kl_report(rep,3,2)
# Cleve-Gottesman-Lo ((2,3)) threshold scheme / [[3,1,2]]_3 qutrit code
cgl=[sum(ket([b,(a+b)%3,(2*a+b)%3],3) for b in range(3))/np.sqrt(3) for a in range(3)]
out['cgl_qutrit_3share']=kl_report(cgl,3,3)
# Coherent XOR code: codeword a = (|0,a>+|1,1-a>)/sqrt2 ; Z-marginals private, but X leaks
xq=[(ket([0,a],2)+ket([1,1-a],2))/np.sqrt(2) for a in (0,1)]
out['coherent_xor_2qubit']=kl_report(xq,2,2)
# classical XOR (Bernstein / one-time pad) as a diagonal code: codeword = uniform mixture, check marginals
def marg(words,S):
    from collections import Counter
    return Counter(tuple(w[i] for i in S) for w in words)
xor0=[(a,b,a^b) for a in (0,1) for b in (0,1) if a^b^ (a^b)==0]
m0=[(a,b,(a^b)^0) for a in (0,1) for b in (0,1)]; m1=[(a,b,(a^b)^1) for a in (0,1) for b in (0,1)]
out['xor_parity_secret']={f'S={S}':marg(m0,S)==marg(m1,S) for S in [(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]}
print(json.dumps(out,indent=1))
