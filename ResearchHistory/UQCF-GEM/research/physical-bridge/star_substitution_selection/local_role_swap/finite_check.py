"""Independent row-set verifier on every three-label nested table on a balanced seven-site tree."""
import json
from itertools import combinations,product
from collections import Counter
from local_swap import transpose

CH={0:[1,4],1:[2,3],2:[],3:[],4:[5,6],5:[],6:[]}
PARENTS={c:p for p,cs in CH.items() for c in cs}
ORDER=list(CH)
P=frozenset(range(3))
NONEMPTY=[frozenset(a) for k in (1,2,3) for a in combinations(P,k)]

def encode(rows):
    return [sum(1<<v for v,row in zip(ORDER,rows) if j in row) for j in sorted(P)]
def rows(raw):
    return [frozenset(j for j,mask in enumerate(raw) if mask>>v&1) for v in ORDER]
def rank(table):
    return [1 if table[a]&table[b] else 2 for a,b in (CH[0],CH[1],CH[4])]
def check(path,start,x,y):
    first=rows(start)
    expected=[frozenset(y if j==x else x if j==y else j for j in row) for row in first]
    if path[0]!=start or rows(path[-1])!=expected:
        raise ValueError('endpoint')
    ref=rank(first)
    peak=0
    retained=list(first)
    changed=[]
    for i,state in enumerate(path):
        table=rows(state)
        if table[0]!=first[0]:
            raise ValueError('root')
        if any(not row for row in table) or any(table[c]-table[p] for c,p in PARENTS.items()):
            raise ValueError('nesting')
        if i:
            last=rows(path[i-1])
            diff=[(v,j) for v in ORDER for j in (table[v]^last[v])]
            if len(diff)!=1:
                raise ValueError('primitive')
            changed+=diff
        peak=max(peak,sum(abs(a-b) for a,b in zip(rank(table),ref)))
        if peak>1:
            raise ValueError('rank')
        retained=[a&b for a,b in zip(retained,table)]
    if retained!=[a&b for a,b in zip(first,expected)]:
        raise ValueError('retention')
    if len(changed)!=sum(len(a^b) for a,b in zip(first,expected)):
        raise ValueError('length')
    return peak

def main():
    branches=[(a,b,c) for a in NONEMPTY for b in NONEMPTY for c in NONEMPTY if b<=a and c<=a]
    cnt=Counter()
    for l,r in product(branches,repeat=2):
        start=encode([P,*l,*r])
        cnt['initial_tables']+=1
        for x,y in combinations(P,2):
            path=transpose(start,CH,0,x,y)
            peak=check(path,start,x,y)
            rev={i:list(reversed(v)) for i,v in CH.items()}
            different=transpose(start,rev,0,x,y)
            check(different,start,x,y)
            assert len(different)==len(path) and different[-1]==path[-1]
            cnt['presentations_checked']+=2
            cnt['role_pairs']+=1
            cnt[f'peak_{peak}']+=1
    start=encode([P,{0,1,2},{0},{1},{0,1},{0},{1}])
    base=transpose(start,CH,0,0,1)
    doubled=start[:]
    doubled[1]|=1<<2
    more=doubled[:]
    more[1]|=1<<5
    extra=start[:]
    extra[2]&=~(1<<1)
    invalid=start[:]
    invalid[2]|=1<<5
    root_changed=start[:]
    root_changed[2]&=~1
    # Role 2 at branch 1 is common to both endpoints.
    for name,path in [('primitive',[base[0]]+base[2:]),('rank',[start,doubled,more]+base[1:]),
                      ('retention',[start,extra,start]+base[1:]),('nesting',[start,invalid,start]+base[1:]),
                      ('root',[start,root_changed,start]+base[1:])]:
        try:
            check(path,start,0,1)
        except ValueError as exc:
            assert str(exc)==name
            cnt['rejected_'+name]+=1
        else:
            raise AssertionError(name)
    return cnt

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
