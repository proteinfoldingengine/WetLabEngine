import csv, itertools, collections, sys
with open(sys.argv[1],newline='') as f:
    reader=csv.DictReader(f)
    rows=list(reader)
    fields=reader.fieldnames
assert len(rows)==840 and len(fields)==38
q=['v921_observable_quotient']
wide=fields[:3]+fields[4:26]+q
print("wide",wide)
families=sorted({r['source_family'] for r in rows})
def score(cols,m):
    d=collections.defaultdict(collections.Counter)
    for r in rows:
        key=tuple(r[c] for c in cols)+(m[r['source_family']],)
        d[key][r['true_class']]+=1
    mixed=[c for c in d.values() if len(c)>1]
    return len(d),len(mixed),sum(sum(c.values()) for c in mixed),sum(sum(c.values())-max(c.values()) for c in mixed)
for cols in (q,wide,q+['mode']):
    for n in range(1,5):
        choices=[dict(zip(families,v)) for v in itertools.product(range(n),repeat=4) if set(v)==set(range(n))]
        s,m=min(((score(cols,m),m) for m in choices),key=lambda z:z[0][-1])
        print(len(cols),n,s,m if n==2 else '')
m=dict(zip(families,(0,1,0,1)))
zero=dict.fromkeys(families,0)
good=[]
for threshold in range(65):
    for r in rows:r['flag']=int(r['steps'])>=threshold
    if score(q+['flag'],m)[3]==0:good.append(threshold)
print('exact thresholds',good)
assert good==list(range(47,65))
print('flag alone with quotient',score(q+['flag'],zero))
for cols in [q+['flag'],wide]:
    groups=collections.defaultdict(list)
    for r in rows:groups[tuple(r[c] for c in cols)].append(r)
    mixed=[v for v in groups.values() if len(set(x['true_class'] for x in v))>1]
    print('mixed profiles',collections.Counter(tuple(sorted(collections.Counter(x['true_class'] for x in v).items())) for v in mixed))
    if cols==wide:assert len(mixed)==10 and all(len(v)==6 and all(x['steps']=='0' for x in v) for v in mixed)
    if cols==wide:continue
    def key(r):return tuple(r[c] for c in cols)+(m[r['source_family']],)
    seen=right=0
    for seed in sorted(set(r['seed'] for r in rows)):
        lookup={key(r):r['true_class'] for r in rows if r['seed']!=seed}
        for r in rows:
            if r['seed']==seed:
                seen+=key(r) in lookup
                right+=lookup.get(key(r))==r['true_class']
    print('leave one seed out: seen, correct',seen,right)
print('without seed',score(wide[1:],zero))
# Rebuild four categories without reading mode, source, class or prior predictions.
for r in rows:
    start=r['start_E_basin']=='True'
    end=r['endpoint_E_basin']=='True'
    acc=int(r['accepted_steps'])
    red=float(r['E_reduction_frac'])
    if not end:r['clean']='outside'
    elif start and acc==0 and abs(red)<1e-12:r['clean']='still'
    elif not start and acc>0 and red>0:r['clean']='entry'
    elif start and acc>0:r['clean']='motion'
    else:raise ValueError(r)
    r['flag']=int(r['steps'])==64
print('raw without quotient',score(wide[:-1],zero))
for cols in [['clean'],['clean','flag']]:
    for n in range(1,5):
        choices=[dict(zip(families,v)) for v in itertools.product(range(n),repeat=4) if set(v)==set(range(n))]
        ss=[score(cols,mapping)[-1] for mapping in choices]
        print(cols,n,min(ss),ss.count(0))
print('clean with flag and original binary',score(['clean','flag'],m))
