#!/usr/bin/env python3
"""§148 exact inherited source and response audit; original engines beside file."""
from functools import lru_cache
from itertools import permutations
from collections import Counter
from pathlib import Path
import hashlib,json
import sympy as sp
import old22,old23,old25,old26
BLOBS={old22:"9b71ce47bbef83132f00270f8a9a19e7721864d6",old23:"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",old25:"e9c576a2590c8e16812f1b3fa0436111e3648f1c",old26:"c10ac57f988a439144e21898bd2b33ece0838a9b"}
for mod,h in BLOBS.items():
 raw=Path(mod.__file__).read_bytes()
 assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==h
checks=0
def ck(ok):
 global checks
 checks+=1
 assert ok
def compact(p,y):return (-1,)+tuple(y.index(p[w]) for w in y[1:])
def desc(p,v,j):
 while j!=-1:
  if j==v:return True
  j=p[j]
 return False
def depth(p,v):
 n=0
 while v:n+=1;v=p[v]
 return n
def end(d):return tuple(tuple(y) for y in d["after"])
def legal(p,ys):
 out={}
 for i,y in enumerate(ys):
  for v in y:
   if v:
    try:d=old26.atomic(p,ys,i,v)
    except ValueError:continue
    out[i,v]=d
 return out
@lru_cache(None)
def maps(p,y,z):
 q=compact(p,y);r=compact(p,z);f=tuple(y.index(w) for w in z)
 P,I,R,H=old22.maps(q,r,f);B,J,r0,h0=old23.maps(p,y,z)
 ck(P==B[1:,1:]);ck(I==J[1:,1:]);ck(R==r0);ck(H==h0)
 # Direct original extensive push on each actual balanced basis.
 for j in range(1,len(y)):
  x=tuple(int(k==j)-int(k==0) for k in range(len(y)))
  b=old23.push(p,y,z,x);ck(b==old25.push_between(p,y,z,x))
  ck(tuple(P[:,j-1])==b[1:]);ck(sum(b)==0)
 return P,I,R,H
@lru_cache(None)
def operators(p,y):
 q=compact(p,y);n=len(y)-1
 G=old22.root_laplacian(q).inv() if n else sp.zeros(0)
 unit=old22.candidate(q);weighted=old22.candidate(q,True)
 ck(G==unit)
 return G,unit,weighted
@lru_cache(None)
def response(p,y,k):
 U=tuple(range(len(p)));P,I,R,H=maps(p,U,y)
 T=operators(p,y)[k];globalT=operators(p,U)[k]
 ans=T*P;ck(ans==R*globalT)
 return ans
def row(mat,y,v,n):
 if v==0:return sp.zeros(1,n)
 return mat[y.index(v)-1,:]
def audit(p,ys,d):
 i,v=d["index"],d["leaf"];u=p[v];zs=end(d);n=len(p)-1
 y,z=ys[i],zs[i];U=tuple(range(len(p)));P,I,R,H=maps(p,y,z)
 P0=maps(p,U,y)[0];P1=maps(p,U,z)[0]
 ck(P*P0==P1)
 Cv=sp.Matrix(1,n,[int(desc(p,v,j)) for j in U[1:]])
 ck(P0[y.index(v)-1,:]==Cv)
 # Actual source coefficients can change at a nonroot surviving coordinate.
 fine_delta=I*P1-P0
 basis=sp.zeros(len(y)-1,1);basis[y.index(v)-1,0]=-1
 if u:basis[y.index(u)-1,0]=1
 ck(fine_delta==basis*Cv)
 witness_rows=[]
 for k in range(3):
  T=operators(p,y)[k];S=operators(p,z)[k];a=response(p,y,k);b=response(p,z,k)
  ck(R*T==S*P);ck(T*I==H*S);ck(R*a==b)
  delta=a-H*b
  factor=depth(p,v) if k==2 else 1
  ev=sp.zeros(len(y)-1,1);ev[y.index(v)-1,0]=1
  ck(delta==ev*Cv*factor);ck(R*delta==sp.zeros(len(z)-1,n))
  # Existing responses agree on actual overlaps, surviving witness recovers lost edge.
  witnesses=0
  for j,w in enumerate(zs):
   A=response(p,w,k)
   if j!=i:ck(A==response(p,ys[j],k))
   for v0 in set(z)&set(w):ck(row(b,z,v0,n)==row(A,w,v0,n))
   if v in w:
    witnesses+=1
    edge=row(A,w,v,n)-row(A,w,u,n)
    ck(edge==Cv*factor)
  ck(witnesses>=1)
 # Parent-v signed contrast: actual coarse local source and response vanish;
 # pre-prune leaf response nonzero and independent surviving witness.
 x=sp.zeros(n,1);x[v-1,0]=1
 if u:x[u-1,0]=-1
 ck(P1*x==sp.zeros(len(z)-1,1));ck((Cv*x)[0]==1)
 for k in range(3):
  ck(response(p,z,k)*x==sp.zeros(len(z)-1,1))
  ck((row(response(p,y,k),y,v,n)*x)[0]==(depth(p,v) if k==2 else 1))
 return int(sum(Cv)),int(u!=0)
def bounded():
 counts=Counter()
 for _,p in old26.shapes(5):
  for ys in old26.covers(p):
   d=legal(p,ys)
   if len(d)!=1:continue
   e=next(iter(d.values()));m,nr=audit(p,ys,e)
   counts["singleton_states"]+=1;counts["balanced_basis_nonzero"]+=m;counts["balanced_basis_cases"]+=len(p)-1
   counts["nonroot_parent_events"]+=nr
   if nr:counts["nonroot_source_change_basis_cases"]+=m
   counts["positive_h"]+=e["delta_h"]==1
 return dict(counts)
def transport(p,ys,pi,vi):
 pp=[-1]*len(p)
 for v in range(1,len(p)):pp[pi[v]]=pi[p[v]]
 yy=[None]*len(ys)
 for i,y in enumerate(ys):yy[vi[i]]=tuple(sorted(pi[v] for v in y))
 return tuple(pp),tuple(yy)
def diamond():
 p=(-1,0,0,0,0,2);ys=((0,1,2),(0,2,5),(0,2,3,4));counts=Counter()
 for perm in permutations(range(1,6)):
  pi=(0,)+perm
  for vi in permutations(range(3)):
   pp,yy=transport(p,ys,pi,vi);e=(vi[0],pi[2]);f=(vi[2],pi[2]);D=legal(pp,yy)
   ck(set(D)=={e,f});ends=[]
   for dkey,qkey in ((e,f),(f,e)):
    d=D[dkey];audit(pp,yy,d);mid=end(d);L=legal(pp,mid);ck(set(L)=={qkey})
    q=L[qkey];audit(pp,mid,q);z=end(q);ck(not legal(pp,z));ends.append(z);counts["ordered_paths"]+=1
   ck(ends[0]==ends[1]);counts["presentations"]+=1
 return dict(counts)
if __name__=="__main__":
 result={"sources":{m.__name__:h for m,h in BLOBS.items()},"singleton":bounded(),"protected":diamond(),"checks":checks}
 print(json.dumps(result,sort_keys=True,separators=(",",":")))
