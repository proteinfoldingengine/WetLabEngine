"""Check the actual numeric producer/consumer calls and exact grade at the switch."""
from fractions import Fraction
from hashlib import sha1
import importlib.util
import json
from pathlib import Path
import sys
from assay import SOURCE, Experiment, edit, packets, verifier
from controls import reentry_tree


def checked_module(name,path,digest):
    raw=path.read_bytes()
    assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==digest
    module_spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(module_spec)
    sys.modules[name]=module
    module_spec.loader.exec_module(module)
    return module


def calculator(dirpath):
    mod=checked_module('pinned_pruning_response',dirpath/'pruning_response.py','937325efc761d988d3cf34eb3378035a610e0773')
    pushes=[]
    reads=[]
    def watch(frame,event,arg):
        if frame.f_code is mod.push.__code__ and event=='return':
            pushes.append(arg)
        if frame.f_code is mod.solve.__code__ and event=='call':
            source=frame.f_locals['J']
            if any(source is output for output in pushes):
                reads.append((len(source),int(source.sum())))
    previous=sys.getprofile()
    try:
        sys.setprofile(watch)
        result=mod.run()
    finally:
        sys.setprofile(previous)
    assert result['case_count']==len(pushes)==len(reads)==4
    return dict(fixed_fixtures=result['case_count'],coarse_solves_receiving_same_array=reads,
                output_fields=sorted(result))


def exact_receipt(path_to_lineage):
    mod=checked_module('pinned_live_lineage',path_to_lineage,'e95e3e978779164dd91f09b80e3389247e6320c2')
    s=[7555,9823,1135]
    tree=reentry_tree
    q=verifier.profile_check(tree,3,s)
    ch,par,_=verifier.topology(tree)
    addresses={0:()}
    for v,children in ch.items():
        for i,c in enumerate(children):
            addresses[c]=addresses[v]+(i,)
    def carrier(sites):
        return mod.Carrier('fixed-tree',tuple(addresses[v] for v in sites))
    summary=[]
    for positive in (True,False):
        prefix=[] if positive else [s,[s[0],s[1],s[2]^(1<<6)]]
        for withheld in (False,True):
            e=Experiment((2,6) if withheld else None,trace_guards=False)
            path=prefix+e.run(tree,s,q)
            assert e.error is None
            tracked,_=packets(path,par)
            grade={v:Fraction(1) for v in ch if s[2]>>v&1}
            hits=[]
            for n,(a,b) in enumerate(zip(path,path[1:]),1):
                j,v,add=edit(a,b)
                if j!=2:
                    continue
                if add:
                    grade[v]=Fraction(0)
                    continue
                source=tuple(t for t in ch if a[j]>>t&1)
                dest=tuple(t for t in ch if b[j]>>t&1)
                amount=grade[v]
                updated=mod.Pruning(carrier(source),carrier(dest)).aggregate([grade[t] for t in source])
                assert amount==len(tracked[n][2])
                after=dict(zip(dest,updated))
                assert after[par[v]]-grade[par[v]]==amount
                grade=after
                if n>len(prefix) and v==6:
                    hits.append([n-len(prefix),int(amount)])
            summary.append(dict(positive=positive,withheld=withheld,focal_stock_cuts=hits))
    return summary


if __name__=='__main__':
    demo=Path(sys.argv[3]) if len(sys.argv)>3 else SOURCE.parent/'v15.56-response-selector-obstruction'
    lineage=Path(sys.argv[4]) if len(sys.argv)>4 else SOURCE.parents[1]/'foundational-closure-verification/lineage.py'
    print(json.dumps(dict(archived_numeric_caller=calculator(demo),typed_P1=exact_receipt(lineage)),
                     sort_keys=True,indent=2))
