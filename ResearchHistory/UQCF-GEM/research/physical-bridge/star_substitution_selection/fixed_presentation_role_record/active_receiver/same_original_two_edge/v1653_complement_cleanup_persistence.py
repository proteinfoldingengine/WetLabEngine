import itertools,collections,sys,hashlib,json,importlib.util
from pathlib import Path
ROOT=next(p for p in Path(__file__).resolve().parents if (p/"demos/v16.53-four-child-boundary").is_dir())
ARCH=ROOT/"demos/v16.53-four-child-boundary"
P1=ROOT/"demos/v16.25-pruning-refinement-closure/engine.py"
for path,oid in [(ARCH/"producer.py","0501a1b32c0a660646ff95ecbb8a37a8f2e04b80"),(ARCH/"verifier.py","54e23706c170d0bb82c1b78161290145b6b99af7"),(ARCH/"cover.py","7680cbacb22eac984f5377ad0b679e95b4632785"),(ARCH/"coverage.py","e90576a0285357f62ca2f9d9cac872b2a226e823"),(ARCH/"feasibility.py","9e995e21c9a477034a2fd4be615e28a2551b0bf9"),(P1,"e9c576a2590c8e16812f1b3fa0436111e3648f1c")]:
    raw=path.read_bytes();assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==oid
sys.path.insert(0,str(ARCH))
spec=importlib.util.spec_from_file_location("custody_check",P1)
p1=importlib.util.module_from_spec(spec);spec.loader.exec_module(p1)

import producer as p,verifier as v,cover
a=(15,53,1,65);b=(15,53,3,65)
basepos=[1,2,5,6]
def setup(perm):
    t=tuple(p.B if i==1 else p.L for i in perm); n=p.layout(t);roots=n[0];receiver=roots[perm.index(1)]
    transp={0:0,3:receiver+1,4:receiver+2,**{basepos[i]:roots[perm.index(i)] for i in range(4)}}
    ins=lambda frames:tuple(sum(1<<w for u,w in transp.items() if mask>>u&1) for mask in frames)
    return t,ins(a),ins(b),roots[perm.index(0)],receiver
def native(t,h,O):
    before=sys.getprofile();count=0;caps=[];consumer=[]
    def hook(f,e,arg):
        nonlocal count
        if e=='call' and f.f_code.co_name=='edit' and f.f_back.f_code is cover.reconfigure.__code__:
            if not f.f_locals["add"]:count+=1
        if e=='call' and f.f_code is p.lift_root_path.__code__:
            q=f.f_locals
            if q["tree"]==t:caps.append(q["state"][:])
        if e=='call' and f.f_code is p.clear_role.__code__:
            if f.f_back.f_locals.get("tree")==t:
                q=f.f_locals;consumer.append((q["child"],q["x"],q["y"],
                    tuple(v for v in p.vertices(q["nodes"],q["child"])[1:] if q["state"][q["x"]]>>v&1)))
    sys.setprofile(hook)
    try: trail=p.normalize(list(h),t,4,[3,2],order=list(O))
    finally:sys.setprofile(before)
    v.path_check(t,4,[3,2],trail,list(h),p.canonical(t,4,[3,2],list(O)))
    i=trail.index(caps[0])
    return trail[i:i+count+1],trail[i+count:],trail,tuple(consumer)
def states(trace,mask):
    s=[]
    for h in trace:
        r=tuple(z&mask for z in h)
        if not s or s[-1]!=r:s.append(r)
    return s
def overlay_final(t,trail,source,x=2):
    pa={c:i for i,children in enumerate(p.layout(t)) for c in children}
    pa=tuple(pa.get(i,-1) for i in range(len(pa)+1))
    members=lambda h:tuple(v for v in range(len(pa)) if h>>v&1)
    old=members(trail[0][x])
    g=p1.push(pa,old,[int(v==source) for v in range(len(pa))])
    for state in trail[1:]:
        new=members(state[x])
        if len(new)<len(old):
            g=p1.push_between(pa,old,new,g)
        elif len(new)>len(old):
            data=dict(zip(old,g));g=tuple(data.get(v,0) for v in new)
        else: assert old==new
        old=new
        assert sum(g)==1 and all(z in (0,1) for z in g)
        assert next(v for v,z in zip(old,g) if z) in (0,source)
    return next(v for v,z in zip(old,g) if z)
freq=collections.Counter();witness={}
for order in itertools.permutations(range(4)):
 t,A,B,S,R=setup(order);n=p.layout(t)
 assert all(p.coordinate(h,n[0])==3 for h in (A,B))
 for O in itertools.permutations(range(4)):
    earlyA,lateA,allA,clearA=native(t,A,O);earlyB,lateB,allB,clearB=native(t,B,O)
    assert len(earlyA)==len(earlyB)+1
    m=1<<2
    ga={v for v in n[0] if not earlyA[0][2]>>v&1 and earlyA[-1][2]>>v&1}
    gb={v for v in n[0] if not earlyB[0][2]>>v&1 and earlyB[-1][2]>>v&1}
    assert ga-gb=={S if order[0]!=0 else n[0][1]} and not (gb-ga)
    same=(earlyA[-1]==earlyB[-1])
    assert same==(order[0]!=0)
    if same:assert lateA==lateB
    receiverMask=sum(1<<i for i in p.vertices(n,R))
    leavesMask=receiverMask^(1<<R)
    local=states(lateA,leavesMask)==states(lateB,leavesMask)
    assert states(allA,leavesMask)==states(allB,leavesMask)
    localRoot=states(lateA,receiverMask)==states(lateB,receiverMask)
    oa,ob=(overlay_final(t,tr,S) for tr in (allA,allB))
    assert oa==0 and ob in (0,S)
    assert bool(allA[-1][2]>>S&1)==(ob==S)
    key=(same,local,localRoot,clearA==clearB,ob==S)
    freq[key]+=1
    witness.setdefault(key,(order,O,A,B,[len(earlyA),len(earlyB)],earlyA[-1],earlyB[-1]))
assert sum(freq.values())==576
assert sum(n for k,n in freq.items() if k[0])==432
assert sum(n for k,n in freq.items() if not k[2])==48
assert all(k[1] and k[3] for k in freq)
assert sum(n for k,n in freq.items() if k[-1])==144
print(json.dumps(dict(keys=["same_cleanup_boundary","same_postcleanup_leaf_trace","same_postcleanup_receiver_trace_including_root","same_clearance_calls","source_copy_retained_to_end"],counts=sorted(freq.items()),examples=sorted(witness.items()),matched_pairs=576),sort_keys=True))
