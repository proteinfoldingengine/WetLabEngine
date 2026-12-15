"""Two independent controls on the role of the current global minimum."""
from inputs import atlas
import pr169_replay as p,producer,atomic
from itertools import combinations
rows=[1|(r<<1) for r in atlas['rows']]
pairs=tuple(combinations(range(121),2))
def prepare(a,src):
 w=rows.copy()
 for s in src:
  for x in p.RELEASE[a if s==0 else 0]:
   b,r=divmod(x-1,121)
   l=b*121+11*((r//11+s%11)%11)+(r%11+s//11)%11+1
   assert w[s]>>l&1 and sum(v>>l&1 for v in w)==25
   w[s]^=1<<l
 return w
def edges(w):
 costs=p.work(w)
 m=min(costs)
 return m,tuple(e for e,v in zip(pairs,costs) if v==m)
def delete(w,group,s,l):
 return atomic.atomic(p.PARENTS,[p.view(w[i]) for i in group],group.index(s),l)
# A pair in another component can change exact global membership.
w=prepare(0,(0,1,66))
m,E=edges(w)
print('Start',m,E)
assert m==688 and (1,11) in E and (1,13) in E
S={0,12,21}
assert all((i in S)==(j in S) for i,j in E)
out=[]
for l in (54,42):
 assert sum(r>>l&1 for r in w)==25
 assert [i for i in sorted(S) if w[i]>>l&1]==[]
 assert w[11]>>l&1
 d=delete(w,[1,11],1,l)
 v=w.copy()
 v[1]=sum(1<<k for k in d['after'][0])
 assert v[1]==w[1]^(1<<l)
 difference=sum(p.work(v))-sum(p.work(w))
 assert difference==-288
 print('Withdraw',l,'delta sum',difference,'new minimum and edges',edges(v))
 out.append(v)
u,v=out
assert all(u[i]==v[i] for i in S)
assert all((u[i]^u[j]).bit_count()==(v[i]^v[j]).bit_count() for i in S for j in range(121))
assert (0,12) in edges(u)[1] and (0,12) not in edges(v)[1]
print('All incident work entries on charts 0,12,21 agree')
# Test whether a stock invoked computation may depend on a chart
# outside the cumulative graph through contraction and the first anchors.
C=p.chart_order(0,117,15)
def trace(w,cut):
 path=producer.normalize([w[i] for i in C],968,11,11)
 assert next(j for j,s in enumerate(path) if sum(x.bit_count()-1 for x in s)==968)==1228
 word=[path[0][2]]+[s[2] for a,s in zip(path,path[1:]) if s[2]!=a[2]]
 gaps=[]
 for j,s in enumerate(path[:1232]):
  assert p.union(s)==p.FULL
  for i,x in zip(C,s):w[i]=x
  m,E=edges(w)
  gaps.append(4*(w[0]^w[15]).bit_count()-m)
  cut.update(E)
 assert min(gaps)>0
 print('Minimum gap',min(gaps),'contraction',path[1228][2].bit_count()-1,'local edit 72',word[72].bit_count()-1)
 return path,word
for src in [(0,),(0,1,66)]:
 A,B=[prepare(k,src) for k in (0,1)]
 print('Sources',src,'only chart 0 changes arms')
 assert [i for i in range(121) if A[i]!=B[i]]==[0] and p.work(A)==p.work(B)
 assert all(sum(r>>278&1 for r in w)>1 for w in (A,B))
 try:delete(A,C,15,278)
 except ValueError as e:assert str(e)=='same union'
 else:raise AssertionError('A accepted')
 assert delete(B,C,15,278)['tau_after']==11
 print('Withdraw 278 from 15 on fixed cover: A rejected, B accepted')
 cut=set()
 a,aw=trace(A,cut);b,bw=trace(B,cut)
 assert a[1228][2]^b[1228][2]==1<<278 and a[-1]==b[-1]
 assert next(j for j,(x,y) in enumerate(zip(aw,bw)) if x.bit_count()!=y.bit_count())==72
 assert {j for e in cut if set(e)&{5,15} for j in e}=={5,15}
 assert [i for i,x in zip(C,b[352]) if x>>278&1]==[0,15]
 d=atomic.atomic(p.PARENTS,[p.view(x) for x in b[352]],2,278)
 assert [p.view(x) for x in b[353]]==list(map(tuple,d['after']))
 assert not d['trigger'] and d['tau_before']==d['tau_after']==11
 print('Union of minima through edit 1231',sorted(cut))
print('PASS')
