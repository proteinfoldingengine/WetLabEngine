"""General ordered endpoint event/no-event collision: unchanged stock M5.

Three preregistered historic finite cells, original independent verifier;
no source-to-receiver read or physical claim.
"""
from pathlib import Path
from math import comb
import hashlib
import json
import sys

ROOT=Path(__file__).resolve().parents[3]/"demos/v16.54-parent-support-connectivity"
BLOBS={
  "model.py":"a4a6407990c36084ab3b6e8e7da9022a4f9d63a8",
  "mechanisms.py":"ab3541cba29d5e1ebd4fe6c56128daf020c1a81f",
  "verifier.py":"e19999dfd46cd134d8191a59da7b8bf2cdb74b43",
}

def gitblob(p):
    data=p.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def check_case(mechanisms,verifier,n,h):
    k=2*n;q=2*(n-h+1)
    d=comb(n-1,h-2)
    unbalanced_sizes=[n-1,n+1];balanced_sizes=[n,n]
    old=mechanisms.group_core(mechanisms.group_parts(unbalanced_sizes),h,False)
    even=mechanisms.group_core(mechanisms.group_parts(balanced_sizes),h,False)
    assert len(old)==comb(n-1,h)+comb(n+1,h)
    assert len(even)==2*comb(n,h)
    assert len(old)==len(even)+d
    even=even+[list(range(k)) for _ in range(d)]
    assert len(old)==len(even)
    inputs=[old,even]
    sizes=[unbalanced_sizes,balanced_sizes]
    paths=[];records=[]
    for start,widths in zip(inputs,sizes):
        p={'kind':'balance','k':k,'a':[h]*len(start),'q':q,
           'form':'module','sizes':widths,'h':h}
        case={'identity':['M5',p,[sorted(row) for row in start],{}]}
        path,relocs=mechanisms.balance_route(start,p)
        errors=verifier.verify_record(case,mechanisms.result(case,path,{'balancing':relocs}))
        assert not errors,((n,h),widths,errors[:5])
        paths.append(path);records.append(relocs)
    assert old!=even
    assert len(records[0])==1 and len(records[1])==0
    assert records[0][0]['source']==1 and records[0][0]['destination']==0
    assert records[0][0]['label']==n-1
    assert paths[0]!=paths[1]
    assert paths[0][-1]==paths[1][-1]
    # The target really is the *ordered* canonical core plus duplicate edge,
    # not merely equal unlabelled incidence multisets.
    groups=mechanisms.group_parts([n,n])
    canonical=mechanisms.group_core(groups,h,False)
    sorted_target=sorted(canonical+[canonical[0]]*d,
                         key=lambda row:tuple(sorted(row)))
    assert [sorted(row) for row in paths[0][-1]]==[sorted(row) for row in sorted_target]
    return {'n':n,'h':h,'k':k,'q':q,'d_padding':d,'row_count':len(old),
            'relocation_arm_initial_module_sizes':unbalanced_sizes,
            'no_event_arm_initial_module_sizes':balanced_sizes,
            'relocation_arm_edits':len(paths[0])-1,
            'no_event_arm_edits':len(paths[1])-1,
            'relocation_records':len(records[0]),
            'no_event_records':len(records[1]),
            'mover':records[0][0]['label'],
            'ordered_terminal_equal':True,
            'ordered_terminal_first_four':[sorted(row) for row in paths[0][-1][:4]],
            'original_independent_verifier_errors_both':[]}


def main():
    for name,digest in BLOBS.items():
        assert gitblob(ROOT/name)==digest,(name,gitblob(ROOT/name),digest)
    sys.path.insert(0,str(ROOT))
    import mechanisms,verifier
    cells=[(4,3),(5,3),(5,4)]
    rows=[check_case(mechanisms,verifier,*c) for c in cells]
    print(json.dumps({'status':'PASS','source_blobs':BLOBS,
                      'scope':'original stock M5 full ordered outputs; NOT same initial receiver nor physical event',
                      'cells':rows},sort_keys=True,indent=2))

if __name__=='__main__':main()
