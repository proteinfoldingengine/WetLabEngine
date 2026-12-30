"""Recount the finite single, pair and triple E1 tables, separate from wall-clock behavior.
Usage: python multichart.py path/to/03_multichart_search (with src/pr169_verify.py).
Requires Python 3.12 and g++ with C++17. Do not use -O with Python.
"""
import ast, hashlib, json, subprocess, sys, tempfile
from collections import Counter, defaultdict
from itertools import product, combinations
from pathlib import Path
if not __debug__: raise RuntimeError("Assertions required")
base = Path(sys.argv[1])
def read(path, expected):
    data = (base/path).read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==expected, path
    return data
def load(path, expected):
    return json.loads(read(path, expected))

tree=ast.parse(read('src/pr169_verify.py','49091e4fcfe67406e21c90d5ca934e50b77ed208'))
shape=next(ast.literal_eval(t.value) for t in tree.body if isinstance(t,ast.Assign) and t.targets[0].id=='SHAPE')
mv=load('minimal_vectors.json','5cdff09d36c4def377e66e976bd4c6b68ffb1b94')
record=load('multichart_search.out.json','2f26834965ced90455da80e79bc4ff777573767d')
diag=load('variety_diag.out.json','1df83953a34cf10882db9d2ee5bbc3ac12aca007')
def point(x,y):return x%11+11*(y%11)
def translate(i,s):return point(i%11+s%11,i//11+s//11)
columns=[frozenset(point(tx+u*(y if sw else x),ty+v*(x if sw else y)) for x,y in shape)
         for sw,u,v,tx,ty in product((0,1),(-1,1),(-1,1),range(11),range(11))]
twin=Counter(columns)
assert len(twin)==484 and all(len(t)==25 and n==2 for t,n in twin.items())
assert min(len(a^b) for a,b in combinations(twin,2))==8
types=list(map(frozenset,mv['relevant_types']))
vectors=[[[types[i] for i in arm] for arm in vec] for vec in mv['directed_minimal_vectors']]
fixed=[[columns[i-1] for i in arm] for arm in ((41,217,278,454),(91,157,338,404))]
assert any(list(map(set,v))==list(map(set,fixed)) for v in vectors)
shifts=[[[[frozenset(translate(p,s) for p in t) for t in arm] for arm in vec]
         for vec in vectors+[fixed]] for s in range(121)]
def reps(k):
    # Translation can put any one of the k sources at the origin.
    out=set()
    for tail in combinations(range(1,121),k-1):
        src=(0,)+tail
        out.add(min(tuple(sorted(translate(i,point(-(s%11),-(s//11))) for i in src)) for s in src))
    return sorted(out)
jobs=[]
def add(mode,src,vec):
    families=defaultdict(lambda:[[],[]])
    for s,j in zip(src,vec,strict=True):
        for w,arm in enumerate(shifts[s][j]):
            assert len(set(arm))==len(arm)==4
            for t in arm:
                assert t in twin and s in t
                families[t][w].append(s+1)
    jobs.append((mode,src,vec))
    print(mode,len(src),len(families),*src,file=stream)
    for t,arms in families.items():
        assert max(map(len,arms))<=2
        print(*sorted(t),*(x for arm in arms for x in arm+[0]*(2-len(arm))),file=stream)

with tempfile.TemporaryDirectory() as td:
    d=Path(td)
    subprocess.run(['g++','-std=c++17','-O3',str(Path(__file__).with_name('erasure.cpp')),'-o',str(d/'erasure')],check=True)
    with (d/'cases').open('w') as stream:
        for m in (1,2,3):
            r=reps(m)
            for src in r:add(0,src,[8]*m)
        for src in r[:40]:
            for vec in product(range(8),repeat=3):add(1,src,vec)
        for src in [r[0],r[len(r)//2],r[-1]]:add(2,src,[8]*3)
    with (d/'cases').open() as f:
        results=subprocess.check_output([str(d/'erasure')],stdin=f,text=True).splitlines()

names=['pass','fail_diagonal','fail_noncommuting']
group=defaultdict(list)
failures=[]
triple={}
for (mode,src,vec),line in zip(jobs,results,strict=True):
    a=list(map(int,line.split()))
    counts={k:v for k,v in zip(names,a[:3]) if v}
    examples=[[[p for p in a[i:i+3] if p>=0],names[a[i+3]]] for i in range(3,len(a),4)]
    assert sum(counts.values())==[7381,360,287980][mode]
    if mode==2:
        triple[str(list(src))]=dict(counts=counts,examples=examples)
    else:
        group[0 if mode else len(src)].append(dict(sources=list(src),counts=counts,
            all_singles_pairs_pass=not examples,first_fails=examples[:4]))
        if mode and examples:
            failures.append(dict(sources=list(src),vectors=list(vec),counts=counts,fails=examples[:3]))
assert triple==record['triples_representative_m3']
# The original diagnostic saved only the last four of 40 classes.
assert [x for x in failures if tuple(x['sources']) in r[36:40]]==diag
assert len(diag)==46
log=read("multichart_search.log","d49ae9607c418ce40a10f2defc7c0669cdd6fb4a").decode()
by_src=Counter(tuple(x["sources"]) for x in failures)
failed=0
for idx,src in enumerate(r[:40],1):
    failed+=by_src[src]
    assert f"variety orbit {src} {idx*512} {idx*512-failed}\n" in log
assert failed==62
report={}
for m,rows in group.items():
    ac=Counter()
    for row in rows:ac.update(row['counts'])
    passed=sum(r['all_singles_pairs_pass'] for r in rows)
    if m:
        assert record['PR169_vector_at_every_source'][f'm={m}']==dict(orbits=len(rows),
            configs_checked=len(rows),configs_skipped_interaction=0,configs_all_pass=passed,
            aggregate=dict(ac),examples=rows[:3])
    else:
        result=record['vector_variety_first40_orbits_m3']
        assert (len(rows),passed,0,dict(ac))==(result['configs'],result['all_pass'],result['skipped_interaction'],result['aggregate'])
    report[f'fixed_{m}' if m else 'variety']=dict(configurations=len(rows),all_pass=passed,counts=dict(ac))
report['variety_failed_configurations']=len(failures)
report['matched_diagnostic_rows']=len(diag)
report['variety_failures_by_sources']={str(s):n for s,n in by_src.items()}
report['additional_diagnostic_rows']=[x for x in failures if x not in diag]
report['triple_counts']={k:v['counts'] for k,v in triple.items()}
print(json.dumps(report,indent=2))
