"""Exact boundary checks with original admission verifier, without using the planner as path generator."""
import json, sys
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from v1653_only_spare import initial,changed,tree,profile,producer,verifier

def flip(s,v,j):
    q=list(s);q[j]^=1<<v
    return tuple(q)

@lru_cache(None)
def valid(s,exact):
    try:
        ranks=verifier.profile_check(tree,5,list(s))
    except (ValueError,verifier.InterfaceNotPreserved):
        return False
    return ranks==[2,2,2,2] if exact else sum(abs(x-y) for x,y in zip(ranks,profile))<=1

def minima(s,exact,join=None):
    todo=[(tuple(s),[])]
    for length in range(1,4):
        hits=[];more=[]
        for state,word in todo:
            for v in range(1,11):
                for j in range(5):
                    q=flip(state,v,j)
                    if not valid(q,exact):
                        continue
                    w=word+[(v,j,bool(q[j]&(1<<v)))]
                    if not q[3]&(1<<4):
                        if join is None or list(q)==join:
                            hits.append(w)
                    else:
                        more.append((q,w))
        if hits:
            return dict(distance=length,words=hits)
        todo=more
    raise AssertionError("no path under local bound")

def main():
    stock=[producer.normalize(s,tree,5,profile) for s in (initial,changed)]
    end=verifier.model(tree,profile,5)[2]
    merged=[];results=[]
    for start,path,offset,old,stockjoin in zip((initial,changed),stock,(22,25),(3,2),(25,26)):
        state=tuple(path[offset]);rows=[]
        for v,j in ((6,4),(6,old),(4,3),(6,2),(6,4)):
            state=flip(state,v,j);rows.append(list(state))
            assert valid(state,True)
        assert list(state)==path[stockjoin]
        alternative=path[:offset+1]+rows+path[stockjoin+1:]
        assert verifier.path_check(tree,5,profile,alternative,start,end)==1
        merged.append(rows)
        status=dict(admitted=minima(path[offset],False),fixed_rank=minima(path[offset],True),
            stock_join=minima(path[offset],False,path[stockjoin]),alternative_length=len(alternative)-1,
            alternative_states=rows)
        assert status["admitted"]==status["fixed_rank"]
        assert status["admitted"]["distance"]==(3 if old==3 else 1)
        assert len(status["admitted"]["words"])==(2 if old==3 else 1)
        assert status["stock_join"]["distance"]==status["admitted"]["distance"]
        assert len(status["stock_join"]["words"])==1
        results.append(status)
    assert merged[0][1:]==merged[1][1:]
    print(json.dumps(results,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
