"""R27 sector embedding elimination. Run without -O."""
import sympy as S
def cj(x):return x.conjugate()
s,t=S.symbols('s t', real=True)
I=S.I
def u(x):return (1+I*x)/(1-I*x)
def num(x):return S.cancel(x).as_numer_denom()[0]
A=62-64*u(s)
B=69+3*I-64*u(t)
C=59+3*I-64*u(t)/u(s)
norm=lambda a:S.cancel(a*cj(a))
D,E,F=map(norm,[A,B,C])
p=num(512-8*(D+E+F)+A*C*cj(B)+cj(A)*cj(C)*B)
# residual normalized longitude cos=(norm-34)/30
d,e,f=[(k-34)/30 for k in (D,E,F)]
q=num(1-d*d-e*e-f*f+2*d*e*f)
from mpmath import iv
iv.dps=40
def mid(x):return float(x.mid)
J=iv.mpc(0,1)
def cj(x):return iv.mpc(x.real,-x.imag)
def val(x):return iv.mpf(int(S.numer(x)))/int(S.denom(x))
def roots(v):
 R=S.resultant(p,q,v)
 return [iv.mpf([val(a).a,val(b).b]) for (a,b),m in S.intervals(R,eps=S.Rational(1,10**32))]
ss,tt=roots(t),roots(s)
print(len(ss),len(tt))
def phase(x):return iv.mpc((1-x*x)/(1+x**2),2*x/(1+x**2))
def xy(A):
 D=abs(A)**2
 k=D-16
 h=36*D-k*k
 if h<0:return []
 Z=iv.sqrt(h)
 return [(X,(A-3*X)/5) for X in [A*(k+sign*J*Z)/(6*D) for sign in (1,-1)]]
a=iv.sqrt(4770)/72
b=iv.sqrt(3490)/72
r=iv.mpf(62)/72
A0=(b*b+r*r-2*b*r*23/iv.sqrt(530))*12
B0=(a-b)**2*72/20
U=iv.sqrt((1-A0-B0)*64/72)
V=iv.sqrt(A0*3/72)
W=iv.sqrt(B0*5/72)
def exclude(rows):
 stack=[(-1,1,-1,1,0,i,j) for i in (-1,1) for j in (-1,1)]
 visits=0
 while stack:
  l,h,o,k,n,i,j=stack.pop()
  visits+=1
  X=i*V*phase(iv.mpf([l,h]));Y=j*W*phase(iv.mpf([o,k]))
  if any(0 not in abs(U+X*cj(x)+Y*cj(y))-target for (x,y),target in zip(rows,(b,a,r))):continue
  assert n<20
  for aa,bb in [(l,(l+h)/2),((l+h)/2,h)]:
   for cc,dd in [(o,(o+k)/2),((o+k)/2,k)]:
    stack.append((aa,bb,cc,dd,n+1,i,j))
 return visits
cnt=0
used=[]
for m in ss:
 if 0 not in m:
  # p / (-512) is quadratic in t with two distinct real roots.
  assert (30*m-30)**2-4*(847*m*m-30*m+640)*177*m*m>0

for m in ss:
 for n in tt:
  M,N=phase(m),phase(n)
  H=62-64*M;K=69+3*J-64*N;L=59+3*J-64*N/M
  if 0 not in (512-8*(abs(H)**2+abs(K)**2+abs(L)**2)+2*(H*L*cj(K)).real):continue
  if 0 in m:
   # q1 residual coordinates (1,-1), so q2 follows by two linear equations.
   X2,Y2=(K+L)/6,(K-L)/10
   center=(a+b)/2
   cosine=(center**2+V**2-U**2)/(2*center*V)
   for sign in (-1,1):
    x=V*(cosine+sign*J*iv.sqrt(1-cosine**2))
    diff=abs(cj(N)*(center-x)+cj(X2)*x+cj(Y2)*(b-a)/2)-r
    assert 0 not in diff
    print('special',mid(n),mid(diff))
   cnt+=1
   continue
  assert all(4<abs(g)**2 and abs(g)**2<64 for g in [H,K,L])
  for X,Y in xy(H):
   for Z,W2 in xy(K):
    if 0 not in abs(3*cj(X)*Z+5*cj(Y)*W2-L):continue
    cnt+=1
    used.append(mid(m))
    assert abs(Y+W2-1)**2*5/72 < iv.mpf('0.005') or abs(Y+W2-1)**2*5/72 > iv.mpf('0.1')
    print('regular' ,mid(m),mid(n),'full Gram B',mid(abs(Y+W2-1)**2*5/72))
    print('boxes',exclude([(1,1),(X/M,Y/M),(Z/N,W2/N)]))
assert cnt==6 and len(set(used))==4 and len(ss)==5
