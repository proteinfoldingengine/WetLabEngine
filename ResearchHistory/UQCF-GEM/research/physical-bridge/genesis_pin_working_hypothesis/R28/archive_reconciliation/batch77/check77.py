"""Python 3.8+, no optimization. Read the pinned integer event table."""
from itertools import combinations
from pathlib import Path
from collections import Counter
pts=[tuple(map(int,s.split())) for s in (Path(__file__).resolve().parents[1]/'batch74/events.txt').read_text().splitlines()]
V=range(380)
assert len(pts)==380 and all(len(p)==4 for p in pts)
up=[0]*380
down=[0]*380
def bit(i): return 1<<i
def members(mask):
    while mask:
        b=mask&-mask
        yield b.bit_length()-1
        mask-=b
for i,j in combinations(V,2):
    t,x,y,z=pts[i]
    s,u,v,w=pts[j]
    gap=4*(s-t)**2-(x-u)**2-(y-v)**2-(z-w)**2
    assert s>t and gap
    if gap>0:
        up[i]|=bit(j)
        down[j]|=bit(i)
cover=[0]*380
for i in V:
    for j in members(up[i]):
        assert not up[j]&~up[i]
        if not up[i]&down[j]:cover[i]|=bit(j)
def closure(edges):
    result=edges.copy()
    for i in reversed(V):
        for j in members(edges[i]):result[i]|=result[j]
    return result
assert closure(cover)==closure(up)==up
# Count all saturated chains with exact integers.
ways=[[0]*380 for _ in V]
for i in reversed(V):
    ways[i][i]=1
    for k in members(cover[i]):
        for j in members(up[k]|bit(k)):ways[i][j]+=ways[k][j]
counts=Counter()
examples={}
maximum=0
for i in V:
    for j in members(up[i]):
        M=up[i]&down[j]
        n=ways[i][j]
        assert n>0
        forced=[v for v in members(M) if ways[i][v]*ways[v][j]==n]
        assert forced==[v for v in members(M) if not M&~(up[v]|down[v]|bit(v))]
        label=('cover' if not M else 'unique' if n==1 else 'shared' if forced else 'avoidable')
        counts[label]+=1
        row=(i,j,n,list(members(M)),forced)
        if label not in examples or len(row[3])<len(examples[label][3]):examples[label]=row
        maximum=max(maximum,len(forced))
print('total',sum(counts.values()),'classes',sorted(counts.items()),'max compulsory interiors',maximum)
for label in sorted(examples):print(label,examples[label])
print('optional direct pairs',sum(counts.values())-counts['cover'])
print('compulsory interior in cover graph',counts['shared']+counts['unique'])
# Bypass each uniquely occupied interval, once. Count surviving compulsory vertices.
bypass=cover.copy()
single=[]
for i in V:
    for j in members(up[i]):
        M=up[i]&down[j]
        if M and not M&(M-1):
            bypass[i]|=bit(j)
            single.append((i,j))
assert closure(bypass)==up
# Independent vertex-deletion test. Compare surviving reachability to the restriction.
def losses(edges):
    count=0
    affected=[0]*380
    for v in V:
        H=[0 if i==v else edges[i]&~bit(v) for i in V]
        R=closure(H)
        for i in V:
            if i!=v:
                lost=(up[i]&~bit(v))&~R[i]
                affected[i]|=lost
                count+=bin(lost).count('1')
    return count,sum(bin(x).count('1') for x in affected)
print('singleton intervals',len(single),'original losses (triples,pairs)',losses(cover))
print('augmented edges',counts['cover']+len(single),'augmented losses',losses(bypass))
assert losses(bypass)==(0,0)
hist=Counter(bin(up[i]&down[j]).count('1') for i in V for j in members(up[i]))
print('minimum edge counts for deletion budgets 0..5',[sum(hist[m] for m in range(k+1)) for k in range(6)])
# Independent exhaustive validation on five vertices in a fixed topological order.
# Encode relations as sets here, independent of the bitset closure above.
def subsets(S):
    for n in range(len(S)+1):
        for part in combinations(S,n): yield set(part)
def close(G):
    R=set(G)
    for v in range(5):
        R|={(i,j) for i,a in R for b,j in R if a==b==v}
    return R
trials=orders=0
for R in subsets(list(combinations(range(5),2))):
    if close(R)!=R: continue
    orders+=1
    middle={(i,j):{v for v in range(5) if (i,v) in R and (v,j) in R} for i,j in R}
    for G in subsets(sorted(R)):
        failure=6
        for D in subsets(range(5)):
            if len(D)>=failure:continue
            keep=lambda edges:{(i,j) for i,j in edges if i not in D and j not in D}
            if close(keep(G))!=keep(R):failure=len(D)
        assert failure==min((len(middle[e]) for e in R-G),default=6)
        trials+=1
print('five-vertex orders',orders,'candidate graphs',trials)
