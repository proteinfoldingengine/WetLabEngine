"""Run OPENBLAS_NUM_THREADS=1 python downstream.py with redistribution.py."""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import redistribution as m
r=m.r
Y,T=m.Y,m.T
Z=r.act(T,Y)
J=np.eye(81)
P=np.kron(np.diag([0,0,0,0,0,1,0,1,0]),np.eye(9))
S=J-2*P
def pinch(y):return P@y@P+(J-P)@y@(J-P)
def prod(y):return np.kron(*m.split(y))
def pointer(y):return r.p.red(r.tr_old(y))
z,x,u=r.I
p0,p1,p2=[r.I-r.p.pr(r.p.unit(v)) for v in [z,z+x,z+x+u]]
legs=[r.I-p0,(r.I-p1)@p0,(r.I-p2)@p1@p0,(r.I-p0)@p2@p1@p0,p0@p2@p1@p0]
def read(y):return np.array([r.p.tr(r.act(g,pointer(y))) for g in legs])
def contrast(y):return read(r.act(T@S,y))-read(r.act(T,y))
for name,y in [('before',Y),('after',Z),('pinched',pinch(Z)),('product',prod(Z)),('diagonal',m.diag(Z)),('dephase BC before',r.act(T,np.kron(m.split(Y)[0],m.diag(m.split(Y)[1]))))]:
    print(name,'distance',r.dist(y,r.act(S,y)),'response',contrast(y))
print(pointer(Y));print(read(Y),read(r.act(T@S,Z)))
print('rank', np.linalg.matrix_rank(Z),np.linalg.matrix_rank(pinch(Z)))
checks=[]
def ck(a,b):
    err=np.linalg.norm(np.asarray(a)-np.asarray(b))
    assert err<1e-11,err
    checks.append(err)
ck(P@Y,0)
ck(r.p.tr(P@Z),2/33)
ck(S@S,J)
ck(contrast(Y),0)
ck(contrast(pinch(Z)),0)
ck(contrast(m.diag(Z)),0)
ck(contrast(Z),np.array([0,0,0,4,-4])/165)
ck(contrast(prod(Z)),contrast(Z)*9/110)
ck(contrast(r.act(T,np.kron(m.split(Y)[0],m.diag(m.split(Y)[1])))),0)
for a,b in zip(m.split(Z),m.split(prod(Z))):ck(a,b)
ck(np.diag(Z),np.diag(pinch(Z)))
ck(pointer(Z),pointer(pinch(Z)))
ck(pinch(Z)*2-Z,r.act(S,Z))
for phase in np.linspace(0,2*np.pi,41):
    U=J+(np.exp(1j*phase)-1)*P
    ck(r.act(U,Y),Y)
    ck(r.act(U,pinch(Z)),pinch(Z))
    ck(read(r.act(T@U,Z))-read(Y),np.sin(phase/2)**2*contrast(Z))
    ck(r.dist(r.act(U,Z),Z),abs(np.sin(phase/2))*r.dist(r.act(S,Z),Z))
# Tightness of the factor two by a vector orthogonal to S range(Z).
other=S@Z@S
v=r.p.unit((J-other@np.linalg.pinv(other))@Z[:,0])
ck(r.p.expect(other,v),0)
assert r.p.expect(Z,v)>1e-4
ck(r.p.expect(Z,v),2*r.p.expect(pinch(Z),v))
print('saturating event',r.p.expect(Z,v),r.p.expect(pinch(Z),v))
print('PASS',len(checks),'max residual',max(checks))
