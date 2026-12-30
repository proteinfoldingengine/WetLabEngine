"""Retrospective endpoint inventory for v16.31 and a four-view extension.

Python 3.10+ standard library. This does not run the historical campaigns,
reconstitute their archived certificates, or certify their verifiers.
Initial and final prefix subviews determine each interval exactly once.
The first regression conflated the archive’s active-parent coefficient count
with the sum across every vertex, including leaves (328,311 vs 226,488).
Both are now recorded from the same intervals, alongside the nonleaf sum.
The interval census uses independent products, without a forward search.
"""
from functools import lru_cache
from itertools import chain, combinations, combinations_with_replacement, product
from math import comb, factorial, prod
from operator import or_
from functools import reduce
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

cache = lru_cache(maxsize=None)
COLS = ("endpoints", "ideals", "paths", "squares", "coefficients",
        "intervals_with_order_3", "intervals_with_order_4", "intervals_with_order_5",
        "intervals_with_any_order_3_to_5", "nonzero_order_3", "nonzero_order_4", "nonzero_order_5",
        "coefficients_active_parents", "coefficients_nonleaf_parents")
def union(sets):
    return reduce(or_,sets,0)

@cache
def size(t):
    return 1 + sum(map(size,t))

@cache
def shapes(n):
    # An unordered rooted tree is a root above a multiset of rooted trees.
    if n==1: return ((),)
    choices=tuple(sorted(chain.from_iterable(shapes(k) for k in range(1,n))))
    return tuple(c for k in range(1,n) for c in combinations_with_replacement(choices,k)
                 if sum(map(size,c))==n-1)

def tree_data(t):
    ch=[]; desc=[]
    def visit(node):
        i=len(ch)
        ch.append(0); desc.append(0)
        for child in node:
            j=visit(child)
            ch[i] |= 1<<j
            desc[i] |= desc[j] | (1<<j)
        return i
    visit(t)
    n=len(ch)
    legal=tuple(v for v in range(1,1<<n,2)
                if all((v>>i)&1 or not (desc[i]&v) for i in range(n)))
    return ch,desc,legal

def local_interval(y,z,ch,desc,legal):
    # All actual intermediate prefix subsets between y and z. A removable
    # incidence must be a current leaf outside z. Compute binomial moments.
    deleted=y^z
    hooks=prod(1+(d&deleted).bit_count() for i,d in enumerate(desc) if deleted>>i&1)
    a=b=c=0
    for v in legal:
        if v&y!=v or z&v!=z: continue
        r=sum(1 for i,kids in enumerate(ch) if (v^z)>>i&1 and v&kids==0)
        a+=1; b+=r; c+=comb(r,2)
    return z,deleted,deleted.bit_count(),hooks,a,b,c

@cache
def tau(masks):
    children=union(masks)
    assert children
    return next(k for k in range(1,len(masks)+1)
                if any(union(group)==children for group in combinations(masks,k)))

@cache
def high_terms(pairs):
    # Direct inclusion-exclusion on same-parent child-deletion events.
    masks,targets=zip(*pairs)
    assert union(masks)==union(targets)
    ev=[(i,1<<j) for i,(a,b) in enumerate(pairs)
        for j in range(a.bit_length()) if (a^b)>>j&1]
    m=len(ev)
    assert 3<=m<=5
    tab=[]
    for s in range(1<<m):
        a=list(masks)
        for u,(i,bit) in enumerate(ev):
            if s>>u&1: a[i]^=bit
        tab.append(tau(tuple(sorted(set(a)))))
    cnt=[0,0,0]
    for support in range(1<<m):
        k=support.bit_count()
        if k<3: continue
        mu=sum(val*(-1)**(k-s.bit_count()) for s,val in enumerate(tab) if s&support==s)
        cnt[k-3]+=int(mu!=0)
    return tuple(cnt)

def count_tree(t,census):
    n=size(t); full=(1<<n)-1
    ch,desc,legal=tree_data(t)
    children=tuple(c for c in ch if c)
    options={y:[local_interval(y,z,ch,desc,legal) for z in legal if z&y==z] for y in legal}
    for views in range(1,5):
        for initial in combinations(legal,views):
            if union(initial)!=full: continue
            for bundle in product(*(options[y] for y in initial)):
                count=sum(x[2] for x in bundle)
                if count>5 or union(x[0] for x in bundle)!=full: continue
                # Product of the per-view polynomials sum_s (1+x)^enabled(s)
                # through x^2 gives all ideal counts and enabled unordered pairs.
                hooks=1; a=1; b=c=0
                for z,deleted,r,h,u,v,w in bundle:
                    a,b,c=a*u,a*v+b*u,a*w+b*v+c*u
                    hooks*=h
                # Linear extensions of a disjoint rooted forest with every
                # descendant preceding its ancestors follow the hook formula.
                paths,rem=divmod(factorial(count),hooks); assert not rem
                coefficients=n
                active=0
                h3=h4=h5=0
                for mask in children:
                    d=sum((x[1]&mask).bit_count() for x in bundle)
                    coefficients+=(1<<d)-1
                    if d: active+=1<<d
                    if d>=3:
                        pairs=tuple(sorted((y&mask,x[0]&mask) for y,x in zip(initial,bundle)))
                        # Only one parent can have three or more events here.
                        h3,h4,h5=high_terms(pairs)
                row=census[n,views,count]
                vals=(1,a,paths,c,coefficients,int(h3>0),int(h4>0),int(h5>0),
                      int(h3+h4+h5>0),h3,h4,h5,active,coefficients-n+len(children))
                for j,x in enumerate(vals): row[j]+=x

def report():
    census={(n,k,m):[0]*len(COLS) for n in range(1,6) for k in range(1,5) for m in range(6)}
    assert [len(shapes(n)) for n in range(1,6)]==[1,1,2,4,9]
    for n in range(1,6):
        for t in shapes(n): count_tree(t,census)
    def total(condition):
        rows=[v for (n,k,m),v in census.items() if condition(n,k,m)]
        return dict(zip(COLS,map(sum,zip(*rows))))
    base=total(lambda n,k,m:n<=4 or k<=3)
    extra=total(lambda n,k,m:n==5 and k==4)
    allrows=total(lambda n,k,m:True)
    assert tuple(base[x] for x in COLS[:4])==(27399,234116,376568,295810),base
    assert base["coefficients_active_parents"]==226488
    assert all(v[4]>=v[13]>=v[12] for v in census.values())
    assert tuple(base[x] for x in COLS[8:12])==(3016,3188,1190,314),base
    assert all(base[x]+extra[x]==allrows[x] for x in COLS)
    # An interval with two incomparable events has precisely one square.
    assert total(lambda n,k,m:m==2)['squares']==54842
    return dict(scope="Retrospective bounded census of every initial and final prefix cover. Indexing is preserved in final views. No relabeled duplicates.",
                shape_counts=[len(shapes(n)) for n in range(1,6)],
                reference_v16_31=base,extra_five_vertices_four_views=extra,combined=allrows,
                columns=["vertices","initial_views","removed_incidences",*COLS],
                rows=[[*k,*v] for k,v in sorted(census.items())])
if __name__=='__main__':
    print(json.dumps(report(),indent=2))
