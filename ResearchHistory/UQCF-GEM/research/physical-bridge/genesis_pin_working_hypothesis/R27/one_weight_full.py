import sympy as S
s,t=S.symbols('s t',real=True)
I=S.I
h=S.sqrt(18497)
a,b,r=S.sqrt(4770)/72,S.sqrt(3490)/72,S.Rational(62,72)
A=S.radsimp(72*12*(b*b+r*r-2*b*r*23/S.sqrt(530))).simplify()
B=S.radsimp(72*(a-b)**2*72/20).simplify()
target=[72-A-B,A,B]
print(target,flush=True)
P=[64,3,5]
G=S.Matrix([[72,62,69+3*I,59+3*I],[62,72,59+3*I,69+3*I],[69-3*I,59-3*I,72,62],[59-3*I,69-3*I,62,72]])
def phase(x):return (1+I*x)/(1-I*x)
z=[1,phase(s),phase(t),phase(s)+phase(t)-1]
def norm(y):return S.cancel(y*y.conjugate())
def num(y):return S.cancel(y,extension=h).as_numer_denom()[0]
for l,w in enumerate(P):
 H,K,L=[G[i,j]-w*S.conjugate(z[i])*z[j] for i,j in [(0,1),(0,2),(1,2)]]
 p=S.cancel((72-w)**3-(72-w)*(norm(H)+norm(K)+norm(L))+H*L*K.conjugate()+S.conjugate(H*L)*K).as_numer_denom()[0]
 f=num(w*norm(z[3])-target[l])
 print(l,S.factor(p),flush=True)
 def resultant(g):
    return S.Poly(S.Poly(p,t,s,extension=h).resultant(S.Poly(g,t,s,extension=h)).as_expr(),s,extension=h)
 rf=resultant(f)
 other=[d for d in range(3) if d!=l]
 X,Y=[P[d] for d in other]
 U,V=[target[d] for d in other]
 def cross(i,j):
    m=G[i,j]-w*S.conjugate(z[i])*z[j]
    # exact cancellation
    return norm(m)-(X*U+Y*V if j==3 else X**2+Y**2)
 for k in range(3):
    i,j=[a for a in range(3) if a!=k]
    D,E,F=cross(i,j),cross(i,3),cross(j,3)
    q=num((2*X*Y)**2*2*U*V+2*D*E*F-2*X*Y*(E**2+F**2)-2*U*V*D**2)
    print(l,k,S.factor(rf.gcd(resultant(q)).as_expr()),flush=True)
