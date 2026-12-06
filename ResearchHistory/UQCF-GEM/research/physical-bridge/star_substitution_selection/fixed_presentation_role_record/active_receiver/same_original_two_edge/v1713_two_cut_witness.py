"""Pinned two-loss bare relay plus exact V1713 two-coordinate response."""
import ast
from fractions import Fraction as F
from hashlib import sha1
from itertools import product
import json
from pathlib import Path
import sys
import numpy as np
import sympy as sp

def pinned(path,blob):
    data=path.read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==blob
    return ast.parse(data)

script=Path(__file__).with_name("p1_cut_residual_port.py")
a=pinned(script,"be52c503515a6a3fa921db649ebfb6d347807502")
i,=[i for i,z in enumerate(a.body) if isinstance(z,ast.Assign) and any(isinstance(k,ast.Name) and k.id=="counts" for k in z.targets)]
scope={"__file__":str(script)}
exec(compile(ast.Module(body=a.body[:i],type_ignores=[]),str(script),"exec"),scope)
V,p,U,loss,apply,grade=[scope[k] for k in ("V","p","U","loss","apply","p25")]
assert (loss[4]["leaf"],loss[4]["index"],loss[11]["leaf"],loss[11]["index"])==(4,0,3,1)
assert p[3]==p[4]==1 and {3,4}<=set(V[10][0]) and V[10][0]==V[11][0]
assert {3,4}<=set(U)

def state(x,y):
    source=tuple(1-x-y if k==1 else x if k==4 else y if k==3 else F(0) for k in U)
    rows=tuple(grade.push_between(p,U,H,source) for H in V[0])
    trace=[rows]
    residues={}
    for f in range(1,12):
        e=loss.get(f)
        if f in (4,11):
            j,v=e["index"],e["leaf"]
            y_d,a=scope["residual"](v,V[f-1][j],V[f][j],rows[j])
            residues[f]=(a,y_d)
        rows,_=apply(p,V[f-1],V[f],rows,False)
        trace.append(rows)
    assert (residues[4][0],residues[11][0])==(x,y)
    assert dict(zip(V[10][0],trace[10][0]))[3]==dict(zip(V[10][0],trace[10][0]))[4]==F(0)
    return trace,residues

n=6; c=F(17,100); eps=F(1,10000)
source=Path(sys.argv[2])
old=pinned(source,"db8828f17a1ae597ac09abc1a8ac23b3eb3b6676")
wanted={"roll","native_T","jac","metric","conn","Qtensor","shear_weyl_fracs","rg_step"}
sel=[z for z in old.body if isinstance(z,ast.FunctionDef) and z.name in wanted]
assert {z.name for z in sel}==wanted
ns={"np":np,"DIM":n,"h":float(eps)}
exec(compile(ast.Module(body=sel,type_ignores=[]),str(source),"exec"),ns)
inds=list(range(n)); one=(F(1),)*n
basis=lambda k:tuple(F(k==i) for i in inds)

def b(x,y,slots=(0,1,5)):
    # Fixed declared map from parent, leaf 4 at cut 4, leaf 3 at cut 11.
    a=dict(zip(slots,(1-x-y,x,y)))
    return tuple(a.get(i,F(0)) for i in inds)

def patch(f,g=c):
    return tuple(ns["rg_step"]([np.array(one,dtype=object),np.array(f,dtype=object)],g)[0])

def K(q):
    return sp.Matrix([[q[i]*F((i-1)%n==j)-q[i-1]*F(i==j) for j in inds] for i in inds])
def G(q):
    d=K(q)
    return sp.eye(n)+c*(d+d.T)/2

def certify(q):
    mats=[G(q)]
    for i,d in product(inds,(-eps,eps)):
        mats.append(G(tuple(u+(d if k==i else 0) for k,u in enumerate(q))))
    assert all(g[i,i]-sum(abs(g[i,j]) for j in inds if i!=j)>F(1,1000) for g in mats for i in inds)

ks=tuple(K(basis(i)) for i in inds)
def Qt(g):
    return tuple(c*(k+k.T)/2-c*(k.T*g+g*k) for k in ks)
def inner(a,b):
    return sum(x*y for x,y in zip(list(a),list(b)))
def values(q):
    g=G(q); qts=Qt(g); u=g.inv(); w=tuple(inner(u,t)/n for t in qts)
    fn=sum(inner(t,t) for t in qts)
    wn=inner(g,g)*sum(z*z for z in w)
    return fn,wn,(g,qts,u,w)

def jac(x,y):
    q=patch(b(x,y)); certify(q)
    fn,wn,(g,t,u,w)=values(q)
    ds=[]
    for d in [(1,0),(0,1)]:
        q1=patch(b(x+d[0],y+d[1]))
        g1=G(q1)-g
        # Qt is affine in g, while G^{-1}'=-G^{-1}G'G^{-1}.
        t1=tuple(c*(-k.T*g1-g1*k) for k in ks)
        u1=-u*g1*u
        w1=[(inner(u1,a)+inner(u,a1))/n for a,a1 in zip(t,t1)]
        fp=2*sum(inner(z,z1) for z,z1 in zip(t,t1))
        wp=2*inner(g,g1)*sum(z*z for z in w)+2*inner(g,g)*sum(z*z1 for z,z1 in zip(w,w1))
        ds.append([fp,wp])
    J=sp.Matrix(ds).T
    return (fn,wn),J

def archive_check(q):
    certify(q)
    F0,W0,_=values(q); z=np.array(q,dtype=float)
    Q0,_=ns["Qtensor"](z,float(c))
    w0,t0=ns["shear_weyl_fracs"](z,float(c))
    assert abs(np.linalg.norm(Q0)**2-float(F0))<3e-11
    assert abs(w0-float(sp.sqrt(W0)/(sp.sqrt(F0)+sp.Rational(1,10**12))))<3e-11
    return F0,W0,float(w0)

grid=tuple(map(F,("1/8","1/4","3/8","1/2")))
records=[(x,y,*state(x,y)) for x,y in product(grid,grid) if x+y<1]
before11={}; post11=set(); fresh=set(); after4={}
for x,y,t,h in records:
    before11.setdefault(y,set()).add(t[10])
    after4.setdefault(y,set()).add(t[4])
    post11.add(t[11])
    fresh.add((h[11][0],h[11][1],t[10][0]))
# At fixed y vary x: the whole current input at the second cut cannot recover it.
assert all(len(z)==1 for z in before11.values())
assert all(len(z)==1 for z in after4.values())
assert len(post11)==1 and len(fresh)==len(grid)
z0={(x,y):t[10][0] for x,y,t,h in records}
assert len(set(z0.values()))==1
xx,yy=F(1,2),F(1,4)
left,right=[patch(b(a,d)) for a,d in ((xx,yy),(yy,xx))]
fa,wa,w1=archive_check(left); fb,wb,w2=archive_check(right)
assert left!=right and fa==fb and wa>wb and w1>w2
assert xx*xx+yy*yy==F(5,16)
# Without provenance, swapping both labelled amounts and their assigned slots
# produces identical input at the native archive boundary, not just close scores.
assert b(xx,yy)==b(yy,xx,(0,5,1))
assert patch(b(0,0))==patch(b(0,0,(0,5,1)))
assert patch(b(xx,yy),F(0))==patch(b(yy,xx),F(0))==one
base_t=(F(1,4),F(1,4))
v,J=jac(*base_t); det=J.det()
assert det!=0 and v[0]>0 and v[1]>0
assert J[0,0]==J[0,1] and J[1,0]!=J[1,1]
# Compare the sum direction to the swap direction for a rigorous conditioning bound.
condition_lower=abs(2*J[0,0]/(J[1,0]-J[1,1]))
assert condition_lower>100000
# Cross-check numerical slope of the two actual archive functions.  Exact
# nonzero is proved above, and is not inferred from a subtraction of floats.
def raw_archive(x,y):
    z=np.array(patch(b(x,y)),dtype=float)
    t,_=ns["Qtensor"](z,float(c))
    w,_=ns["shear_weyl_fracs"](z,float(c))
    q=np.linalg.norm(t)
    return np.array([q*q,(w*(q+1e-12))**2])
d=F(1,10000)
for j in range(2):
    X=list(base_t);Y=list(base_t);X[j]+=d;Y[j]-=d
    numeric=(raw_archive(*X)-raw_archive(*Y))/(2*float(d))
    assert np.max(np.abs(numeric-np.array([J[0,j],J[1,j]],dtype=float)))<5e-7
print(json.dumps({"cuts":[4,11],"stock_masks_at_cut11":list(map(list,(V[10],V[11]))),
 "grid_preparations":len(records),"ordinary_postcut_states":len(post11),
 "current_second_cut_states_after_fixing_y":sorted(len(x) for x in before11.values()),
 "equal_lost_work":"5/16","equal_q_norm_squared":str(fa),"weyl_fraction_archive_pair":[w1,w2],
 "exact_weyl_numerator_square_difference":str(wa-wb),
 "jacobian_base":[str(x) for x in base_t],"exact_jacobian_det":str(det),
 "jacobian_approx":float(det),"condition_number_lower_bound":float(condition_lower),"simultaneous_amount_and_slot_swap_is_blind":True},
 sort_keys=True,indent=2))
