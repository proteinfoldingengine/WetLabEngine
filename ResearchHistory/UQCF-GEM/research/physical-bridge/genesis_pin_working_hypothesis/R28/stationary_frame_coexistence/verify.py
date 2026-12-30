"""Exact checks for the two intrinsic qubit frames. Python 3, SymPy 1.14."""
from itertools import permutations, product
import sympy as s

BASE = "e59528e7ec106cf155712c65f99b078adf8445ca"
Q,I,tr,block = s.Rational,s.I,s.trace,s.diag
X,Y,Z = s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)
E,F,O = s.eye(2),s.eye(4),s.zeros(4)
pauli = [X,Y,Z]
V = list(s.eye(3).columnspace()) + [s.Matrix([-2,-3,-6])/7]
pars = [(Q(1,2),Q(1,2)),(Q(3,4),Q(7,10)),(Q(3,4),Q(1,4)),(Q(4,5),Q(3,5))]
labels = tuple(range(4))
allpairs = tuple(product(labels,repeat=2))
perms = list(permutations(labels))

def check(ok,msg):
    if not ok: raise ValueError(msg)

def reject(fn,why):
    try: fn()
    except ValueError as e:
        check(str(e)==why,"unexpected rejection")
        return
    raise ValueError("failed to reject "+why)

def sig(v):
    return sum((u*g for u,g in zip(v,pauli)),s.zeros(2))

def eq(a,b):
    if isinstance(a,s.MatrixBase):
        return all(s.expand(t)==0 for t in a-b)
    return s.expand(a-b)==0

def spec(r):
    # The symmetric functions are exact even for repeated eigenvalues.
    return tuple(s.expand(t) for t in r.charpoly().all_coeffs())

def require_spec(r,ref):
    check(spec(r)==ref,"spectrum")

def frame_table(B,p,q):
    H = p*F if p==q else (B[0]**2+p*q*F)/(p+q)
    signs = [b*H.inv() for b in B]
    check(all(t.H==t and eq(t*t,F) for t in signs),"signs")
    even = [(signs[i]*signs[j]-signs[j]*signs[i])/(2*I)
            for i,j in ((1,2),(2,0),(0,1))]
    odd = [signs[0],signs[1],even[2]]
    check(all(eq(a[0]*a[1],I*a[2]) for a in (even,odd)),"frames")
    return even,odd

def moments(r,axes):
    return s.Matrix([tr(r*g).expand() for g in axes])

def validate(rows,expected,root):
    check(root==BASE,"source")
    check(len(rows)==16,"coverage")
    check(len({k for k,v in rows})==16,"duplicate")
    check(dict(rows)==expected,"substitution")

def test(p,q):
    S,d=(p+q)/2,(p-q)/2
    B=[block(p*sig(v),-q*sig(v)) for v in V]
    rhos=[(F+b)/4 for b in B]
    r0=spec(rhos[0])
    Q0=B[0]**2
    check(tr(Q0)==2*(p*p+q*q) and tr(Q0**2)==2*(p**4+q**4),"two powers")
    check(tr(Q0)**2>2*tr(Q0**2),"rank witness")
    check(tr(B[0]*B[1]*B[2])==2*I*(p**3-q**3),"orientation")
    check(7*B[3]+2*B[0]+3*B[1]+6*B[2]==O,"hub")
    for i,j in product(range(3),repeat=2):
        check(B[i]*B[j]+B[j]*B[i]==(2*Q0 if i==j else O),"Clifford")
    even,odd=frame_table(B,p,q)
    T=block(E,I*E)
    L=block(E,-E)
    for v,b,r in zip(V,B,rhos):
        require_spec(r,r0)
        check(r==F*r*F and eq(r,T*r*T.H) and (4*r-F)==b,"stationary")
        check(moments(r,even)==d*v and moments(r,odd)==block(S,S,d)*v,"marginals")
    A=[moments(r,even) for r in rhos]
    C=[moments(r,odd) for r in rhos]
    expected={(i,j):bool(d==0 or i==j) for i,j in allpairs}
    delta=(p-s.sqrt(p*p-2*d*d))/2
    check(eq((d-delta)**2+(S-delta)**2,S*S),"radius")
    if d:
        check(bool(0<delta<d) and bool(delta/2 < 3*d/14),"ordered gap")
    rows=[]
    for i,j in allpairs:
        a,b=A[i],C[j]
        if i==j or d==0:
            witness=rhos[j]
            require_spec(witness,r0)
            check(moments(witness,even)==a and moments(witness,odd)==b,"positive witness")
        if a[2]!=b[2]:
            check(abs(a[2]-b[2])/4>=3*d/14>delta/2,"shared Z")
            feasible=False
        elif i!=j and {i,j}=={0,1}:
            U,W=even[i],odd[j]
            check(U*W+W*U==O and U**2==W**2==F,"disk axes")
            feasible=bool(a[i]**2+b[j]**2<=S*S)
            G=(d-delta)*U+(S-delta)*W
            R=s.kronecker_product(X,pauli[i])
            check(eq(G*G,S*S*F) and eq(G*R,R*G) and eq(tr(G*R),0) and R*R==F,"boundary")
            opt=(F+G+d*R)/4
            require_spec(opt,r0)
            check(eq(opt.H,opt) and eq(tr(opt*L),0),"center")
            check((opt*L==L*opt)==(d==0),"sector coherence")
            check(eq(moments(opt,even),a-delta*V[i]) and
                  eq(moments(opt,odd),b-delta*V[j]),"attainment")
            loose=(F+d*U+S*W)/4
            check(eq((4*loose-F)**2,(d*d+S*S)*F) and d*d+S*S<1,"positive relaxation")
            check(moments(loose,even)==a and moments(loose,odd)==b,"relaxed witness")
            if d: reject(lambda:require_spec(loose,r0),"spectrum")
        else:
            feasible=True
        rows.append(((i,j),feasible))
    validate(rows,expected,BASE)
    fit=dict(rows)
    def count(order):
        return sum(all(fit[order[i],order[perm[i]]] for i in labels) for perm in perms)
    check(all(count(order)==(1 if d else 24) for order in perms),"relabeling")
    print("p=%s q=%s compatible pairs=%d/16 bijections=%d/24 gap=%s"%
          (p,q,sum(fit.values()),count(labels),s.simplify(delta/2)))
    return rows,expected

for p,q in pars:
    rows,expected=test(p,q)
reject(lambda:validate(rows[:-1],expected,BASE),"coverage")
reject(lambda:validate(rows[:-1]+rows[:1],expected,BASE),"duplicate")
reject(lambda:validate([(rows[0][0],False)]+rows[1:],expected,BASE),"substitution")
reject(lambda:validate(rows,expected,"bad"),"source")
print("Missing, duplicate, substituted, wrong source and crossed spectrum controls PASS")

# Sharpness of the trace-word length. Keep labels and dimension fixed.
p=Q(1,2)
def quartet(left,right):
    leaves=[p*block(sig(a),-sig(b)) for a,b in zip(left,right)]
    return leaves+[-(2*leaves[0]+3*leaves[1]+6*leaves[2])/7]
model=quartet(V[:3],V[:3])
alt=quartet([s.Matrix([2,2,-1])/3,V[1],V[2]],
            [s.Matrix([2,-2,1])/3,V[1],V[2]])
def moment(B,indices):
    M=F
    for j in indices: M=M*B[j]
    return tr(M).expand()
for a,b in zip(model,alt):
    require_spec((F+b)/4,spec((F+a)/4))
for n in range(1,5):
    diff=sum(moment(model,w)!=moment(alt,w) for w in product(labels,repeat=n))
    check((diff==0)==(n<4),"word threshold")
    print("length",n,"different traces",diff,"of",4**n)
def defect(B):
    return tr((B[0]*B[1]+B[1]*B[0])**2).expand()
check(defect(model)==0 and defect(alt)==64*p**4/9,"fourth obstruction")
print("Squared anticommutator trace",defect(model),"vs",defect(alt))
