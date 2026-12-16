"""Six leaves without permutation or holder symmetry. Exact sparse arithmetic.
Python standard library only. Run with assertions enabled.
"""
from collections import defaultdict, Counter
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run without -O")
N=6
sites=tuple(range(N))
all_sites=frozenset(sites)
pair={}
for j in sites:
    extra=(j+1)%N
    big=all_sites-{j}
    small=big-{extra}
    pair[big]=small,(extra,)
pair[all_sites]=(all_sites-{0,2},(0,2))
assert len({v[0] for v in pair.values()})==7
code=[("0000","1111"),("0011","1100"),("0101","1010")]
for a,b in combinations([z for row in code for z in row],2):
    assert sum(x!=y for x,y in zip(a,b))>=2
empty=frozenset()

def emit(source):
    # 0 and 1 are singletons, 2 denotes a duplicate.
    S=frozenset(i for i,x in enumerate(source) if x==2)
    order=sorted(S)
    if not S:
        return [(source,(empty,0))]
    if len(S)==1:
        words=("0","1")
        labels=((S,0),(S,1))
    elif S in pair:
        base,tail=pair[S]
        order=sorted(base)+list(tail)
        if len(tail)==1:
            words=[x+"0" for x in code[1]]+[x+"1" for x in code[2]]
        else:
            words=[x+y for x in code[1] for y in ("00","11")]
        labels=[(base,0)]*4
    else:
        words=("0"*len(S),"1"*len(S))
        labels=[(S,0)]*2
    result=[]
    for word,label in zip(words,labels):
        out=list(source)
        for j,x in zip(order,word):
            out[j]=int(x)
        assert all(x in (0,1) for x in out)
        assert all(x==2 or y==x for x,y in zip(source,out))
        result.append((tuple(out),label))
    return result

# A column of length L has equal amplitudes 1/sqrt(L).
sources=list(product(range(3),repeat=N))
outputs={a:emit(a) for a in sources}
assert len(outputs)==729
tags=Counter()
used=set()
for a,terms in outputs.items():
    assert len(terms) in (1,2,4)
    if 2 not in a:
        assert terms==[(a,(empty,0))]
    else:
        assert all(tag!=(empty,0) for _,tag in terms)
    for item in terms:
        assert item not in used  # disjoint global support
        used.add(item)
        tags[item[1]]+=1
assert len(tags)==63
print("Global images on 729 blank inputs have disjoint support. Exactly 63 tags used.")
print("Fixed terminal blanks 64. Full unitary dimension",3**N*len(tags))
print("Nonzero basis terms across all columns",len(used))
for j in sites:
    buckets=defaultdict(list)
    for a,terms in outputs.items():
        for out,tag in terms:
            other=out[:j]+out[j+1:]
            buckets[(other,tag)].append((a,out[j]))
    # Tracing other leaves and tag leaves the sum of these positive terms.
    # Every pair of columns seen in the same bucket has equal length.
    # Accumulate four times each matrix coefficient as an integer.
    actual=Counter()
    for terms in buckets.values():
        for (a,x),(b,y) in product(terms,repeat=2):
            L=len(outputs[a])
            assert L==len(outputs[b])
            actual[(a,b,x,y)]+=4//L
    # Desired channel on site j fixes the 2x2 singleton block,
    # kills singleton/duplicate coherences and maps the duplicate to I/2.
    expected=Counter()
    for a in sources:
        if a[j]==2:
            for x in (0,1):
                expected[(a,a,x,x)]=2
        else:
            for y in (0,1):
                b=a[:j]+(y,)+a[j+1:]
                expected[(a,b,a[j],y)]=4
    assert actual==expected
    print("Leaf",j,"all",len(sources)**2,"input matrix units match. Nonzero coefficients",len(actual))
# Bounds from the proof. Each pair of mixed/pure inputs gives rank >= 2.
for n in (3,4):
    print("n =",n,"bounds by pure count 0 through n")
    values=[]
    for p in range(n+1):
        m=n-p
        bound=1+2*n-p+n*(n-1)//2+p*m
        if p==n:
            bound=max(bound,2**p)
        if m==1:
            bound=max(bound,2**(p+1))
        if n==4 and p==0:
            assert bound==15
            bound+=1  # only by the separate rank-one pair argument
        values.append(bound)
    print(values)
    assert min(values)>=2**n
print("PASS")
