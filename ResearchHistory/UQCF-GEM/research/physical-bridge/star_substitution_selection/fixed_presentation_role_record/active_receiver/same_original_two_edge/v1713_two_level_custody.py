"""Two unmodified V1713 levels forward the first live P1 donor patch."""
import ast, hashlib, json, sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import numpy as np
import sympy as sp

def pin(f,oid):
    raw=f.read_bytes()
    assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==oid
    return ast.parse(raw)

prior=Path(__file__).with_name("v1713_two_cut_witness.py")
pt=pin(prior,"9ac3e5af141423aab6446a634de62bea79d9bff2")
end,=[j for j,z in enumerate(pt.body) if isinstance(z,ast.Assign) and any(isinstance(k,ast.Name) and k.id=="grid" for k in z.targets)]
ctx={"__file__":str(prior)}
exec(compile(ast.Module(body=pt.body[:end],type_ignores=[]),str(prior),"exec"),ctx)
state,V,loss,ns=[ctx[k] for k in ("state","V","loss","ns")]
assert [(loss[f]["index"],loss[f]["leaf"],loss[f]["parent"]) for f in (4,11)]==[(0,4,1),(1,3,1)]
old=pin(Path(sys.argv[2]),"db8828f17a1ae597ac09abc1a8ac23b3eb3b6676")
loop,=[node for node in old.body if isinstance(node,ast.While)]
rg=ns["rg_step"]
n=6; zero=F(0); one=(F(1),)*n; g=F(17,100); t=g*g
unit=lambda j:tuple(F(k==j) for k in range(n))
def encode(pair,j,i=0):
    assert i!=j
    return tuple(pair[0] if k==i else pair[1] if k==j else zero for k in range(n))
def arr(x):
    return np.array(x,dtype=object)
def two(a,b):
    first=rg([arr(one),arr(a),arr(one),arr(b)],g)
    z,=rg(first,g)
    return tuple(first[0]),tuple(first[1]),tuple(z)
def from_bare(x,y):
    rows,ports=state(x,y)
    data=[]
    for k in (4,11):
        e=loss[k]; j=e["index"]; v=e["leaf"]; u=e["parent"]
        before=dict(zip(V[k-1][j],rows[k-1][j])); after=dict(zip(V[k][j],rows[k][j]))
        raw=(before[u],before[v]); collapsed=(after[u],F(0))
        assert raw==(1-ports[k][0],ports[k][0]) and collapsed==(1,0)
        data.append((raw,collapsed))
    return data

# Independent symbolic proof for all nonzero g, and the unchanged worker at its g.
T,x,y=sp.symbols("t x y")
def shift(q): return q[-1:]+q[:-1]
def merge(q,b,s): return tuple(a+s*(a*d-c*e) for a,c,d,e in zip(q,b,shift(b),shift(q)))
def add(q,p): return tuple(a+b for a,b in zip(q,p))
def sub(q,p): return tuple(a-b for a,b in zip(q,p))
I={}
minor_rows={1:(0,3),2:(0,1),3:(0,1),4:(0,2),5:(0,2)}
minor_factors={1:1,2:1,3:1,4:-1,5:-2}
grid=tuple(map(F,("1/8","1/4","3/8","1/2")))
count=0
for j in range(1,n):
    A=merge(one,unit(0),T)
    B=sub(merge(one,unit(j),T),A)
    assert B!=tuple([0]*n)
    L=tuple(a+x*b for a,b in zip(A,B)); R=tuple(a+y*b for a,b in zip(A,B))
    Z=tuple(sp.expand(q) for q in merge(L,R,T))
    M=sp.Matrix([[q.coeff(x),q.coeff(y)] for q in Z])
    base=tuple(q.subs({x:0,y:0}) for q in Z)
    assert (sp.Matrix(Z)-sp.Matrix(base)-M*sp.Matrix([x,y])).applyfunc(sp.expand)==sp.zeros(n,1)
    rows=list(minor_rows[j])
    sm=sp.factor(M[rows,:].det())
    assert sm==minor_factors[j]*T**3
    I[j]=str(sm)
    Mn=M.subs(T,t); base=sp.Matrix(base).subs(T,t); inv=Mn[rows,:].inv()
    for xx,yy in product(grid,grid):
        if xx+yy>=1: continue
        (early,after_early),(late,after_late)=from_bare(xx,yy)
        f,s,z=two(encode(early,j),encode(late,j))
        small=sp.Matrix(z)-base
        assert small==Mn*sp.Matrix([xx,yy])
        assert list(inv*small[rows,:])==[xx,yy]
        # Keep the later saved block (and both structural events) but substitute
        # only the returned first effective patch, using the ordinary erased donor.
        era,_,zz=two(encode(after_early,j),encode(late,j))
        assert era!=f and zz!=z
        late_array=arr(s)
        changed,=rg([arr(era),late_array],g)
        assert tuple(changed)==zz
        assert list(inv*(sp.Matrix(zz)-base)[rows,:])==[0,yy]
        _,_,both=two(encode(after_early,j),encode(after_late,j))
        assert list(inv*(sp.Matrix(both)-base)[rows,:])==[0,0]
        count+=1

def run_driver(xx,yy):
    # Execute the original while-loop byte-for-byte except for a print sink
    # and a transparent trace. Start from prepared arrays rather than the
    # original random generator. No intermediate state is installed here.
    early,late=[d[0] for d in from_bare(xx,yy)]
    init=[np.array(v,dtype=float) for v in (one,encode(early,1),one,encode(late,1))]
    seen=[]; loops=[]
    def traced(xs):
        out=rg(xs)
        loops.append((xs,out))
        return out
    def reader(q):
        seen.append(q)
        return ns["shear_weyl_fracs"](q)
    scope={"states":init,"level":0,"ratios":[],"np":np,"len":len,"min":min,
           "print":lambda *a,**b:None,"rg_step":traced,"shear_weyl_fracs":reader}
    exec(compile(ast.Module(body=[loop],type_ignores=[]),str(sys.argv[2]),"exec"),scope)
    assert len(loops)==2 and len(seen)==6
    assert loops[0][1] is loops[1][0] and loops[0][1][0] is seen[4] and loops[1][1] is scope["states"]
    got=scope["states"][0]
    z=two(encode(early,1),encode(late,1))[-1]
    np.testing.assert_allclose(got,np.array(z,dtype=float),rtol=0,atol=2e-15)
    return z
p,q=run_driver(F(1,2),F(1,4)),run_driver(F(1,4),F(1,2))
assert p!=q
print(json.dumps(dict(actual_archive_iteration_lengths=[4,2,1],reader_calls=6,
    same_effective_patch_object_reused=True,source_cut_ids=[4,11],exact_pair_replays=count,
    common_slot_gaps_symbolic_minors=I,arbitrary_g_condition="nonzero",
    erased_first="recovers (0,y)",erased_both="recovers (0,0)",same_numeric_slots_for_both=True),sort_keys=True,indent=2))
