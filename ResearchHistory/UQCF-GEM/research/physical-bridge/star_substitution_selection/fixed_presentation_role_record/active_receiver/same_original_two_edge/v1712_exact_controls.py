"""Read only pinned historical definitions, never run their experiment drivers."""
import ast, itertools, json, sys, subprocess
from fractions import Fraction as F
from pathlib import Path
import numpy as np

def definitions(path,expected,wanted):
    assert subprocess.check_output(["git","hash-object",str(path)],text=True).strip()==expected
    tree=ast.parse(path.read_text())
    nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in wanted]
    assert {n.name for n in nodes}==set(wanted)
    scope={"np":np}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),"exec"),scope)
    return scope

p=Path(sys.argv[1])
old=definitions(p/"v1712_rg.py","bc4504edbde3bc35815959f7f52288a57dced81a",("roll","native_T","assoc_T","rg_step"))
later=definitions(p/"v1718_complete.py","638e68d00762642d6b58f692e7a1747816752232",("roll","native_T"))
g=F(17,100)
def X(*x):
    return np.array(tuple(F(z) for z in x),dtype=object)
z=X(0,0,0);a=X(1,1,1);e=X(1,0,0);signed=X(1,1,F(-1,2))
rg=old["rg_step"]; T=old["native_T"]; other_T=later["native_T"]
def outputs(a,b):
    q=rg([a,z,a,b],g,T)
    return q[1],rg(q,g,T)[0]
p0,p1=outputs(a,z);u0,u1=outputs(a,e);w0,w1=outputs(a,e+7*a)
assert (u0-p0==g**2*X(-1,1,0)).all() and (u1-p1==g**4*X(1,-2,1)).all()
assert (u0==w0).all() and (u1==w1).all()
s0,s1=outputs(signed,z);v0,v1=outputs(signed,X(0,-1,1))
assert (v0-s0==g**2*signed).all() and (v1==s1).all()
dx=np.array([1.,-1.,0.]); pa=np.ones(3); new=other_T(dx,pa,float(g))
Tmat=np.column_stack([other_T(v,pa,float(g)) for v in np.eye(3)])
assert np.linalg.norm(new)<np.linalg.norm(dx)
assert np.max(np.abs(np.linalg.solve(Tmat,new)-dx))<1e-12
assert np.linalg.norm(other_T(new,np.array([.25,2.,-.25]),float(g))-dx)>1e-3
print(json.dumps({"positive_first":[str(x) for x in u0-p0],"positive_top":[str(x) for x in u1-p1],
    "parallel_null":True,"signed_first":[str(x) for x in v0-s0],"signed_top":True,
    "v1718_norm_ratio":float(np.linalg.norm(new)/np.linalg.norm(dx)),"v1718_solve":True},sort_keys=True))
