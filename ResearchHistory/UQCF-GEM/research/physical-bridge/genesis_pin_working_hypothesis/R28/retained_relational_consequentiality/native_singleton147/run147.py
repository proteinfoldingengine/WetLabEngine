#!/usr/bin/env python3
"""§147 exact replay from unmodified archived engines beside this file."""
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
from pathlib import Path
import hashlib,json
import old23,old25,old26
BLOBS={old23:"b18f52109ccff9c7dc77542d3b8f3e5d5989102a",old25:"e9c576a2590c8e16812f1b3fa0436111e3648f1c",old26:"c10ac57f988a439144e21898bd2b33ece0838a9b"}
for mod,h in BLOBS.items():
 raw=Path(mod.__file__).read_bytes()
 assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==h
checks=0
def ck(x):
 global checks
 checks+=1
 assert x
def unit(n,i):return tuple(int(k==i) for k in range(n))
def desc(p,v,w):
 while w!=-1:
  if w==v:return True
  w=p[w]
 return False
def pushes(p,ys,x):
 U=tuple(range(len(p)));out=[]
 for y in ys:
  a=old23.push(p,U,y,x);b=old25.push(p,y,x)
  ck(a==b);out.append(a)
 return tuple(out)
def legal(p,ys):
 out={}
 for i,y in enumerate(ys):
  for v in y:
   if v:
    try: d=old26.atomic(p,ys,i,v)
    except ValueError:continue
    out[i,v]=d
 return out
def endpoint(d):return tuple(tuple(y) for y in d["after"])
def restore(p,y,z,coarse,v,c):
 q=dict(zip(z,coarse));q[p[v]]-=c;q[v]=c
 return tuple(q[w] for w in y)
def witness(p,z,zvalues,v):
 ans=[]
 for j,r in enumerate(z):
  if v in r:ans.append(sum(a for w,a in zip(r,zvalues[j]) if desc(p,v,w)))
 return ans
def test_event(p,ys,d,x,positive):
 i,v=d["index"],d["leaf"];u=p[v];zs=endpoint(d);a=pushes(p,ys,x);b=pushes(p,zs,x)
 c=sum(a for w,a in enumerate(x) if desc(p,v,w))
 ck(a[i][ys[i].index(v)]==c)
 local=old25.push_between(p,ys[i],zs[i],a[i]);ck(local==b[i]);ck(old23.push(p,ys[i],zs[i],a[i])==local)
 for j in range(len(ys)):
  if j!=i:ck(a[j]==b[j])
 embedded={w:z for w,z in zip(zs[i],b[i])}
 delta=tuple(embedded.get(w,0)-a[i][j] for j,w in enumerate(ys[i]))
 ck(delta==tuple(c*(int(w==u)-int(w==v)) for w in ys[i]))
 ck(sum(abs(d) for d in delta)/2==abs(c))
 cs=witness(p,zs,b,v);ck(bool(cs));ck(all(z==c for z in cs))
 for s in cs:ck(restore(p,ys[i],zs[i],b[i],v,s)==a[i])
 ck(old23.glue_many(p,zs,b,positive=positive)==tuple(x))
 return c
def bounded():
 counter=Counter()
 for _,p in old26.shapes(5):
  for ys in old26.covers(p):
   L=legal(p,ys)
   if len(L)!=1:continue
   d=next(iter(L.values()));i,v=d["index"],d["leaf"];u=p[v]
   z=endpoint(d);n=len(p);counter["singleton_states"]+=1
   counter["positive_h_singletons"]+=d["delta_h"]==1
   for j in range(n):
    c=test_event(p,ys,d,unit(n,j),True)
    counter["basis_sources"]+=1
    counter["positive_consequences" if c else "silent_consequences"]+=1
    if d["delta_h"]>0:counter["positive_h_nonzero" if c else "positive_h_silent"]+=1
   # indistinguishable coarsened local pair; old labeled v versus parent.
   x,y=unit(n,v),unit(n,u)
   a,b=pushes(p,ys,x),pushes(p,ys,y);aa,bb=pushes(p,z,x),pushes(p,z,y)
   ck(a[i]!=b[i]);ck(aa[i]==bb[i]);ck(aa!=bb)
   ck(witness(p,z,aa,v)!=witness(p,z,bb,v))
   # signed direction, exactly the same inherited record maps
   test_event(p,ys,d,tuple(a-b for a,b in zip(x,y)),False);counter["signed_controls"]+=1
 return dict(counter)
def transport(p,ys,pi,vi):
 pp=[-1]*len(p)
 for v in range(1,len(p)):pp[pi[v]]=pi[p[v]]
 yy=[None]*len(ys)
 for i,y in enumerate(ys):yy[vi[i]]=tuple(sorted(pi[v] for v in y))
 return tuple(pp),tuple(yy)
def diamond():
 p=(-1,0,0,0,0,2);ys=((0,1,2),(0,2,5),(0,2,3,4));C=Counter()
 for perm in permutations(range(1,6)):
  pi=(0,)+perm
  for vi in permutations(range(3)):
   pp,yy=transport(p,ys,pi,vi);e=(vi[0],pi[2]);f=(vi[2],pi[2]);D=legal(pp,yy)
   ck(set(D)=={e,f});C["protected_presentations"]+=1
   for k in range(6):
    x=unit(6,k);a=pushes(pp,yy,x);ends=[]
    for first,second in ((e,f),(f,e)):
     d=D[first];mid=endpoint(d);L=legal(pp,mid);ck(set(L)=={second});q=L[second];end=endpoint(q)
     c0=test_event(pp,yy,d,x,True);c1=test_event(pp,mid,q,x,True);ck(c0==c1)
     b=pushes(pp,end,x);cs=witness(pp,end,b,pi[2]);ck(cs==[c0])
     for i in (vi[0],vi[2]):ck(restore(pp,yy[i],end[i],b[i],pi[2],cs[0])==a[i])
     ck(b[vi[1]]==a[vi[1]]);ends.append((end,b));C["two_step_paths"]+=1
    ck(ends[0]==ends[1]);C["source_cases"]+=1;C["positive_c" if c0 else "silent_c"]+=1
 # signed c_B=0 despite nonzero child coordinate exactly
 x=(0,0,-1,0,0,1);d=legal(p,ys)[0,2];ck(test_event(p,ys,d,x,False)==0)
 return dict(C)
def unprotected():
 p=(-1,0,0,0,0);ys=((0,1,2),(0,2),(0,2,3,4));hist=Counter();starts=legal(p,ys)
 for key,d in starts.items():
  ck(not d["trigger"]);z=endpoint(d)
  for key2,q in legal(p,z).items():
   end=endpoint(q);ck(not legal(p,end));hist[str(q["h_after"])]+=1
 ck(hist=={"2":4,"3":2})
 return dict(hist)
if __name__=="__main__":
 result={"sources":{m.__name__:h for m,h in BLOBS.items()},"singleton":bounded(),"protected":diamond(),"unprotected_maximal_paths_by_h":unprotected(),"checks":checks}
 print(json.dumps(result,sort_keys=True,separators=(",",":")))
