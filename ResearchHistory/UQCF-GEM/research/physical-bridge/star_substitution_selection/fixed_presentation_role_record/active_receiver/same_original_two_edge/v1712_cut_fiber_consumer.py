import ast, pathlib, hashlib, json, sys
from functools import lru_cache
from fractions import Fraction as F
import numpy as np
from itertools import permutations, product
f=pathlib.Path(sys.argv[2]).resolve()
raw=f.read_bytes(); assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="bc4504edbde3bc35815959f7f52288a57dced81a"
names={"roll","native_T","assoc_T","jac","metric","conn","Qtensor","rg_step"}
src=ast.parse(raw); selected=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name in names]
assert {n.name for n in selected}==names
n=6;c=F(17,100)
ns=dict(np=np,DIM=n,h=1e-4);exec(compile(ast.Module(body=selected,type_ignores=[]),"pinned V1712","exec"),ns)
one=(F(1),)*n
def source(x,i,j):
 return tuple(1-x if k==i else x if k==j else F(0) for k in range(n))
def patch(x,i,j,right,enabled=True):
 b=actual_operand(x,i,j)
 op=ns["native_T"]
 params=[one,b] if right else [b,one]
 z=ns["rg_step"]([np.array(v,dtype=object) for v in params],c if enabled else F(0),op)[0]
 return tuple(z)
ix=list(range(n))
basis=lambda k:tuple(F(k==i) for i in ix)
def K(q):
 return tuple(tuple(q[i]*F((i-1)%n==j)-q[i-1]*F(i==j) for j in ix) for i in ix)
def metric(q):
 r=K(q)
 return tuple(tuple(F(i==j)+c*(r[i][j]+r[j][i])/2 for j in ix) for i in ix)
Ks=[K(basis(k)) for k in ix]
@lru_cache(None)
def tensor(q):
 G=metric(q)
 assert all(G[i][i]>sum(abs(G[i][j]) for j in ix if i!=j)+F(1,1000) for i in ix)
 return tuple(c*(Ks[k][i][j]+Ks[k][j][i])/2-c*sum(Ks[k][l][i]*G[l][j]+Ks[k][l][j]*G[i][l] for l in ix) for k,i,j in product(ix,repeat=3))
def sq(a):
 return sum(x*x for x in a)
def check(q,t):
 zz=ns["Qtensor"](np.array(q,dtype=float),float(c),ns["native_T"])
 assert np.max(np.abs(np.array(t,dtype=float).reshape((n,n,n))-zz))<5e-11
def polynomial(u,v):
 d=tuple(b-a for a,b in zip(u,v))
 return sq(u),2*sum(a*b for a,b in zip(u,d)),sq(d)

# Replay the same recorded v16.53 cut, without running the prior finite campaign.
anchor=pathlib.Path(__file__).with_name("p1_cut_residual_port.py")
old=anchor.read_bytes()
assert hashlib.sha1(f"blob {len(old)}\0".encode()+old).hexdigest()=="be52c503515a6a3fa921db649ebfb6d347807502"
t=ast.parse(old)
stop,=[i for i,z in enumerate(t.body) if isinstance(z,ast.Assign) and any(isinstance(k,ast.Name) and k.id=="counts" for k in z.targets)]
scope={"__file__":str(anchor)}
exec(compile(ast.Module(body=t.body[:stop],type_ignores=[]),str(anchor),"exec"),scope)
V,p,U,loss=(scope[k] for k in ("V","p","U","loss"))
grade=scope["p25"]; apply=scope["apply"]
assert loss[4]["leaf"]==4 and loss[4]["parent"]==1 and loss[4]["index"]==0
assert V[3][1]==V[4][1] and 4 in V[4][1]

@lru_cache(None)
def old_rows(a,after=False):
 truth=tuple(1-a if k==1 else a if k==4 else F(0) for k in U)
 rows=tuple(grade.push_between(p,U,H,truth) for H in V[0])
 for k in range(1,5 if after else 4):
  rows,_=apply(p,V[k-1],V[k],rows,False)
 return rows

def actual_operand(a,i,j,after=False):
    # Supplied positive linear embedding of the two grade coordinates involved
    # in the P1 fiber; no native pairing or provenance correspondence is assumed.
    d=dict(zip(V[4 if after else 3][0],old_rows(a,after)[0]))
    b=tuple(d.get(1,0) if k==i else d.get(4,0) if k==j else F(0) for k in ix)
    assert b==source(0 if after else a,i,j)
    return b

grid=(F(0),F(1,8),F(1,4),F(1))
polys={};vals={};count=0
for right in (False,True):
 for i,j in permutations(ix,2):
    u,v=[patch(a,i,j,right) for a in (F(0),F(1))]
    diff=tuple(y-x for x,y in zip(u,v))
    assert any(diff) # including placing source in either ordered input
    p0,p1,p2=polynomial(tensor(u),tensor(v))
    assert p2>0 and p1==-p2
    slot="donor_right" if right else "donor_left"
    separation=(j-i)%n
    k=(slot,"adjacent" if separation in (1,5) else "nonadjacent")
    if k in polys: assert (p0,p2)==polys[k]
    polys[k]=(p0,p2)
    for a in grid:
      q=patch(a,i,j,right); t_a=tensor(q)
      assert sq(t_a)==p0-p2*a*(1-a)
      check(q,t_a)
      vals.setdefault((slot,a),[]).append(sq(t_a))
      assert actual_operand(a,i,j,True)==source(F(0),i,j)
      b=actual_operand(a,i,j,True)
      args=[one,b] if right else [b,one]
      no_prior=tuple(ns["rg_step"]([np.array(w,dtype=object) for w in args],c,ns["native_T"])[0])
      assert no_prior==u and sq(tensor(no_prior))==p0
      if right: assert patch(a,i,j,right,False)==one
      count+=1
    assert old_rows(F(1,8),True)==old_rows(F(1,4),True)

# Neither port nor cyclic placement has to be inferred to distinguish
# the two nominated source amounts using this specific archived scalar.
A={x for s in ("donor_left","donor_right") for x in vals[s,F(1,8)]}
B={x for s in ("donor_left","donor_right") for x in vals[s,F(1,4)]}
assert A.isdisjoint(B)
for slot in ("donor_left","donor_right"):
    assert min(vals[slot,F(1,8)])>max(vals[slot,F(1,4)])
assert min(vals["donor_left",F(1,4)])>max(vals["donor_right",F(1,8)])

# Exact unknown-placement alias. Same readout is not a general decoder.
ui=patch(F(5,53),0,1,True); uj=patch(F(8,53),0,2,True)
assert ui!=uj and sq(tensor(ui))==sq(tensor(uj))
check(ui,tensor(ui));check(uj,tensor(uj))

# Gershgorin margin on the native unclipped metric at each endpoint; convexity
# gives it on the full interval including the archive's finite-difference probes.
eps=F(1,10000)
for right in (False,True):
 for i,j in permutations(ix,2):
  for a in (F(0),F(1)):
   z=patch(a,i,j,right)
   for k,sign in product(ix,(-1,1)):
    tensor(tuple(q+(sign*eps if r==k else 0) for r,q in enumerate(z)))

print(json.dumps({"stock_source_cut":4,"checks":count,
  "quadratics":{" / ".join(k):[str(a),str(b)] for k,(a,b) in polys.items()},
  "fixed_pair_min_gaps":{k:str(min(vals[k,F(1,8)])-max(vals[k,F(1,4)])) for k in ("donor_left","donor_right")},
  "unknown_placement_alias":{"adjacent":"5/53","nonadjacent":"8/53","norm_squared":str(sq(tensor(ui)))},
  "supported_controls":["post-cut input collisions","left-fixed-source coupling removed","both input orders","all 30 placements"]},
  indent=2,sort_keys=True))
