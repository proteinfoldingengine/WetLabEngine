"""Test existing entry points; the grade audit never writes to the normalizer."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
import sys

from p1_joint_grade_reader_boundary import load
from v1653_unique_grade_repair import candidates, matched_entry, updated
from v1653_return_joint_grade import archive, basis, checked, members, read
from v1653_stock_arrival_pair import binary, leaf, producer, verifier, edit_stream

reader = load('archived_overlap_reader',checked('v16.23-overlap-descent',
                                              'b18f52109ccff9c7dc77542d3b8f3e5d5989102a'))
structural = load('archived_atomic_trigger',checked('v16.26-consistency-increment-law',
                                                   'c10ac57f988a439144e21898bd2b33ece0838a9b'))
verify_file = archive/'v16.26-consistency-increment-law'/'verify.py'
raw = verify_file.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == '91cd1e507e955683e744fbdbb0745cac19d66cb3'
atomic_verifier = load('archived_atomic_verifier',verify_file)
observed_files = {m.__file__:name for name,m in (
    ('worker',producer),('reader',reader),('structural',structural))}


def observed(fn,*args):
    calls = Counter()
    changes = []
    def observe(frame,event,_):
        if event != 'call':
            return
        module = observed_files.get(frame.f_code.co_filename)
        if module is None:
            return
        name = frame.f_code.co_name
        calls[module,name] += 1
        if (module,name)==('worker','change'):
            f = frame.f_locals
            changes.append((tuple(f['current']),f['c'],f['j'],f['add']))
    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        result = fn(*args)
    finally:
        sys.setprofile(previous)
    return result,calls,changes


def reader_call(parents,views,values):
    try:
        return reader.glue_many(parents,views,values,positive=True)
    except ValueError as exc:
        assert exc.args==('incompatible overlap sources',)
        return None


def run(reverse):
    types = [binary,(leaf,leaf,leaf)]
    if reverse:
        types.reverse()
    tree = (((binary,*types),leaf,leaf,leaf),leaf,leaf,leaf)
    q = [1,1,1,2,1,1]
    nodes,par,_ = verifier.topology(tree)
    parents = tuple(par.get(i,-1) for i in nodes)
    n = len(nodes)
    donors = nodes[2][1:]
    by_shape = {len(nodes[d]):d for d in donors}
    names = {by_shape[2]:'binary',by_shape[3]:'ternary'}
    h = [(1<<n)-1-(1<<5),1,47,3]
    reference = producer.normalize(h,tree,4,q)
    target = verifier.model(tree,q,4)[2]
    full = h[:]
    full[2] |= sum(1<<d for d in donors)
    visits = [i for i,s in enumerate(reference) if s==full]
    assert len(visits)==4
    probe = visits[3]
    edits = edit_stream(reference)
    options = list(candidates(tree,full,q))
    views = tuple(members(row,n) for row in full)
    flags = []
    for (v,j,gain),_,_ in options:
        if gain:
            continue
        result = structural.atomic(parents,views,j,v)
        atomic_verifier.verify_atomic(result)
        flags.append((v,j,result['trigger']))
    assert {(v,j) for v,j,_ in flags}=={(1,3)} | {(d,2) for d in donors}
    assert all(not flag for _,_,flag in flags)

    sources = {'root':basis(n,0),'parent':basis(n,2),'binary':basis(n,by_shape[2]),
               'ternary':basis(n,by_shape[3]),
               'both':tuple(Fraction(1,2) if v in donors else 0 for v in nodes)}
    arms = {}
    reference_ops = None
    fixed_receiver_inputs = None
    for label,source in sources.items():
        path,calls,ops = observed(producer.normalize,h,tree,4,q)
        assert path==reference and verifier.path_check(tree,4,q,path,h,target)==0
        assert calls['worker','normalize']>1 and calls['worker','change']>0
        assert set(k[0] for k in calls)=={'worker'}
        if reference_ops is None:
            reference_ops = ops
        assert ops == reference_ops
        carried = read(tree,path,source,range(len(path)))
        accepted = []
        for i,frame in enumerate(path):
            local = tuple(members(row,n) for row in frame)
            weights = tuple(tuple(row[v] for v in view)
                            for row,view in zip(carried[i][1],local))
            answer,reader_calls,_ = observed(reader_call,parents,local,weights)
            assert reader_calls['reader','glue_many']==1 and reader_calls['reader','glue']>=1
            assert set(k[0] for k in reader_calls)=={'reader'}
            assert answer==carried[i][0]
            accepted.append(answer is not None)
        single = label in ('binary','ternary')
        if label in ('binary','ternary','both'):
            assert not accepted[probe]
            assert not any(accepted[43:]) and len(path)==104
            # Find the next accepting frame after the probe; the final rejection
            # is a later episode and is reported separately.
            recovery = next(i for i in range(probe+1,len(path)) if accepted[i])
            assert edits[recovery-1][2] is False
        else:
            assert accepted[probe]
            if label=='root':
                assert all(accepted)
            recovery = None
        if label!='root':
            receiver_inputs = [(carried[i][1][1],carried[i][1][2],carried[i][1][3]) for i in range(probe+1)]
            if fixed_receiver_inputs is None:
                fixed_receiver_inputs = receiver_inputs
            assert fixed_receiver_inputs == receiver_inputs
            assert all(row[1] == basis(n,2) for row in receiver_inputs)
        if single:
            cuts = [e for e,a,_ in options if updated(parents,full,carried[probe][1],e,a)==source]
            expected = next(d for d in donors if names[d]==label)
            assert cuts==[(expected,2,False)]
            assert edits[recovery-1]==cuts[0]
        if label=='both':
            assert not any(updated(parents,full,carried[probe][1],e,a) is not None
                           for e,a,_ in options)
        assert edits[probe]==(donors[0],2,False)
        arms[label] = dict(reader_accepts_at_probe=accepted[probe],actual_first_cut=names[donors[0]],
                           edits_to_compatible=recovery-probe if recovery is not None else None,
                           terminal_reader_accepts=accepted[-1])
    assert all(read(tree,reference,sources[key],[probe])[probe][1][2]==basis(n,2)
               for key in ('binary','ternary','both'))
    return dict(first_branch=names[donors[0]],probe=probe,
                primitive_edits=len(edits),terminal_frame=len(reference)-1,
                cross_calls_between_worker_and_grade_reader=0,
                structural_triggers_on_legal_losses=flags,arms=arms)


if __name__=='__main__':
    positive = structural.atomic((-1,0,0),((0,1,2),(0,1),(0,2)),0,2)
    atomic_verifier.verify_atomic(positive)
    assert positive['trigger'] is True and positive['delta_h']==1
    print(json.dumps(dict(original_18_site=matched_entry(),
                          structural_trigger_positive_control=positive['trigger'],
                          presentations=[run(False),run(True)]),indent=2))
