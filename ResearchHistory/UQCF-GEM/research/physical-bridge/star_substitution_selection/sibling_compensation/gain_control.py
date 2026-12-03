"""Trace the original receiver read after the sole missing root incidence is gained."""
import hashlib
import json
import sys
from collections import Counter

from common import cases, producer, verifier, originals
from anchor import eligible
from reader import token_replay


def trace_run(state, tree, ranks, watched):
    downstream = []
    child_reads = []
    child_invocations = []
    root_frame = None
    started = False
    production_file = producer.__file__
    def trace(frame, event, arg):
        nonlocal root_frame, started
        if frame.f_code.co_filename != production_file:
            return None
        if frame.f_code is producer._normalize.__code__:
            if root_frame is None:
                root_frame = frame
            if frame is root_frame and event == 'line' and frame.f_lineno == 104:
                started = True
        if started and event in ('call','line','return'):
            downstream.append((frame.f_code.co_name, frame.f_lineno, event))
        if frame.f_code.co_name == 'support' and event == 'return' and frame.f_back is root_frame:
            if frame.f_locals['c'] == watched:
                child_reads.append(tuple(arg))
        if frame.f_code is producer.normalize.__code__ and event == 'call' and frame.f_back is root_frame:
            outer = root_frame.f_locals
            if outer['c'] == watched:
                child_invocations.append((tuple(outer['labels']),tuple(frame.f_locals['state'])))
        return trace

    previous = sys.gettrace()
    try:
        sys.settrace(trace)
        path = producer.normalize(state, tree, len(state), ranks)
    finally:
        sys.settrace(previous)
    assert started and len(child_reads) == len(child_invocations) == 1
    return path, downstream, child_reads[0], child_invocations[0]


def main():
    counts = Counter()
    examples = {}
    for num, case in enumerate(cases()):
        spec = case['spec']
        start = case['start']
        tree = verifier.SHAPES[spec['tree']]
        ch, par, internal = verifier.cached_topology(tree)
        q = spec['q']
        ranks = dict(zip(internal, q))
        if ranks[0] != 1 or not eligible(ch,par,ranks,start):
            continue
        missing = [(j,v) for j, mask in enumerate(start) for v in ch[0] if not mask >> v & 1]
        if len(missing) != 1:
            continue
        j, v = missing[0]
        preheld = start[:]
        preheld[j] |= 1 << v
        a, lines, read, child = trace_run(start,tree,q,v)
        b, lines2, read2, child2 = trace_run(preheld,tree,q,v)
        assert a == case['path'] and a[1:] == b
        assert lines == lines2 and read == read2 == child[0] == child2[0] and j in read
        assert child == child2 and child[1][read.index(j)] == 1
        for path in (a,b):
            verifier.path_check(tree,len(start),q,path,path[0],a[-1])
        counts['paired_reruns'] += 1
        bases, ha = token_replay(a,par)
        augmented, hb = token_replay(b,par)
        assert set(augmented)-set(bases) == {(j,v)} and set(bases) <= set(augmented)
        for aa,bb in zip(ha[1:],hb):
            owners = dict(zip(augmented,bb))
            assert all(owners[t] == site for t,site in zip(bases,aa))
        lost = next((i for i in range(1,len(a)-1) if a[i][j] >> v & 1 and not a[i+1][j] >> v & 1),None)
        record = dict(case=num,shape=spec['tree'],start=start,ranks=q,gained=[j,v],parent=0,
                      support_read=read,child_input=child,downstream_trace_events=len(lines),
                      downstream_trace_sha256=hashlib.sha256(repr(lines).encode()).hexdigest())
        if lost is None:
            counts['never_later_lost'] += 1
            assert hb[-1][augmented.index((j,v))] == v
            tag='retained_at_child'
        else:
            pre = [set(t for t,s in zip(origins,owners) if s==0) for origins,owners in
                   ((bases,ha[lost]),(augmented,hb[lost-1]))]
            post = [set(t for t,s in zip(origins,owners) if s==0) for origins,owners in
                    ((bases,ha[lost+1]),(augmented,hb[lost]))]
            assert pre[0]==pre[1] and post[1]==post[0]|{(j,v)} and (j,v) not in post[0]
            actual=[originals(a,lost,j,v,ch,par),originals(b,lost-1,j,v,ch,par)]
            s=actual[0][1]
            assert actual == [[0,s,s],[1,s,s+1]]
            counts['later_transfers_same_parent_ids_different_original'] += 1
            counts['original_stays_at_root_after_transfer'] += hb[-1][augmented.index((j,v))] == 0
            record.update(loss_frames=[lost,lost-1],typed_source_prior_posterior=actual,identical_parent_prior=sorted(pre[0]),
                          table_at_cut=a[lost],remaining_edits=len(a)-lost-1)
            tag='same_parent_prior_at_loss'
        examples.setdefault(tag,record)
    return dict(counts=counts, examples=examples)


if __name__ == '__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
