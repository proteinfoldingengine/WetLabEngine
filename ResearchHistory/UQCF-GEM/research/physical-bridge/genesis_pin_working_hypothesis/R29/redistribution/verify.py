"""R29 Supplement F. Exact checks with SymPy 1.14.0 and Python 3.12.
No access to archive files. Run with assertions enabled."""
import sympy as S
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")
Q,rt = S.Rational,S.sqrt
I = S.eye(3)
def zero(v): assert S.simplify(v)==0, v
def equal(X,Y):
    for v in X-Y: zero(v)
def pp(v): return v*v.T
def decimal(v): return f"{float(v):.10f}"
def rates(M): return 1-rt(1-1/M)
# Section 119. The vector orthogonal to the row stack depends on its order.
T_zxu=S.Matrix([[-Q(1,2),-Q(1,3)],[1/rt(2),0],[0,1/rt(3)]])
chi_zxu=S.Matrix([rt(6),rt(3),rt(2)])/rt(11)
perm=I[[1,2,0],:]
chi_xuz=perm*chi_zxu
assert S.simplify((T_zxu.T*chi_xuz).norm()**2)>0
for T,chi in [(T_zxu,chi_zxu),(perm*T_zxu,chi_xuz)]:
    equal(T.T*chi,S.zeros(2,1))
    equal(T*(T.T*T).inv()*T.T,I-pp(chi))
print("section 119 checked z,x,u and x,u,z permutations")
# Joint raw vs matched dephased cross term. Derive the three reductions.
h = 1/rt(24)
b = 7*h/3
c = rt(3)/7 # absolute value
def amp(d,i,j,p):
    return b*int(i==j and p==d)+h*int(i==d and j==p)
def reduced(a,b,keep):
    out = S.zeros(3)
    for x in product(range(3),repeat=3):
        for k in range(3):
            y = list(x)
            y[keep]=k
            out[x[keep],k] += amp(a,*x)*amp(b,*y)
    return out
for d in (1,2):
    zero(S.trace(reduced(d,d,0))-1)
zero(S.trace(reduced(1,2,0)))
for j,r in enumerate([Q(23,72),Q(7,36),Q(7,8)]):
    mat = I[:,1]*I[:,2].T
    equal(reduced(1,2,j),r*(mat.T if j==1 else mat))
    print("local",j,"before / after / gain",*[decimal(v) for v in [r*c/rt(3),r*c,r*c*(1-1/rt(3))]])
print("whole / multiplier",decimal(c),decimal(rt(3)))
# Original rotations, input rays and projectors. Use z,x,u order.
z=I[:,0]
a,t=1/rt(2),1/rt(3)
R=[S.Matrix([[a,a,0],[-a,a,0],[0,0,1]]),
   S.Matrix([[t,t,t],[-t,(1+t)/2,(t-1)/2],[-t,(t-1)/2,(1+t)/2]]),I]
v=[z,S.Matrix([a,a,0]),S.Matrix([t,t,t])]
# Check the actual local cross terms before U, after U and after correction.
# Dictionary keys are the two token coordinates followed by the pointer.
def state(d,stage):
    y = v[2] if d==1 else z
    out={}
    for key in product(range(3),repeat=3):
        i,j,p=key
        coeff=amp(d,i,j,p)
        if not coeff: continue
        vec=y if stage==0 else R[p]*y
        if stage==2 and i!=j: vec=R[i]*R[j].T*vec
        if stage==2: equal(vec,z)
        out[key]=coeff*vec
    zero(sum(x.dot(x) for x in out.values())-1)
    return out
def marginal(A,B,keep):
    mat=S.zeros(3)
    for k,x in A.items():
        for l,y in B.items():
            if all(k[j]==l[j] for j in range(3) if j!=keep):
                mat[k[keep],l[keep]]+=y.dot(x)
    return mat
for stage in range(3):
    A,C=state(1,stage),state(2,stage)
    assert not set(A).intersection(C)
    for j in range(3):
        mult=1 if stage==2 or (stage==1 and j==2) else 1/rt(3)
        equal(marginal(A,C,j),mult*reduced(1,2,j))
print("all three stages of the original correction verified")
qs=list(map(pp,v))
w=S.Symbol('w',positive=True)
rho=[]
for d,n in [(1,v[2]),(2,z)]:
    equal(R[d]*n,z)
    rho.append(sum(((1-2*w if k==d else w)*pp(G*n) for k,G in enumerate(R)),S.zeros(3)))
M=[]
for i,D in enumerate(rho):
    D=D.applyfunc(S.simplify)
    zero(S.det(D)-(1-2*w)*w**2/[9,6][i])
    inv=D.inv().applyfunc(S.factor)
    M.append([S.factor((u.T*D*u)[0]*(u.T*inv*u)[0]) for u in v])
for m,e in zip(M[0],[(1-w)/(1-2*w),(3-5*w)/(2*w*(1-2*w)),1/(3*w)+(6+2*rt(2))/9]): zero(m-e)
for m,e in zip(M[1],[(1-7*w/6)/(1-2*w),1/(2*w),(3-5*w)*(3-2*w)/(27*w*(1-2*w))]): zero(m-e)
zero(M[0][2]-M[1][2]-(21+6*rt(2)-(46+12*rt(2))*w)/(27*(1-2*w)))
zero(M[0][1]-M[0][0]-(3-w)/(2*w))
zero(M[0][1]-M[0][2]-(7/(6*w)+1/(2*(1-2*w))-(6+2*rt(2))/9))
zero(S.diff(M[0][1],w)-(-10*w*w+12*w-3)/(2*w**2*(1-2*w)**2))
y=w/(1-w)
zero(M[0][2]-(1/(3*y)+1+2*rt(2)/9))
peak=(6-rt(6))/10
zero(M[0][1].subs(w,peak)-(Q(7,2)+rt(6)))
print("Q1 maximum w / success",decimal(peak),decimal(rates(Q(7,2)+rt(6))))
def score(q):
    assert 0<q<=Q(3,8)
    ans=[]
    for j in range(3):
        x,u=[row[j].subs(w,q) for row in M]
        assert x>=u>=1
        ans.append(rates(x))
    return ans
# Verify finite sign words by exact rational recurrence.
f,g=1,1
W=[]
for k in range(7):
    W.append(Q(g*g,24))
    assert 8*f*f+g*g==9
    f=-f
    a=-2*(8*f+g)*Q(1,9)
    f,g=f+a,g+a
assert W[0]==Q(1,24) and W[1]==Q(529,1944) and W[4]==Q(2666689,1033121304)
s0=score(W[0])
sq=score(Q(49,1944))
assert sq[0]>s0[0] and all(sq[i]<s0[i] for i in (1,2))
assert all(score(W[6])[i]>score(W[2])[i] for i in [0,1]) and score(W[6])[2]<score(W[2])[2]
mix=[(x+3*u)/4 for x,u in zip(score(W[1]),score(W[4]))]
for name,A in [('stock',s0),('quarter',sq),('flagged mean',mix)]:
    print(name,*map(decimal,A))
# Certify strict mean improvement by exact rational bounds on each square root.
def bracket(m):
    # The floating seed only selects the rational interval. Check it by squaring.
    lo=Q(int(float(m)*10**7),10**7); hi=lo+Q(1,10**7)
    assert 0<lo<hi<1
    assert S.simplify((1-lo)**2-(1-m)**2)>0
    assert S.simplify((1-hi)**2-(1-m)**2)<0
    return lo,hi
for j in range(3):
    assert (bracket(score(W[1])[j])[0]+3*bracket(score(W[4])[j])[0])/4>bracket(s0[j])[1]
# One instrument, distinct flags. Congruence and Sylvester's criterion.
for i,D in enumerate(rho):
    D=D.subs(w,W[0])
    B=sum((q*D*q+(I-q)*D*(I-q) for q in qs),S.zeros(3))
    minors=[S.factor((D-B/90)[:j,:j].det()) for j in [1,2,3]]
    assert all(m>0 for m in minors)
    # Tight upper and lower bounds on Grok's equal-rate threshold.
    # Both B and D are positive definite. All rates beyond hi fail.
    for mat in (D,B):
        assert all(S.factor(mat[:j,:j].det())>0 for j in (1,2,3))
    lo=[Q(11940675905,10**12),Q(39172425785,10**12)][i]
    hi=lo+Q(1,10**12)
    assert all(S.factor((D-lo*B)[:j,:j].det())>0 for j in (1,2,3))
    assert S.factor((D-hi*B).det())<0
    print("equal-rate threshold, sector",i,"strictly between",lo,hi)
    print("positive minors",i,*minors)
excess=sum(2*m.subs(w,W[0])-1 for m in M[0])-90
zero(excess-4*rt(2)/9+Q(16,33))
assert excess>0
print("scheduling ceiling / feasible flags",decimal(1/sum(1/s for s in s0)),decimal(Q(1,90)))
# Independent exact replay of the displayed near-perfect word.
f,g=S.Integer(1),S.Integer(1)
for j,digit in enumerate('2123113212'):
    a=S.I**int(digit)
    if j%2==0: f=f*a
    else:
        change=(a-1)*(8*f+g)/9
        f,g=map(S.expand,(f+change,g+change))
assert g==-7*S.I/59049 and f==(3483+62534*S.I)/59049
q=abs(g)**2/24
zero(8*q/3-Q(49,31381059609))
gx=1-q*(2-rt(Q(2,3))-1/rt(3))
gu=1-q*(2-1/rt(2)-1/rt(3))
joint=(9*gx**2+5*gu**2)/14
assert joint<1
print("joint score",joint.evalf(22))
print("PASS")
