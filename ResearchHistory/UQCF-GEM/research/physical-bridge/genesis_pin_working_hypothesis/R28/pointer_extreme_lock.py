"""Exact finite-QM controls for proposed [252]; no random or physical replay."""
import sympy as s
Q=s.Rational
N=0
def ck(x):
    global N
    assert bool(x)
    N+=1
def simp(M):return M.applyfunc(s.simplify)
def eq(A,B):return simp(A-B)==s.zeros(*A.shape)
I=s.eye(3); z,x,u=[I[:,i] for i in range(3)]
P=z*z.T
F=s.Matrix([[0,0,0],[0,Q(1,4),-Q(1,6)],[0,-Q(1,6),Q(5,9)]])
E=s.kronecker_product(P,F); fmax=(29+s.sqrt(265))/72
v=s.Matrix([5,-1,-1,0,0,0,0,0,0])/(3*s.sqrt(3))
B=s.eye(2)/2
def iso(p):
    cols=[]
    for k in range(2):
        y=s.zeros(9,1)
        for i in range(3):
            y+=s.sqrt(p[i])*s.kronecker_product(I[:,i],I[:,(i+k)%3])
        cols.append(y)
    return s.kronecker_product(v,s.Matrix.hstack(*cols))
def Wrot(W,U):return s.kronecker_product(s.eye(9),U,I)*W
def selected(W):
    K=simp(s.kronecker_product(v.H,s.eye(9))*W)
    return simp(K*B*K.H)
def ptr(M):
    return s.Matrix(3,3,lambda i,j:s.simplify(sum(M[3*i+k,3*j+k] for k in range(3))))
def label(W):return s.simplify(s.trace(P*ptr(selected(W))))
def J(W):return s.simplify(s.trace(s.kronecker_product(s.eye(9),E)*W*B*W.H))
def C(W):
    # Columns are vectorized Kraus operators for channel to R,O.
    return s.Matrix.hstack(*[s.Matrix([W[9*r+3*p+o,k] for r in range(9) for o in range(3) for k in range(2)]) for p in range(3)])
def channel(A,D):return eq(C(A)*C(A).H,C(D)*C(D).H)
def test(W,U):
    D=Wrot(W,U)
    ck(eq(W.H*W,s.eye(2)));ck(eq(D.H*D,s.eye(2)));ck(eq(U.H*U,I))
    ck(channel(W,D));ck(eq(ptr(selected(D)),U*ptr(selected(W))*U.H))
    return D
rot=s.Matrix([[Q(3,5),-Q(4,5),0],[Q(4,5),Q(3,5),0],[0,0,1]])
swap=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
block=s.Matrix([[1,0,0],[0,Q(3,5),-Q(4,5)],[0,Q(4,5),Q(3,5)]])
p=(Q(1,10),Q(3,10),Q(6,10)); W=iso(p)
ck(eq(ptr(selected(W)),s.diag(*p)));ck(label(W)==p[0])
D=test(W,block);ck(label(D)==p[0]);ck(J(D)==J(W))
ck(J(W)>0);ck(J(test(W,I))==J(W))
T=test(W,rot);err=s.simplify(label(T)-label(W))
gap=p[1]-p[0];sine=Q(4,5)
ck(err==gap*sine**2);ck(s.simplify(J(T)-J(W))!=0)
ck(bool(s.Abs(J(T)-J(W))<=fmax*sine))
print("positive minimum",p[0],"gap",gap,"matched J",J(W),J(D))
print("rotated scalar error",err,"angle sine",sine,"J",J(T),"bound",s.simplify(fmax*sine))
# Degenerate minimum: equal label does not imply commutation or J.
Wdeg=iso((Q(1,4),Q(1,4),Q(1,2)));Ddeg=test(Wdeg,swap)
ck(label(Wdeg)==label(Ddeg)==Q(1,4));ck(J(Wdeg)!=J(Ddeg))
print("degenerate equal scalar, unequal J",label(Wdeg),J(Wdeg),J(Ddeg))
# Interior eigenvalue: z reading preserved by averaging x/u, not by preserving z.
Ui=s.Matrix([[0,1/s.sqrt(2),1/s.sqrt(2)],[1,0,0],[0,1/s.sqrt(2),-1/s.sqrt(2)]])
Wi=iso((Q(1,3),Q(1,6),Q(1,2)));Di=test(Wi,Ui)
ck(label(Wi)==label(Di)==Q(1,3));ck(J(Wi)!=J(Di))
print("interior equal scalar, unequal J",label(Wi),J(Wi),J(Di))
# Relabel entire pointer basis and effect together.
SU=s.kronecker_product(s.eye(9),swap,I)
relabeled_E=s.kronecker_product(swap*P*swap.T,F)
ck(s.simplify(s.trace(s.kronecker_product(s.eye(9),relabeled_E)*SU*W*B*W.H*SU.H))==J(W))
# Silent E-kernel isometry with record output the selected ray.
silent=s.kronecker_product(v,s.Matrix.hstack(s.kronecker_product(x,x),s.kronecker_product(u,u)))
ck(eq(silent.H*silent,s.eye(2)));ck(J(silent)==0);ck(not channel(W,silent))
print("silent control J",J(silent))
# Original source at named z: P0 support x,u and Kz acts there as I/sqrt2.
Kz=(I+P)/s.sqrt(2)
for name,c,gap in [("original_raw",-Q(1,7),Q(1,2)-s.sqrt(2)/7),
                   ("altered_raw",-s.sqrt(3)/7,Q(3,14)),
                   ("transported",-s.sqrt(3)/7,Q(3,14))]:
    sig=s.Matrix([[0,0,0],[0,Q(9,14),c],[0,c,Q(5,14)]])
    sel=simp(Kz*sig*Kz.H)
    ck(s.trace(sel)==Q(1,2));ck(eq(2*sel,sig));ck(s.trace(P*sig)==0)
    vals=sorted(sig.eigenvals(),key=lambda a:float(a))
    ck(vals[0]==0 and s.simplify(vals[1]-gap)==0 and gap>0)
    print(name,"named z label 0, density 1/2, spectral gap",gap)
print("PASS",N,"exact assertions")
