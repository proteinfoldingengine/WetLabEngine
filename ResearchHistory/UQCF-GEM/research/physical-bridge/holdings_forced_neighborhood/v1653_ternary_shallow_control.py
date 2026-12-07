"""Separate the shallow record and deep rank outcomes of the existing anchor read."""
from itertools import permutations
import json
from v1653_ternary_joint_read import A,B,T,Q,p,v

def hold(row):
    return [j for j,z in enumerate(row) if z>>3&1]
def toggle_shallow(row):
    a,b,c=row
    return [a^8,b^8,c]
def swap_deep(row):
    return [(z&~96)|((z&32)<<1)|((z&64)>>1) for z in row]

def run():
    rows=[]
    for name,prep,expected in [
        ("original",lambda s:s,[[[0],[0],2],[[0],[1],1]]),
        ("shallow_only",toggle_shallow,[[[1],[0],2],[[1],[1],1]]),
        ("deep_only",swap_deep,[[[0],[0],1],[[0],[1],2]])]:
        for order in permutations(range(3)):
            out=[]
            for x,s in enumerate((A,B)):
                start=prep(s); trace=[]
                path=p.normalize(start,T,3,Q,list(order),trace)
                assert v.path_check(T,3,Q,path,start,p.canonical(T,3,Q,list(order))) in (0,1)
                assert trace[0]==dict(kind="anchor",pair=[0,1],label=x,end=0)
                stop=next(t["end"] for t in trace if t.get("kind")=="child_normalization" and t.get("child")==2)
                out.append([hold(start),hold(path[stop]),min(v.profile_check(T,3,z)[2] for z in path[:stop+1])])
            assert out==expected
            rows.append(dict(control=name,priority=order,arms=out))
    return rows

if __name__=="__main__": print(json.dumps(run(),sort_keys=True))
