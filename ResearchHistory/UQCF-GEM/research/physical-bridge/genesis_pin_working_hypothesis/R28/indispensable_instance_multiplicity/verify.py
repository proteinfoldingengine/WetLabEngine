"""Exact replay with Python 3 and SymPy 1.14.0. No network or files."""
from itertools import permutations, product
import sympy as s

I, Q, tr, block, kron = s.I, s.Rational, s.trace, s.diag, s.kronecker_product
BASE = "45117a362bcd921883a84210dd37756330bb22c3"
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -I], [I, 0]])
Z = s.diag(1, -1)
E, F = s.eye(2), s.eye(4)
O = s.zeros(4)
sigma = X, Y, Z
parameters = [(Q(1,2),Q(1,2)), (Q(3,4),Q(7,10)), (Q(3,4),Q(1,4))]

def check(test, reason):
    if not test:
        raise ValueError(reason)

def reject(fn, message):
    try:
        fn()
    except ValueError as e:
        check(str(e)==message, "wrong failure")
    else:
        raise ValueError("accepted "+message)

def rank(ms):
    return s.Matrix.hstack(*(m.reshape(m.rows*m.cols,1) for m in ms)).rank()

def algebra(gs):
    # Add independent right products until the span is closed.
    basis = [s.eye(gs[0].rows)]
    for w in basis:
        for g in gs:
            h = w*g
            if rank(basis+[h])>len(basis):
                basis.append(h)
    return basis

def jordan(a,b):
    return ((a*b+b*a)/2).expand()

def frame(a,b):
    return ((a*b-b*a)/(2*I)).expand()

def corr(state,a,b):
    return tr(state*jordan(a,b)).expand()

def ordered(records, root):
    check(root==BASE, "source")
    check(len(records)==4, "coverage")
    check(rank(records)==3, "span")
    table = [[tr(u*v).expand() for u in records] for v in records]
    zeroes = [row.count(0) for row in table]
    check(sorted(zeroes)==[0,2,2,2], "graph")
    hub = zeroes.index(0)
    leaves = sorted((i for i in range(4) if i!=hub),key=lambda i:-table[hub][i])
    den = table[hub][hub]
    check([table[hub][i]/den for i in leaves]==[Q(-2,7),Q(-3,7),Q(-6,7)],"angles")
    return [records[i] for i in leaves+[hub]]

def weights(state, projs):
    return [tr(state*p) for p in projs]

for p,q in parameters:
    ds = [block(p*T,-q*T) for T in sigma]
    ds.append(-(2*ds[0]+3*ds[1]+6*ds[2])/7)
    states = [(F+D)/4 for D in ds]
    for perm in permutations(ds):
        check(ordered(list(perm),BASE)==ds, "relabel")
    # Positive square root of D^2 by interpolation on its actual spectrum.
    H = p*F if p==q else (ds[0]**2+p*q*F)/(p+q)
    signs = [(D*H.inv()).expand() for D in ds]
    check(all(S**2==F and S.H==S for S in signs),"signs")
    A,B,C,_ = signs
    x,y,z = frame(B,C),frame(C,A),frame(A,B)
    check([x,y,z]==[block(T,T) for T in sigma],"even frame")
    check(jordan(A,z)==O and jordan(A,y)==O,"transverse")
    L = jordan(A,x)
    check(L**2==F and L==A*x,"central sign")
    check(all(L*T==T*L for T in signs),"centrality")
    projs = [(F+L)/2,(F-L)/2]
    for D,rho,S in zip(ds,states,signs):
        check(weights(rho,projs)==[Q(1,2)]*2,"sector weights")
        check([corr(rho,T,A) for T in (x,y)]==[0,0],"pair")
        check((p*projs[0]+q*projs[1])*S==D and F*rho*F==rho,"reconstruction")
    check(signs[3]==-(2*A+3*B+6*C)/7 and [L*T for T in (x,y,z)]==signs[:3],"all signs")
    expect = lambda axes: [tr(states[2]*u) for u in axes]
    check(expect([x,y,z])==expect([A,B,z])==[0,0,(p-q)/2],"same z restriction")
    left,right = algebra([x,y]),algebra([A,z])
    sizes = [len(left),len(right),len(algebra([x,y,A])),len(left)+len(right)-rank(left+right)]
    check(sizes==[4,4,8,2],"algebra sizes")
    check(len(algebra(ds))==8,"whole algebra")
    print("p=%s q=%s: 24 relabelings, 4 states rebuilt, sectors (1/2,1/2), dimensions"% (p,q),sizes)

# Vary the spectrum in the multiplicity space in qubit-first order.
phases = [1,-1,I,-I]+[(3*i+4*j*I)/5 for i,j in product([1,-1],repeat=2)]
def phase_matrix(a,b):
    W = block(a,b)
    check((W.H*W).expand()==E,"phase")
    return s.Matrix.vstack(s.Matrix.hstack(s.zeros(2),W.H),
                           s.Matrix.hstack(W,s.zeros(2)))
def norm2(z):
    return (z*s.conjugate(z)).expand()

xx,yy,zz = [kron(v,E) for v in sigma]
total=boundary=0
for a,b in product(phases,repeat=2):
    A = phase_matrix(a,b)
    check(A.H==A and (A*A).expand()==F and jordan(A,zz)==O,"A")
    check(len(algebra([xx,yy,A]))==4*len({a,b}),"product closure")
    U,V = jordan(xx,A),jordan(yy,A)
    for j in range(9):
        t = Q(j,8)
        rho = kron(E/2,block(t,1-t))
        u = (tr(rho*U)+I*tr(rho*V)).expand()
        check(u==(t*a+(1-t)*b).expand(),"scalar prediction")
        r2 = norm2(u)
        mass = 1 if a==b else max(t,1-t)
        check((2*mass-1)**2<=r2<=1,"weight bound")
        check((r2==1)==(mass==1),"boundary")
        if b==-a:
            check((2*mass-1)**2==r2,"sharp weight")
        total+=1
        boundary+=int(r2==1)
print("Phase checks:",total,"boundary:",boundary,"interior:",total-boundary)
for T,uv in [(Y,[0,1]),(X,[1,0])]:
    check([corr(E/2,g,T) for g in (X,Y)]==uv,"deletion")
print("Single tests admit one qubit: (0,1) and (1,0).")

for p,q in parameters[1:]:
    scale,delta=(p+q)/2,(p-q)/2
    h,k,k0 = [kron(a,scale*E+delta*b) for a,b in [(X,Z),(Z,X),(Z,Z)]]
    def parts(h):
        abs_h = (h*h+p*q*F)/(p+q)
        return h*abs_h.inv(),(abs_h-scale*F)/delta
    S,U = parts(h)
    for g,size in [(k,16),(k0,8)]:
        T,V = parts(g)
        check(h.charpoly().all_coeffs()==g.charpoly().all_coeffs() and tr(h*g)==0,"match")
        check(jordan(S,T)==O and all(a*b==b*a for a in (S,T) for b in (U,V)),"signs")
        check((jordan(U,V)==O if size==16 else U==V),"magnitude")
        check(len(algebra([h,g]))==size and len(algebra([g]))==len(algebra([h]))==4,"sizes")
        check(len(algebra([S,T]))==4 and len(algebra([U,V]))==(4 if size==16 else 2),"factors")
    print("p=%s q=%s: generated dimensions 16 vs 8, single-record 4 abelian"%(p,q))

reject(lambda:phase_matrix(1,2),"phase")
reject(lambda:check(norm2(0)==1,"one sector"),"one sector")
reject(lambda:ordered(ds[:-1],BASE),"coverage")
reject(lambda:ordered([ds[0]]+ds[:3],BASE),"graph")
reject(lambda:ordered(ds[:3]+[-ds[3]],BASE),"angles")
reject(lambda:ordered(ds,"wrong"),"source")
print("6 rejection controls passed.")
