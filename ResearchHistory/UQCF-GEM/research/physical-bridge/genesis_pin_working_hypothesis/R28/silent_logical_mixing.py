"""Exact algebra/support controls for SILENT_LOGICAL_MIXING. No RNG."""
import sympy as s
from itertools import product
q=s.Rational; I=s.I; eta=1/s.sqrt(3); k=3/(2*eta)
a,b=q(9,14),q(5,14); D=s.diag(a,b); Dh=s.diag(s.sqrt(a),s.sqrt(b))
target=4*eta**2*a*b; count=0
def eq(lhs,rhs):
    global count
    d=lhs-rhs
    assert (d.applyfunc(s.simplify)==s.zeros(*d.shape) if isinstance(d,s.MatrixBase) else s.simplify(d)==0),(lhs,rhs)
    count+=1
def yes(p):
    global count
    assert bool(p)
    count+=1
def norm(A):return s.simplify(s.trace(A.H*A))
def tr(A): return s.simplify(s.trace(A))
eq(k*k,q(27,4));eq(42*eta*k,63);eq((1-eta*k)**2,q(1,4))
eq(target,q(15,49));yes(22*a>24*b)
eq(a/3+a/11,q(3,11));yes(a/3+a/11<target)
eq(a/3+a/11+1/(441*a),q(1723,6237));yes(q(1723,6237)<target)
eq(21**2*eta**2,147);yes(q(1,22)<q(35,492))
eq(a/3+q(35,492)*2*a,q(351,1148));eq(target-q(351,1148),q(3,8036));yes(target>q(351,1148))
# Direct symbolic computation case 5: using complex scalar row dot products,
# eliminate Re(r1* s1)=kt and |r1|²=a−t.  Other exact case diagonals follow
# from the same expression under supported rows.
r,h,t,v=s.symbols('r h t v',real=True,nonnegative=True)
d=s.symbols('d',real=True)
# r=|r1|^2, h=|s1|^2, v=|s3x|^2, d=Re(r1* s1).
Wxx=22*(r+h+v)+42*eta*d
F=h+v+eta**2*r+2*eta*d+(1-eta*k)**2*t
eq(Wxx.subs({r:a-t,d:k*t}),22*a+41*t+22*(h+v))
eq(F.subs({r:a-t,d:k*t}),a/3+h+v+q(35,12)*t)
# Independent exact finite support enumeration.  r1 nonzero x/u;
# r2/s1/s3 each x/u/zero. This enumerates supports, not amplitudes.
cases={i:0 for i in ['cross-stock-reject','u-only','x-only','x-opposite','u-to-x','x-to-u']}
for j,l,m,n in product(('x','u'),('0','x','u'),('0','x','u'),('0','x','u')):
    if l!='0' and m!=j: cat='cross-stock-reject'
    elif l in ('0',j):
        if j=='u':cat='u-only'
        elif l=='0' and m=='u':cat='x-opposite'
        else:cat='x-only'
    elif j=='u':cat='u-to-x'
    else:cat='x-to-u'
    cases[cat]+=1
    if cat=='cross-stock-reject':yes(l!='0' and m!=j)
    elif cat=='u-only':yes(j=='u' and l in ('0','u'))
    elif cat=='x-only':yes(j=='x' and l in ('0','x') and m in ('0','x'))
    elif cat=='x-opposite':yes(j=='x' and l=='0' and m=='u')
    elif cat=='u-to-x':yes((j,l,m)==('u','x','u'))
    else:yes((j,l,m)==('x','u','x'))
eq(sum(cases.values()),54);print('Support pattern classes:',cases)
# Original [276] exact matrices I6 and M0, reconstruct weighted quartets and
# Gram; compare both faithful B_i and full K, null harmonics, sparse condition.
i6=s.eye(6); i3=s.eye(3); z,x,u=[i3[:,i] for i in range(3)]
K=2*eta*s.Matrix([[0,0],[1,0]]);sx=s.Matrix([[0,1],[1,0]])
B0=D-s.sqrt(3)*sx/7;B1=D-3*sx/7
gp=(1+I*s.sqrt(2))/s.sqrt(3); gm=s.conjugate(gp)
M0=i6[:,[4,1,0,5,2,3]]*s.diag(1,1,1,gp,gm,1)
def rows(M):return [s.Matrix.hstack(M[j,:3].T,M[j,3:].T) for j in range(6)]
def sm(A): return A.applyfunc(s.simplify)
def check(M,L,silent):
    R0,R,U,R3,V,S=rows(M)
    for B in (B0,B1):
        eq(tr(B*R0.H*R0),a);eq(tr(B*R.H*R),a);eq(tr(B*R3.H*R3),b);eq(tr(B*S.H*S),b)
        eq(tr(B*(R.H*S+S.H*R)),0);eq(tr(B*(U.H*U+V.H*V)),1)
        eq(tr(B*(U.H*V+V.H*U)),0)
    eq(sum([j.H*j for j in (R0,U,R3,V)],s.zeros(2))+22*(R.H*R+S.H*S)+21*eta*(R.H*S+S.H*R),24*s.eye(2))
    A=q(3,2)*R+eta*S;B=q(3,2)*S+eta*R
    eq(A.H*R0,s.zeros(2));eq(B.H*R3,s.zeros(2))
    W=sm(22*(R.H*R+S.H*S)+21*eta*(R.H*S+S.H*R))
    T=sm(Dh*(24*s.eye(2)-W)*Dh);eq(tr(T),2);yes(T.det()>=0)
    eq(L*L.H*R,R);eq(L*L.H*U,U)
    signed=sm((R+eta*S).H*U+V.H*(S+eta*R))
    if silent:
        eq(L*L.H*R0,R0);eq((L.H*A).rank(),1);yes(signed!=K)
        # M0 harmonic image is x, e2=u, third=z; both anchors sparse.
        Fm=s.Matrix.hstack(L[:,0],L[:,1],z)
        eq(Fm.H*Fm,i3)
        for mat in (Fm.H*R*Dh,Fm.H*S*Dh):
            for j in range(3):eq(s.simplify(mat[j,0]*mat[j,1]),0)
        rem=sm(T-Dh*(U.H*U+V.H*V)*Dh);eq(tr(rem),1);yes(rem.det()<=a*b)
    else:
        eq((L.H*A).rank(),2);eq(signed,K);yes(L*L.H*R0!=R0)
    eq(norm(R*Dh),a);eq(norm(S*Dh),b);eq(norm(U*Dh)+norm(V*Dh),1)
    # Direct complex common pointer rotation and logical relabeling.
    p=s.Matrix([[0,I,0],[1,0,0],[0,0,-1]])
    eq(p.H*p,i3);eq((p*L).H*(p*A),L.H*A)
    eq(sm((p*(R+eta*S)).H*(p*U)+(p*V).H*(p*(S+eta*R))),signed)
    eq(sm(((R+eta*S)*sx).H*(U*sx)+(V*sx).H*((S+eta*R)*sx)),sx*signed*sx)
check(i6,s.Matrix.hstack(x,u),False);check(M0,s.Matrix.hstack(x,u),True)
print('Inherited identity signed but rank two; M0 sparse silent but wrong signed K; exact Gram/mean and frame controls.')
print('F upper cap:',q(351,1148),'required:',target,'strict gap:',q(3,8036))
print('No actual full silent solution or universal exclusion established. Exact assertions:',count)
