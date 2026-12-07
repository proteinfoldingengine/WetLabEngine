"""Independent order/multiset checks of the balanced stock M4 source-erased relay."""
from itertools import permutations
import json
from m4_erased_source_relay import m, cover, freeze, geometry, pin, stock

pin("m4_erased_source_relay.py", "9c6d18eb26886f7ce63ee21d4381c33ea1645fc8")
P=frozenset((8,9,10,11))
K=tuple(range(14))

def expected(h,z,w):
    p=h|{"Y":frozenset((8,z)),"W":frozenset((9,)),"Z":frozenset((0,1,9,21-w))}
    e=p|{"X":frozenset((0,z)),"Z":frozenset((0,9,10,11))}
    return p,e

def normalized(h):
    return sorted(map(tuple,map(sorted,h.values())))

def run():
    witnesses={}; shape={}; receivers=set(); counts=0
    for w in (10,11):
      for order in permutations(("W","X","Z")):
       for L in (K,tuple(reversed(K)), tuple((3+5*i)%14 for i in K)):
        paths={}
        for z in (2,5):
            h=m.preparation(z)|{"P":P}
            ns=tuple(n for n in h if n not in order)+order
            paths[z],F=stock(h,[(8,9),(9,w),(0,8)],ns,L,False)
            p,e=expected(h,z,w)
            s,t=paths[z][6],paths[z][-1]
            assert [f["end"] for f in F]==[1,6,12]
            assert normalized(s)==normalized(p) and normalized(t)==normalized(e)
            assert all(g["P"]==P for g in paths[z])
            assert len(set(t.values()))==len(t) and t["R"]==frozenset(K)
            inv={v:k for k,v in enumerate(L)}
            assert [set(len(d) for d in f["demands"]) for f in F]==[{2},{1,4},{2,4}]
            assert [len(f["slots"]) for f in F]==[1,2,2]
            assert [sorted(inv[i] for i in d) for d in F[2]["demands"]]==[[0,z],[0,9,10,11]]
            rec,=(n for n in ns if t[n]=={0,z})
            receivers.add(rec)
            ga,gb=map(lambda x:geometry(freeze(x)), (s,t))
            assert ga["trees"]==3 and len(ga["codes"])==2
            assert gb["trees"]==2 and len(gb["codes"])==1
            assert shape.setdefault(z,gb["codes"])==gb["codes"]
            assert all(m.intrinsic_signature(e,t)=={2:[1,1],5:[0,2]}[z] for e in m.infer(t,4))
            # Sufficiency of row-owned content: alter solely the on-path Y value.
            h2=s|{"Y":frozenset((8,7-z))}
            U,_=stock(h2,[(0,8)],ns,L,False)
            assert U[1][rec]==s[rec]|{7-z}
            assert paths[z][7][rec]==s[rec]|{z}
            if z==2: opposite=U
            else: assert U==paths[2][6:] and opposite==paths[5][6:]
            if L==K:
                witnesses[str((w,order,z))]=dict(receiving_row=rec,pause_codes=ga["codes"],end_code=gb["codes"][0])
            counts+=1
        assert [n for n in paths[2][6] if paths[2][6][n]!=paths[5][6][n]]==["Y"]
        assert geometry(freeze(paths[2][6]))["codes"]==geometry(freeze(paths[5][6]))["codes"]
    assert receivers=={"W","X","Z"} and set(shape[2]).isdisjoint(shape[5])
    for z in (2,5):
        old=m.preparation(z)
        base,_=stock(old,[(8,9),(9,10),(0,8)],tuple(old),K)
        assert geometry(freeze(base[-1])) is None and base[-1]["Z"]==base[-1]["R"]
        new=old|{"P":P}; ns=tuple(new)
        path,_=stock(new,[(8,9),(9,10)],ns,K,False)
        C,F=stock(path[-1],[(8,0)],ns,K,False)
        assert C[-1]!=path[-1] and F[0]["end"]==6
        assert not geometry(freeze(C[-1]))["trees"]
    return dict(stock_runs=counts, shape_endpoints=shape, witnesses=witnesses,
                recipient_sites=sorted(receivers), absence_fallback_control=True,
                rank_alone_rejected_by_reverse=True)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
