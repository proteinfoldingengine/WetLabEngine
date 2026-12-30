"""Exact finite check for Study 104. Give the original 03_multichart_search directory as argument.
Reconstruct the 22 archived instances and two more from the loop's 24-instance cap.
Use Python 3.12 without -O. No external packages needed.
"""
import ast, collections, hashlib, itertools, json, random, runpy, sys
from fractions import Fraction
from pathlib import Path

if not __debug__: raise RuntimeError('Enable assertions')
folder=Path(sys.argv[1])
def pinned(name, blob):
    data=(folder/name).read_bytes()
    assert hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest()==blob, name
    return data
pinned('lemma_mu_validation.py','202bbe81d5b9e89192f42cd94d74522aefa47af7')
pinned('kl_criterion.py','5d6ec3650ae4a6103f718e625e49095127d5c4ef')
stats=json.loads(pinned('lemma_mu_validation.out.json','bc1bffaaa86dfc3dbd0a25334e247109457a2190'))
log=pinned('lemma_mu_validation.log','762b8d3248f76c180ccf98df70ddaf02afae26aa').decode().splitlines()
criterion=runpy.run_path(str(folder/'kl_criterion.py'))['kl_E1']
Counter=collections.Counter
def reduced(cols, S):
    # Distinct permutations are the basis strings with equal positive amplitude.
    # Trace out the complement by grouping basis strings with identical complements.
    words=set(itertools.permutations(cols))
    buckets=collections.defaultdict(list)
    for word in words:
        buckets[tuple(c-S for c in word)].append(tuple(c&S for c in word))
    R=Counter()
    for group in buckets.values():
        for x,y in itertools.product(group,repeat=2):
            R[x,y]+=Fraction(1,len(words))
    assert sum(v for (x,y),v in R.items() if x==y)==1
    return R,set(buckets)
def classify(A,B,S):
    a,p=reduced(A,S)
    b,q=reduced(B,S)
    # Cross block vanishes iff no complement string occurs on both sides,
    # since every term has strictly positive weight.
    keys=set(a)|set(b)
    same_diag=all(a[x,x]==b[x,x] for x,y in keys if x==y)
    maxdiff=max(abs(a[k]-b[k]) for k in keys)
    label=('fail_diagonal' if not same_diag else 'pass'
           if not (p & q) and not maxdiff else 'fail_noncommuting')
    return label,str(maxdiff)
def encode(cols):
    return [sum(1<<i for i in c) for c in cols]

rng=random.Random(1206)
n=0
orig=Counter()
exact=Counter()
resolved=[]
out={}
while n<24:
    base=[]
    for _ in range(2):
        c=[rng.randint(0,1) for _ in range(3)]
        if not any(c): c[0]=1
        base.extend([c,c])
    def draw():
        columns=[set(i for i in range(3) if c[i]) for c in base]
        for _ in range(rng.randint(1,3)):
            i,j=rng.randrange(3),rng.randrange(4)
            columns[j].discard(i)
        return tuple(map(frozenset,columns))
    A,B=draw(),draw()
    if Counter(A)==Counter(B):continue
    n+=1
    for k in range(1,4):
        for s in itertools.combinations(range(3),k):
            pred=criterion(Counter(A),Counter(B),s)
            actual,diff=classify(A,B,frozenset(s))
            orig[pred]+=1
            exact[actual]+=1
            if pred=='unresolved':
                resolved.append(dict(instance=n,A=encode(A),B=encode(B),S=s,
                                     exact=actual,max_entry_difference=diff))
            else:
                assert pred==actual
                orig['agree']+=1
    if n<=22:
        i,rest=log[n-1].split(' ',1)
        assert int(i)==n and ast.literal_eval(rest.rsplit(' ',1)[0])==orig
    if n==22:
        assert dict(orig,instances=n)==stats
        out['archived_22']=dict(rule=dict(orig),direct=dict(exact))
out['with_two_new_instances']=dict(rule=dict(orig),direct=dict(exact))
out['previously_unclassified']=resolved
out['outcomes']=dict(Counter(r['exact'] for r in resolved))
print(json.dumps(out,indent=2,sort_keys=True))
