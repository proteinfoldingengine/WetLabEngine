"""Same-lineage independent review of the bounded upstream normalizer audit.

This checks frozen producer outputs and exact source semantics. It is not a new
scientific enumeration campaign, an external review, or physical binding.
"""
from pathlib import Path
from itertools import combinations, permutations
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
AUDIT=ROOT.parent/'producer_audit'
NODES=[[1,4,5,6],[2,3],[],[],[],[],[]]
PARENTS={c:p for p,cs in enumerate(NODES) for c in cs}

def cover(rows):
    labels=sorted(set().union(*rows))
    return next(n for n in range(1,len(labels)+1)
                if any(all(set(a)&r for r in rows)
                       for a in combinations(labels,n)))

def validate(path,k,q):
    states=[[set(r) for r in state] for state in path]
    for state in states:
        assert state[0]==set(range(k))
        assert all(r and r<=state[0] for r in state)
        assert all(state[c]<=state[p] for c,p in PARENTS.items())
        deviations=[abs(cover([state[c] for c in NODES[p]])-target)
                    for p,target in zip((0,1),q)]
        assert sum(deviations)<=1
    for state in (states[0],states[-1]):
        assert [cover([state[c] for c in NODES[p]]) for p in (0,1)]==list(q)
    edits=[]
    for a,b in zip(states,states[1:]):
        diff=[(i,x,x in b[i]) for i in range(7) for x in a[i]^b[i]]
        assert len(diff)==1 and diff[0][0]!=0
        edits.append(diff[0])
    return states,edits

def projection(states):
    out=[]
    for state in states:
        roots=[sorted(state[c]) for c in NODES[0]]
        if not out or roots!=out[-1]:out.append(roots)
    return out

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    # Fresh-process reruns in an isolated directory preserve the producer's
    # stored outputs. Exact bytes are compared to the frozen observed files.
    replay=[]
    with tempfile.TemporaryDirectory(prefix='structural-independent-review-') as t:
        target=Path(t)
        for p in AUDIT.glob('*.py'):shutil.copy2(p,target/p.name)
        for script,out in [('check_upstream.py','results.json'),
                           ('check_arity4.py','arity4_results.json')]:
            r=subprocess.run([sys.executable,str(target/script)],cwd=target,
                             capture_output=True,text=True,check=True)
            assert r.stderr==''
            assert (target/out).read_bytes()==(AUDIT/out).read_bytes()
            replay.append({'script':script,'output':out,'sha256':sha(AUDIT/out),
                           'byte_identical':True,'stdout':r.stdout.strip()})

    q2=json.loads((AUDIT/'results.json').read_text())
    q4=json.loads((AUDIT/'arity4_results.json').read_text())
    counts={'paths_independently_guard_checked':0}
    q2boundaries=[]
    for arm,record in q2['matched_controls'].items():
        ends={}
        for mode in ('lift','normalize'):
            path=record[mode]['states']
            states,edits=validate(path,5,(2,2));counts['paths_independently_guard_checked']+=1
            bounds=[(sorted(a[1]),sorted(b[1])) for a,b,e in
                    zip(states,states[1:],edits) if e==(1,4,False)]
            assert len(bounds)==1
            ends[mode]=bounds[0]
            assert record[mode]['original_verifier_errors']==[]
        assert ends['lift']==([2,3,4],[2,3])
        assert ends['normalize']==([0,1,4],[0,1])
        q2boundaries.append({'arm':arm,'boundaries':ends})
    for record in q2['retention_controls']:
        for mode in ('direct_lift','full_normalizer'):
            validate(record[mode]['states'],5,(2,2));counts['paths_independently_guard_checked']+=1

    seen=set();q4summary=[]
    fixed_roots=[[[0,1,5],[2],[3],[4]],[[0,1],[2],[3],[4]]]
    for case in q4['cases']:
        a,b=case['leaf_pair'];seen.add((a,b))
        direct,de=validate(case['direct_lift_path'],6,(4,2))
        normal,ne=validate(case['normalizer_path'],6,(4,2))
        counts['paths_independently_guard_checked']+=2
        assert projection(direct)==projection(normal)==fixed_roots
        assert [e for e in de if e[0] in NODES[0]]==[(1,5,False)]
        assert [e for e in ne if e[0] in NODES[0]]==[(1,5,False)]
        assert direct[-1][1]==normal[-1][1]=={0,1}
        assert normal[-1][2:4]==[{0},{1}]
        if 5 not in (a,b):
            assert direct[-1][2:4]==[{a},{b}]
            assert all(s[2:]==direct[0][2:] for s in direct)
        else:
            spare=({0,1,5}-{a,b}).pop()
            expected=[{spare if x==5 else x} for x in (a,b)]
            assert direct[-1][2:4]==expected
        q4summary.append({'initial_leaf_pair':[a,b],
            'direct_final_leaf_pair':[next(iter(r)) for r in direct[-1][2:4]],
            'normal_final_leaf_pair':[next(iter(r)) for r in normal[-1][2:4]],
            'quiet':5 not in (a,b),'direct_steps':len(de),'normal_steps':len(ne)})
    assert seen==set(permutations((0,1,5),2))
    quiet=[r for r in q4summary if r['quiet']]
    assert len(quiet)==2
    assert sum(r['normal_final_leaf_pair']==r['initial_leaf_pair'] for r in quiet)==1
    assert sum(c['normalizer_matches_direct_path'] for c in q4['cases'])==3

    answer={'status':'PASS','review_class':'same-lineage separate-agent review; not external acceptance',
        'replays':replay,'independent_checks':counts,'q2_fixed_event_boundaries':q2boundaries,
        'q4_complete_six_case_summary':q4summary,
        'original_direct_lift_positive_and_quiet_contract_preserved':True,
        'q2_full_normalizer_preserves_same_complete_event_contract':False,
        'q4_same_actual_parent_event_occurs_in_every_compared_path':True,
        'q4_full_declared_quiet_family_preserved_by_normalizer':False,
        'failed_precondition_counted_as_quiet':False,
        'new_native_event_binding_derived':False,
        'archive_wide_absence_claim':False}
    (ROOT/'structural_review_results.json').write_text(json.dumps(answer,indent=2,sort_keys=True)+'\n')
    print(json.dumps(answer,indent=2,sort_keys=True))

if __name__=='__main__':main()
