"""Audit FCV's per-arrow probe continuity without changing the original source.

Run beside original, hash-verified lineage.py and enumerate_cases.py.
Uses original Carrier, Pruning, aggregate, then, rooted_shapes, legal_masks,
and chains. Reconstructs the literal independent probe assignment in
produce_certificates.pruning_data; does not execute full producer/verifier.
"""
import hashlib
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from lineage import Carrier, Pruning
from enumerate_cases import rooted_shapes, legal_masks, chains

PINS = {'lineage.py':'e95e3e978779164dd91f09b80e3389247e6320c2',
        'enumerate_cases.py':'6f2d77d0ceb706acb19cc9adbac0ac6ccded7e65'}
ROOT = Path(__file__).resolve().parent
for name, sha in PINS.items():
    b = (ROOT / name).read_bytes()
    assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest() == sha

# Literal historical fine carriers from verify_certificates.HISTORICAL.
HIST = [
    ((),(0,),(1,),(0,0),(0,1),(1,0),(1,1)),
    ((),(0,),(0,0),(0,1),(0,0,0),(0,0,1)),
    ((),(0,),(1,),(2,),(1,0),(1,1),(2,0)),
    ((),(0,),(1,),(0,0),(0,0,0),(1,0),(1,0,0)),
]

def probe(n):
    # Literal source formula: pruning_data assigns this separately for each arrow.
    return tuple(F(i+1,i+2) for i in range(n))

def audit_instance(tag, keys):
    masks = legal_masks(keys)
    carriers = {m:Carrier(tag,tuple(k for i,k in enumerate(keys) if m&(1<<i))) for m in masks}
    records={}
    for x in masks:
        for y in masks:
            if x&y!=y: continue
            r=Pruning(carriers[x],carriers[y]); xprobe=probe(len(r.fine.keys)); out=r.aggregate(xprobe)
            assert sum(xprobe)==sum(out)
            records[x,y]=(r,xprobe,out)
    counts=Counter();seen=set()
    for seq in chains(masks,(1<<len(keys))-1):
        counts['chain_records']+=1
        for x,y,z in zip(seq,seq[1:],seq[2:]):
            a,ain,aout=records[x,y]; b,bin,bout=records[y,z]; c,cin,cout=records[x,z]
            counts['adjacent_arrow_pairs']+=1
            seen.add((x,y,z))
            # True operator composition with a continuously passed grade.
            assert ain==cin
            assert b.aggregate(aout)==c.aggregate(ain)==a.then(b).aggregate(ain)==cout
            counts['continuous_operator_composition_pass']+=1
            # Independent certificate probes: never assume actual handoff.
            if x==y:
                assert aout==bin
                counts['identity_first_probe_matches']+=1
            else:
                assert sum(aout)>sum(bin)
                assert aout!=bin and bout!=cout
                counts['strict_first_probe_mismatch']+=1
                counts['reset_final_vs_direct_mismatch']+=1
                if y!=z: counts['both_arrows_strict_probe_mismatch']+=1
    counts['distinct_adjacent_arrow_triples']=len(seen)
    counts['distinct_strict_first_triples']=sum(x!=y for x,y,z in seen)
    counts['carrier_records']=len(carriers)
    counts['pruning_records']=len(records)
    return counts

original = [('U1:'+code,k) for code,k in rooted_shapes(5).items()]+[('U2:'+str(i+1),k) for i,k in enumerate(HIST)]
counts=Counter(); transformed=Counter();rows=[]
for tag,keys in original:
    a=audit_instance(tag,keys)
    ren={k:tuple(20-3*t for t in k) for k in keys}
    b=audit_instance(tag,tuple(ren[k] for k in reversed(keys)))
    assert a==b
    counts.update(a);transformed.update(b);rows.append(dict(tag=tag,vertices=len(keys),counts=dict(a)))
assert counts==transformed
X=Carrier('witness',((),(0,),(0,0)));Y=Carrier('witness',((),(0,)));Z=Carrier('witness',((),))
a,b=Pruning(X,Y),Pruning(Y,Z)
x=probe(3);y=a.aggregate(x);reset=probe(2)
witness=dict(fine_probe=x,first_retained=y,second_independent_probe=reset,
             second_independent_output=b.aggregate(reset),continuous_output=b.aggregate(y),
             direct_output=a.then(b).aggregate(x))
assert witness['continuous_output']==witness['direct_output']==(F(23,12),)
assert witness['second_independent_output']==(F(7,6),)
print(json.dumps(dict(source_pins=PINS,scope='FCV original enumeration; exact inherited aggregate and composition; literal per-arrow probe formula',original_instances=len(original),relabeled_instances=len(original),original_counts=dict(counts),relabeled_counts=dict(transformed),witness=witness,per_instance=rows,native_bridge_status='NOT_DERIVED',gemini_called=False),default=str,indent=2,sort_keys=True))
