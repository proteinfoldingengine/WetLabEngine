import hashlib,itertools,json,sys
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
T=p.TREES["C"]; q=[2,2]; k=3; seen=[]
def trace(frame,event,_):
    if event!="call" or frame.f_code is not p.clear_role.__code__:
        return
    f=frame.f_locals
    caller=frame.f_back
    assert caller.f_code is p.lift_root_path.__code__
    d=caller.f_locals
    seen.append(dict(before=f["state"][:],roots=[sorted(xs) for xs in d["before"]],
                     after=[sorted(xs) for xs in d["after"]],c=f["child"],x=f["x"],y=f["y"]))
def whole(h):
    before=sys.getprofile()
    seen.clear();sys.setprofile(trace)
    try: path=p.normalize(h,T,k,q)
    finally: sys.setprofile(before)
    assert path==p.normalize(h,T,k,q)
    v.path_check(T,k,q,path,h,v.model(T,q,k)[2])
    assert len(seen)==1
    return seen[0],path
arch=p.initial(T,k,q,"reversal","compact")
c,path=whole(arch)
assert c==dict(before=[115,119,123],roots=[[0,1,2]]*4,
      after=[[0,1],[0,1,2],[0,1,2],[0,1,2]],c=1,x=2,y=0)
N=p.layout(T)
sites=p.vertices(N,c["c"])[1:]
occupied=lambda h,j:tuple(v for v in sites if h[j]&(1<<v))
A=c["before"]
B=A[:];B[1],B[2]=((z&~12)|(A[j]&12) for z,j in [(A[1],2),(A[2],1)])
assert B==[115,123,119]
routes=[]
for h in [A,B]:
    sp=[j for j in c["roots"][0] if not occupied(h,j)]
    assert sp==[0] and h[0]==A[0]
    # Every used proper role other than the donor is rejected as a destination.
    try: p.clear_role(h[:],N,1,2,1,[])
    except ValueError as e:assert str(e)=="destination used in proper descendants"
    else: raise AssertionError("occupied alternative accepted")
    written,=occupied(h,2)
    for order in itertools.permutations(range(k)):
        first,last=c["roots"],c["after"]
        result=p.lift_root_path(h,T,q,[first,last],order,[])
        no_action=p.lift_root_path(h,T,q,[first],order,[])
        legal_drop_spare=p.lift_root_path(h,T,q,[first,[[1,2],*first[1:]]],order,[])
        assert result[1][0]==h[0]|(1<<written) and result[1][1:]==h[1:]
        assert result[2][2]==h[2]&~(1<<written) and result[2][2]&(1<<1)
        assert result[3][2]==result[2][2]&~(1<<1)
        assert no_action==[h] and legal_drop_spare[-1]==[h[0]&~2,*h[1:]]
    routes.append(result)
assert any(path[j:j+4]==routes[0] for j in range(len(path)-3))
# Swapping the leaves in the archived initial input is a stronger intervention.
# The actual upstream normalizer removes the contrast before clearance.
swap=lambda h:[(z&~12)|((z&4)<<1)|((z&8)>>1) for z in h]
norm_alt,mirrored=whole(swap(arch))
assert arch!=swap(arch) and norm_alt==c and path[-1]==mirrored[-1]
print(json.dumps(dict(archived_start=arch,mirrored_start=swap(arch),actual_call=c,
    written_leaves=[3,2],routes=routes,matched_presentations=6,global_contrast_erased=True),sort_keys=True))
