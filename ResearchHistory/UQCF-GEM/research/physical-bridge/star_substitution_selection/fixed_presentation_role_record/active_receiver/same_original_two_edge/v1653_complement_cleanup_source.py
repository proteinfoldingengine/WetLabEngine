"""Use stock rank-three planning and lifting, without inserting a root step."""
import collections,hashlib,json,sys
from pathlib import Path
root=next(p for p in Path(__file__).resolve().parents if
          (p/"demos/v16.53-four-child-boundary/producer.py").is_file())
src=root/"demos/v16.53-four-child-boundary"
pins={"producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9"}
for name,oid in pins.items():
    data=(src/name).read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==oid
sys.path.insert(0,str(src))
import producer as p
import verifier as v
import cover
from itertools import permutations
def probe(t,h,O,r):
    root=p.layout(t)[0]; count=[0]; local=[]; raw=[]
    def watch(f,e,arg):
        if e=="call" and f.f_code.co_name=="edit" and f.f_back.f_code is cover.reconfigure.__code__:
            d=f.f_locals
            if not d["add"]:
                count[0]+=1
                if root[d["i"]]==r:local.append(d["x"])
        if e=="call" and f.f_code is p.lift_root_path.__code__:
            d=f.f_locals
            if d["tree"]==t:
                raw.append((d["state"][:],[[set(A) for A in row] for row in d["root_path"]]))
    was=sys.getprofile();sys.setprofile(watch)
    try: trail=p.normalize(list(h),t,4,[3,2],order=list(O))
    finally:sys.setprofile(was)
    assert len(raw)==1
    v.path_check(t,4,[3,2],trail,list(h),p.canonical(t,4,[3,2],list(O)))
    state,path=raw[0]; d=root.index(r)
    assert set(local)==path[count[0]][d]-path[0][d]
    actual=next(i for i,z in enumerate(trail) if z==state)
    a=trail[actual+count[0]]
    assert [set(j for j in range(4) if (a[j]>>i)&1) for i in root]==path[count[0]]
    return tuple(local),trail[-1]
a=(15,53,1,65);b=(15,53,3,65)
before=(p.L,p.B,p.L,p.L);reverse=(p.B,p.L,p.L,p.L)
rename={0:0,1:4,2:1,3:2,4:3,5:5,6:6}
swap=lambda h:tuple(sum((1<<y) for x,y in rename.items() if z>>x&1) for z in h)
d=collections.Counter()
assert [x^y for x,y in zip(a,b)]==[0,0,2,0]
assert all(p.coordinate(h,p.layout(before)[0])==3 for h in (a,b))
assert tuple(z&28 for z in a)==tuple(z&28 for z in b)
assert tuple(z&14 for z in swap(a))==tuple(z&14 for z in swap(b))

for O in permutations(range(4)):
    A,t1=probe(before,a,O,2); B,t2=probe(before,b,O,2)
    C,s1=probe(reverse,swap(a),O,1); D,s2=probe(reverse,swap(b),O,1)
    assert set(A)=={2,3} and set(B)=={3} and C==D==()
    assert t1==t2 and s1==s2
    assert (A[0]!=B[0])==(O.index(2)<O.index(3))
    d[(A,B,C,D)]+=1
print(json.dumps(dict(earlier_source_masks=[a,b],later_source_masks=[swap(a),swap(b)],
    counts=[(x,n) for x,n in sorted(d.items())],checked_calls=96,
    receiver_site=2,receiver_site_after_order_swap=1),sort_keys=True))
