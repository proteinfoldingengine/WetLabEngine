"""Exact checks of the occupied-support diagnostic for the inherited R27 writer."""
import contextlib,io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from native_link import W,H,Q,I,kron,tok,check_zero,A,B,S,U,R,original
def link(r):
    return s.Matrix.vstack(*[s.Matrix.hstack(*[Q*kron(tok(W*r[i*3:i*3+3,j*3:j*3+3]*W.H),I)*W for j in range(3)]) for i in range(3)])
def proj(m):
    v=m.reshape(9,1)
    return v*v.H
p,q,r=[sum(map(proj,block),s.zeros(9)) for block in [S,A,B]]
d,e,f=s.symbols('d e f',real=True)
state=d*p+e*q/3+f*r/5
Z=link(state)
T=(Z.H*Z).applyfunc(s.expand)
g=[s.factor((T*P).trace()/P.trace()) for P in [p,q,r]]
print(g)
check_zero(T-g[0]*p-g[1]*q-g[2]*r)
print(s.factor((state*T).trace()))
for G in g[1:]:
 print(s.factor(G.subs({d:d+f/5,e:e+3*f/5},simultaneous=True)))
P=original[:,0]*original[:,0].H/72
def probs(a,b):
    w=s.Matrix([8,s.sqrt(3)*a,s.sqrt(5)*b])/s.sqrt(72)
    def sq(z):return z.applyfunc(lambda t:s.expand(t*s.conjugate(t)))
    return sq(P*w)+sq((I-P)*w)
for a in [1,s.I]:
    for b in [s.I,-s.I]:
        v=probs(a,b)
        m=(state*T).trace().subs(dict(zip([d,e,f],v)))
        print(a,b,list(v),m,float(m))
c,h=s.symbols('c h',real=True)
def simplifyTrig(x):return s.rem(s.expand(x),h**2+c**2-1,h)
plus,minus=[probs(c+s.I*h,b).applyfunc(simplifyTrig) for b in [s.I,-s.I]]
print('diff', (plus-minus).T)
def ev(F,w):return simplifyTrig(F.subs(dict(zip([d,e,f],w))))
def gap(F):return s.factor(ev(F,plus)-ev(F,minus))
for G in [g[1],g[2],(state*T).trace()]:print('gap',gap(G))

# Polarization checks for arbitrary Hermitian logical input.
for i,x in enumerate(A+B):
    for j,y in enumerate(A+B):
        scale = 1 if max(i,j)<3 else R(3,5) if min(i,j)>=3 else 0
        check_zero(U[i].H*U[j]+U[j].H*U[i]-
                   R(49,1536)*(2*int(i==j)*I-scale*(x*y+y*x)))
print("All 64 ordered basis pairs checked.")
check_zero(p+q+r-s.eye(9))
for m in (p,q,r):
    check_zero(m*m-m)
    check_zero(sum((m[i::3,i::3] for i in range(3)),s.zeros(3))-m.trace()*I/3)
    check_zero(sum((m[i*3:i*3+3,i*3:i*3+3] for i in range(3)),s.zeros(3))-m.trace()*I/3)
u,v=d-f/5,e-3*f/5
check_zero([g[0],g[1]-49*(4*u**2-u*v+v**2)/27648,
            g[2]-49*(8*u**2-3*u*v+2*v**2)/46080,
            (state*T).trace()-e*g[1]-f*g[2]])
check_zero(plus-minus-h*s.Matrix([R(5,243),-R(55,5184),-R(155,15552)]))
poly=166930443*c**2+1582271616*c+447047732
check_zero([sum(plus)-1,sum(minus)-1,
            gap(g[1])-245*h*(5664*c+57271)/61917364224,
            gap(g[2])-49*h*(5080*c+48313)/8599633920,
            gap((state*T).trace())+49*h*poly/3851755393646592])
assert poly.subs(c,-1)<0<poly.subs(c,0)
print("PASS sector projectors, marginals, spectrum, arm gaps and score blind spot")
