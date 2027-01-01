#!/usr/bin/env python3
"""Reproduce §146 with unmodified v16.26 original engine.py beside this file."""
import hashlib,json,itertools,collections,pathlib
import engine
BLOB="c10ac57f988a439144e21898bd2b33ece0838a9b"
raw=pathlib.Path(engine.__file__).read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==BLOB
checks=0
def ck(x):
 global checks
 checks+=1
 assert x
def legal(p,ys):
 # Enumerate original atomic's accepted calls, independently reconstruct predicate.
 counts=collections.Counter(v for y in ys for v in y)
 out={}
 for i,y in enumerate(ys):
  for v in y:
   if v==0:continue
   predicted=counts[v]>=2 and not any(p[w]==v for w in y)
   try:d=engine.atomic(p,ys,i,v)
   except ValueError:
    ck(not predicted);continue
   ck(predicted);out[i,v]=d
 return out
def after(d):return tuple(tuple(y) for y in d["after"])
def suffix(p,ys):
 seen=[];L=legal(p,ys)
 while len(L)==1:
  key,d=next(iter(L.items()));ys=after(d);new=legal(p,ys)
  ck(len(new)<=1)
  if new:ck(next(iter(new))==(key[0],p[key[1]]))
  ck(d["delta_h"] in (0,1))
  seen.append((list(key),d["delta_h"]))
  L=new
 ck(not L);return seen
def audit():
 counts=collections.Counter();by_n=collections.defaultdict(collections.Counter);minpos=None;longest=None
 for _,p in engine.shapes(5):
  for ys in engine.covers(p):
   n=len(p);d=legal(p,ys);counts["states"]+=1;by_n[n]["states"]+=1;counts["legal_actions"]+=len(d)
   by_n[n]["singleton"]+=len(d)==1
   if len(d)!=1:continue
   counts["singleton"]+=1
   path=suffix(p,ys);counts["suffix_steps"]+=len(path)
   if longest is None or len(path)>len(longest["path"]):longest=dict(p=p,ys=ys,path=path)
   if next(iter(d.values()))["delta_h"]==1:
    counts["positive_singleton"]+=1;by_n[n]["positive_singleton"]+=1
    if minpos is None:minpos=dict(p=p,ys=ys,event=list(next(iter(d))),path=path)
 ck(minpos is not None and len(minpos["p"])==4)
 return dict(counts=counts,by_n=by_n,min_positive=minpos,longest=longest)
def transport(p,ys,pi,vi):
 pp=[-1]*len(p)
 for v in range(1,len(p)):pp[pi[v]]=pi[p[v]]
 yy=[None]*len(ys)
 for i,y in enumerate(ys):yy[vi[i]]=tuple(sorted(pi[v] for v in y))
 return tuple(pp),tuple(yy)
def fixture():
 p=(-1,0,0,1);ys=((0,1,2),(0,1,3))
 d=legal(p,ys);ck(set(d)=={(0,1)});x=d[0,1];ck((x["h_before"],x["h_after"],x["trigger"])==(1,2,True));ck(not legal(p,after(x)))
 p0=(-1,0,0);y0=((0,1,2),(0,1))
 q=legal(p0,y0);ck(set(q)=={(0,1),(1,1)});ck(sorted(x["delta_h"] for x in q.values())==[0,1])
 return dict(minimal=dict(p=p,ys=ys,event=x),unprotected=dict(p=p0,ys=y0,events=list(q.values())))
def protected_diamond():
 # 0=root, 1=A, 2=B, 3=C, 4=D, 5=b.
 p=(-1,0,0,0,0,2);ys=((0,1,2),(0,2,5),(0,2,3,4))
 cases=0
 for perm in itertools.permutations(range(1,6)):
  pi=(0,)+perm
  for vi in itertools.permutations(range(3)):
   pp,yy=transport(p,ys,pi,vi);e=(vi[0],pi[2]);f=(vi[2],pi[2]);d=legal(pp,yy)
   ck(set(d)=={e,f});ends=[]
   for first,second in ((e,f),(f,e)):
    a=d[first];ck((a["h_before"],a["h_after"],a["trigger"])==(2,2,False))
    z=legal(pp,after(a));ck(set(z)=={second})
    b=z[second];ck((b["h_before"],b["h_after"],b["trigger"])==(2,3,True))
    end=after(b);ck(not legal(pp,end));ends.append(end)
   ck(ends[0]==ends[1]);cases+=1
 # Original unprotected common ancestor: both possible removals plus view 1.
 ctrl=0
 for perm in itertools.permutations(range(1,5)):
  pi=(0,)+perm
  for vi in itertools.permutations(range(3)):
   pp,yy=transport(p[:-1],tuple(tuple(v for v in y if v!=5) for y in ys),pi,vi)
   e=(vi[0],pi[2]);f=(vi[2],pi[2]);g=(vi[1],pi[2])
   d=legal(pp,yy);ck(set(d)=={e,f,g})
   for first,second in ((e,f),(f,e)):
    z=legal(pp,after(d[first]));ck(set(z)=={second,g});ck(z[second]["delta_h"]==1);ck(z[g]["delta_h"]==0)
   ctrl+=1
 return dict(protected_presentations=cases,unprotected_presentations=ctrl)
if __name__=="__main__":
 result={"source_blob":BLOB,"original_bounded_enumeration":audit(),"minimal_fixture":fixture(),"protected_diamond":protected_diamond(),"checks":checks}
 print(json.dumps(result,sort_keys=True,separators=(",",":")))
