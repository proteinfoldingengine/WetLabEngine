"""Exact controls for 2995, 2996 and 2992. Reuse the checked real calibrated matrices."""
import contextlib,io,json
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    import orientation47 as o

R=s.Rational
checks=0
def equal(x,y):
    global checks
    d=x-y
    zero=d.applyfunc(s.simplify).is_zero_matrix if isinstance(d,s.MatrixBase) else s.simplify(d)==0
    if not zero:raise AssertionError(d)
    checks+=1

# All these output statistics trace over the loss pointer. Its diagonal
# blocks evolve separately. No assumption about vanishing pointer coherence.
def simplify(a):return a.applyfunc(s.simplify)
def act(k,sigma):return simplify(k*sigma*k.H)
def total(collection):return sum(collection,s.zeros(3))
def live(branches):return total(branches[i] for i in (0,1,3,4))
def split(sigma):return [act(k,sigma) for k in o.legs]
W=s.zeros(5)
weights=0
c=R(0)
phase_diff=s.zeros(6,1)
p2=s.zeros(3,1)
for i in range(3):
    sl=slice(3*i,3*i+3)
    sigma0=simplify(o.rho[sl,sl]/o.rho.trace())
    U=o.cal[sl,sl]
    D=o.outer((o.x-o.u)/s.sqrt(2)) if i else s.zeros(3)
    C=s.eye(3)-D
    equal(D*sigma0,s.zeros(3))
    first=act(U,sigma0)
    sig=live(split(first))
    weights+=s.simplify((D*sig).trace())
    def unit(k):return simplify(U*(C+k*D))
    def effect(k,j):
        m=simplify(o.legs[j]*unit(k))
        return simplify(m.H*m)
    J=[simplify(effect(s.I,j)-effect(-s.I,j)) for j in range(5)]
    for j in range(3):equal(J[j],s.zeros(3))
    equal(J[3],-J[4])
    for j,left in enumerate(o.legs):
        for k,right in enumerate(o.legs):
            W[j,k]+=s.simplify((J[3]*left*first*right.H).trace())
    # Odd part at alpha = pi/2. Only the cross block has a sine.
    plus=split(act(unit(s.I),sig))
    minus=split(act(unit(-s.I),sig))
    diff=[simplify((a-b)/(2*s.I)) for a,b in zip(plus,minus)]
    goal=(o.x*o.u.T-o.u*o.x.T)/232
    for j,y in enumerate(diff):
        equal(y,goal if (i,j)==(2,4) else s.zeros(3))
    mid=s.I*live(diff)
    def read(op):
        res=split(act(op,mid))
        delayed=(effect(1,2)*live(res)).trace()
        return s.Matrix([v.trace() for v in res]+[delayed])
    phase_diff+=read(unit(s.I))-read(unit(-s.I))
    for index,k in enumerate([1,-1,s.I]):
        p2[index,0]+=s.simplify((effect(1,2)*live(split(act(unit(k),sig)))).trace())
equal(weights,R(7,348))
equal(phase_diff,s.Matrix([0,0,0,R(1,348),-R(1,348),-R(1,696)]))
equal(p2[0,0]+p2[1,0],2*p2[2,0])
W=simplify(W)
equal(W,W.H)
equal(W+W.T,s.zeros(5))
equal(W.rank(),2)
norm2=s.simplify(2*(W*W).trace())
equal(W*W*W,W*(norm2/4))
tv=s.sqrt(norm2)
equal(s.simplify((W[0,1]**2-W[0,4]**2)),0)
if abs(float(tv)-.015155101259649908)>1e-14:raise AssertionError(tv)
print(json.dumps(dict(exact_checks=checks,weight=str(weights),third_hit_zero_pi=[str(s.simplify(p2[k,0])) for k in [0,1]],
    immediate_sine_coefficients=list(map(str,phase_diff[:5])),delayed_sine_coefficient=str(phase_diff[5]),
    W=[[str(v) for v in row] for row in W.tolist()],squared_optimal_TV=str(norm2),
    optimal_TV=float(tv),equal_prior_success=float((1+tv)/2)),indent=2))
