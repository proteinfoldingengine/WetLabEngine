import ast, hashlib, json, sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
p=Path(__file__).parent/'v1712_rg.py'
b=p.read_bytes()
assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()=='bc4504edbde3bc35815959f7f52288a57dced81a'
module=ast.parse(b.decode())
ns={}
# Original imports, assignments DIM/h and unmodified function bodies only.
tree=ast.Module(body=[n for n in module.body if isinstance(n,(ast.Import,ast.FunctionDef)) or (isinstance(n,ast.Assign) and all(isinstance(t,ast.Name) and t.id in ('DIM','h') for t in n.targets))],type_ignores=[])
exec(compile(tree,str(p),'exec'),ns)
g=F(17,100); n=6; h=F(1,10000)
a=np.array([F(1)]*n); b=np.array([F(2)]+[F(1)]*(n-1)); c=np.array([F(i,2) for i in range(1,n+1)]); d=a.copy()
I=np.eye(n,dtype=int).astype(object)
P=np.roll(I,1,axis=0)
def K(q): return np.diag(q)@P-np.diag(P@q)
def G(q):
 J=I+g*K(q); return (J+J.T)*F(1,2)
D=[g*K(I[:,k]) for k in range(n)]
# Exact LDL^T of G - clipping threshold: all leading pivots positive.
def positive(M):
 M=M.copy()
 for i in range(n):
  assert M[i,i]>0, (i,M[i,i])
  for j in range(i+1,n):
   for k in range(i+1,n):
    M[j,k]-=M[j,i]*M[i,k]/M[i,i]
def qt(q):
 for w in [q]+[q+s*h*I[:,k] for k in range(n) for s in (-1,1)]:
  positive(G(w)-F(1,1000000)*I)
 m=G(q)
 return np.array([(v+v.T)*F(1,2)-v.T@m-m@v for v in D])
def norm2(q): return sum(x*x for x in qt(q).flat)
def medsq(xs):
 # Median of nonnegative norms, not median squared norm unless middle pair coincides.
 v=sorted(xs); return v[len(v)//2-1:len(v)//2+1]
def vec(q):return [str(x) for x in q]
def original(q):return np.linalg.norm(ns['Qtensor'](np.array(q,float),float(g),ns['native_T']))
A=[c,c,a,b,d,d,d,d]; B=[c,c,a,P@b,d,d,d,d]
records=[]; maxerr=0.; vals=[]
while len(A)>=2:
 va=[norm2(q) for q in A];vb=[norm2(q) for q in B]
 na=[float(original(q)) for q in A];nb=[float(original(q)) for q in B]
 maxerr=max(maxerr,max(abs(x-float(y)**.5) for x,y in zip(na,va)),max(abs(x-float(y)**.5) for x,y in zip(nb,vb)))
 rows={'patches':len(A),'A_norm_squared_exact':[str(v) for v in va],'B_norm_squared_exact':[str(v) for v in vb],
 'A_median':float(np.median(na)),'B_median':float(np.median(nb)),
 'A_patches':[vec(q) for q in A],'B_patches':[vec(q) for q in B]}
 records.append(rows);vals.append((va,vb))
 if len(A)>2:
  AA=ns['rg_step'](A,g,ns['native_T']); BB=ns['rg_step'](B,g,ns['native_T'])
  for x,y in zip(AA,[u+g*g*K(u)@v for u,v in zip(A[::2],A[1::2])]): assert np.array_equal(x,y)
  for x,y in zip(BB,[u+g*g*K(u)@v for u,v in zip(B[::2],B[1::2])]): assert np.array_equal(x,y)
  A,B=AA,BB
 else:break
assert vals[0][0]==vals[0][1]
assert vals[1][0]==vals[1][1]
assert records[1]['A_patches'][1]!=records[1]['B_patches'][1]
assert vals[2][0][0]!=vals[2][1][0]
assert vals[2][0][1]==vals[2][1][1]
assert maxerr<1e-10
assert abs(records[2]['A_median']-records[2]['B_median'])>1e-10
result={'source_blob':'bc4504edbde3bc35815959f7f52288a57dced81a','records':records,'maximum_native_vs_exact_norm_error':maxerr,'exact_squared_norm_difference_level2':str(vals[2][1][0]-vals[2][0][0]),'median_difference_level2':records[2]['B_median']-records[2]['A_median'],'scope':'declared fixture, native rg_step and Qtensor, original driver loop with explicit inputs; no new dynamics or readout'}
print(json.dumps(result,indent=2,sort_keys=True))
