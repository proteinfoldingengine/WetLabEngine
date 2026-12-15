"""Run OPENBLAS_NUM_THREADS=1 python redistribution.py beside relational.py."""
import contextlib,io,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import relational as r
p=r.p
F=r.write(p.unit(r.z+r.x))@r.axes(0,1,2)
Y=r.act(F,r.M);Y/=p.tr(Y)
# Token operator-unit basis, row-major order, then B and C.
basis=np.column_stack([p.op(p.ket(a,b)) for a in r.I for b in r.I])
W=np.kron(basis,r.I)
U=W.conj().T@(p.J-2*r.G[1])@W
Y=r.act(np.kron(W.conj().T,r.I),Y)
T=np.kron(U,r.I)
def split(y):
    y=y.reshape(9,9,9,9)
    return np.einsum('aibi->ab',y),np.einsum('aiaj->ij',y)
def entropy(y):
    v=np.linalg.eigvalsh(y)
    v=v[v>1e-13]
    return -np.dot(v,np.log2(v))
def diag(y):return np.diag(np.diag(y))
def coh(y):return entropy(diag(y))-entropy(y)
def neg(y):
    v=np.linalg.eigvalsh(y.reshape(9,9,9,9).transpose(2,1,0,3).reshape(81,81))
    return -v[v<0].sum()
def audit(y):
    a,b=split(y)
    return np.array([entropy(y),coh(y),coh(a),coh(b),coh(y)-coh(a)-coh(b),neg(y),b[0,0].real+b[1,1].real+b[2,2].real])
check=r.check
P=np.eye(27);P[[5,21]]=P[[21,5]]
check(U,P)
check(T@T,np.eye(81))
check(T@np.kron(W.conj().T@r.V,r.I),np.kron(W.conj().T@r.V,r.I))
print('S total, C total, C token, C pointer+old, C residual, negativity, p_z')
for name,y in [('original',Y),('token dephased',Y*np.kron(np.eye(9),np.ones((9,9)))),('diagonal',diag(Y)),('independent',np.kron(r.tr_old(Y),r.tr_pair(Y)))]:
    out=r.act(T,y)
    check(r.act(T,out),y)
    check(np.linalg.eigvalsh(out),np.linalg.eigvalsh(y))
    check(audit(out)[:2],audit(y)[:2])
    check(audit(out)[-1]-audit(y)[-1],2/33)
    print(name,audit(y),audit(out))
D=r.act(np.kron(W.conj().T,r.I),r.R)
check(r.act(D,Y),r.act(T,Y))
check(D.real,np.round(D.real))
check(D.imag,0)
check(D@D,np.eye(81))
print('D comparison, gain, final negativity')
for name,y in [('original',Y),('diagonal',diag(Y)),('independent',np.kron(r.tr_old(Y),r.tr_pair(Y))),('diagonal independent',diag(np.kron(r.tr_old(Y),r.tr_pair(Y))))]:
    out=r.act(D,y)
    gain=audit(out)[-1]-audit(y)[-1]
    print(name,gain,neg(out))
    check(gain,2/33 if 'independent' not in name else 16/363)
    check(coh(y),coh(out))
    check(r.act(D,out),y)
# The shifted entry (T=7, B=z,C=z) and surviving (T=3, B=u,C=z).
# After token transpose their cross term connects (3,z,z) to (7,u,z).
out=r.act(T,Y)
pt=out.reshape(9,9,9,9).transpose(2,1,0,3).reshape(81,81)
minor=pt[np.ix_([27,69],[27,69])]
print('partial transpose minor',minor)
check(minor[1,1],0)
check(abs(minor[0,1]),2/33)
check(np.linalg.det(minor),-4/1089)
# Dephase both groups separately and together to test local sources.
for keepT in [True,False]:
    for keepBC in [True,False]:
        a,b=split(Y)
        test=np.kron(a if keepT else diag(a),b if keepBC else diag(b))
        out=r.act(T,test)
        check(audit(out)[-1]-audit(test)[-1],2/33)
        print('retain T, BC coherence',keepT,keepBC,'negativity',neg(out))
        if keepT or keepBC:assert neg(out)>1e-4
        else:check(neg(out),0)
print('PASS incl imported checks',len(r.err),'largest residual',max(r.err))
for phase in np.linspace(0,2*np.pi,41):
    for reflection in (T,D):
        pulse=np.eye(81)+(np.exp(-1j*phase)-1)*(np.eye(81)-reflection)/2
        v=r.act(pulse,Y)
        m=v.reshape(9,9,9,9).transpose(2,1,0,3).reshape(81,81)[np.ix_([27,69],[27,69])]
        check(np.linalg.det(m),-4/1089*np.sin(phase/2)**2)
        check(r.act(pulse.conj().T,v),Y)
print('including phase checks',len(r.err),'largest residual',max(r.err))
