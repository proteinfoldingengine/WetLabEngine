"""Suppress only the remembered value at the original same-slot read in case 5894."""
import json
import sys
from peer import admission,intervene
from slot import cases,chain,physical,producer,verifier

def same_slot(case):
    spec=case["spec"]
    counter=0
    stash=None
    read=None
    def observe(f,event,arg):
        nonlocal counter,stash,read
        if event!="call" or f.f_code.co_filename!=producer.__file__:
            return
        if f.f_code.co_name=="replace":
            loc=f.f_locals
            frames=chain(f)
            i=loc["i"]
            old,site=physical(frames,loc["flat"][i],loc["owner"][i])
            _,p=physical(frames,0,0)
            if (p,site,i)!=(7,8,0):
                return
            counter+=1
            if counter==2:
                stale=next(j for j in frames[0].f_locals["P"] if physical(frames,j,0)[0]==4)
                assert old==3
                flat=loc["flat"]
                stash=(f,flat,i,flat[i])
                flat[i]=stale
        elif f.f_code is producer.replace_role.__code__ and stash and f.f_back is stash[0]:
            _,flat,i,actual=stash
            loc=f.f_locals
            frames=chain(f)
            read=[physical(frames,loc[k],loc["child"])[0] for k in ("x","y")]
            flat[i]=actual
            stash=None
    previous=sys.getprofile()
    try:
        sys.setprofile(observe)
        try:
            path=producer.normalize(case["start"],verifier.SHAPES[spec["tree"]],spec["k"],spec["q"])
            error=None
        except producer.ConstructionFailure as exc:
            path=exc.path
            error=str(exc.original)
    finally:
        sys.setprofile(previous)
        if stash:
            _,flat,i,actual=stash
            flat[i]=actual
    assert read==[4,4]
    assert path[:35]==case["path"][:35]
    return dict(stale_arguments=read,cause=error,first_invalid_frame=admission(case,path),
                verified_endpoint=path[-1]==case["path"][-1] and error is None and admission(case,path) is None,
                factual_next=case["path"][35],alternative_next=path[35] if len(path)>35 else None,
                common_input=path[34],emitted_edits=len(path)-1)

def main():
    corpus=cases()
    case=corpus[86]
    alt,err=intervene(case,2,0,1)
    assert err is None and alt[:23]==case["path"][:23] and alt[23]!=case["path"][23]
    q=case["spec"]["q"]
    peaks=verifier.path_check(verifier.SHAPES["A"],4,q,alt,case["start"],case["path"][-1])
    return dict(case5894=same_slot(corpus[5894]),case86=dict(factual_from_frame18=case["path"][18:],
                 alternative_from_frame18=alt[18:],peaks=peaks))

if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
