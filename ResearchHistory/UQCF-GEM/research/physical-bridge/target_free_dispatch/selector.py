"""Remove the target read at the reorder entry; test a minimal inherited selector."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from unittest.mock import patch
from pathlib import Path
import json
import sys

from dispatch import code
from exchange import mechanisms, universe, verifier, StockPath
from archive import ARCHIVES, EVIDENCE


def interpret(prepared, lookup):
    """Decode an admitted guard target at handoff, requesting a selector only if needed."""
    n = len(prepared)//2
    head, guard = prepared[:n], prepared[n:]
    palette = frozenset.union(*guard,*head)
    h = len(guard[0])
    (offset, disjoint), = [(i,row) for i,row in enumerate(head) if row != palette]
    active = frozenset.union(*guard)
    assert active.isdisjoint(disjoint) and len(disjoint)==h and len(guard)==comb(len(active),h)
    k = len(palette)
    assert palette == set(range(k)) and active == palette - disjoint
    if active == set(range(k-h)):
        ordered = sorted(guard,key=lambda row:sorted(row))
    else:
        assert active==set(range(h,k))
        ordered = sorted(guard,key=lambda row:sorted(k-1-x for x in row))
    base = tuple(ordered) + (disjoint,) + (palette,)*(n-1)
    if offset:
        start = (2*n-offset)%(2*n)
    else:
        start = base.index(prepared[lookup()])
    return base[start:] + base[:start]


def replay(case, mode, override=None):
    original = StockPath.reorder
    calls = []
    def substitute(route, unused_target):
        caller = sys._getframe(1)
        assert caller.f_code is mechanisms.guards.__code__
        rows = route.last
        order = caller.f_locals["order"]
        used = []
        def read_slot():
            slot = order.index(0) if override is None else override
            used.append(slot)
            return slot
        if mode=="assignment":
            rebuilt = [None]*len(rows)
            for row,position in zip(rows, order,strict=True):
                rebuilt[position] = row
        else:
            rebuilt = interpret(rows,read_slot)
        calls.append(dict(slot=used,target=tuple(rebuilt)))
        return original(route,rebuilt)
    with patch.object(StockPath,"reorder",substitute):
        record = mechanisms.produce(case)
    capture, = calls
    return record,capture


def key(c):
    _,p,_,ch = c["identity"]
    return p["h"],p["q"],ch["shift"],ch["reversal"]


def archive_lines(paths):
    from gzip import GzipFile
    from hashlib import sha256
    from io import BytesIO
    from zipfile import ZipFile
    bound = {}
    for (shard,(archive_hash,member_hash)),path in zip(ARCHIVES.items(),paths,strict=True):
        assert sha256(path.read_bytes()).hexdigest()==archive_hash
        with ZipFile(path) as z:
            member=z.read("scientific/RECORDS.jsonl.gz")
        assert sha256(member).hexdigest()==member_hash
        fam="M6" if shard==6 else "M9"
        marker=('"identity":["'+fam+'"').encode()
        with GzipFile(fileobj=BytesIO(member)) as rows:
            for row in rows:
                if marker not in row:
                    continue
                native=json.loads(row)
                if native["identity"][0]==fam and native["status"]=="PASS":
                    bound[(fam,*key(native))]=sha256(row).hexdigest()
    assert len(bound)==96
    return bound


def main(paths):
    from hashlib import sha256
    ledger=archive_lines(paths)
    totals=Counter()
    strata=[]
    crossed=[]
    for h,q in product((2,3),(3,4)):
        n=comb(h+q-2,h)
        classes=defaultdict(list)
        by_key={}
        for shift,rev in product(range(2*n),(0,1)):
            case=universe.guard_case(h,q,2*n,shift,rev,"M9")
            base=mechanisms.produce(case)
            assert not verifier.verify_record(case,base)
            parent=base["facts"]["parent_record"]
            assert sha256(code(parent)+b"\n").hexdigest()==ledger[("M6",h,q,shift,rev)]
            totals["byte_matched_archived_M6"]+=1
            if (shift,rev)==(1,1):
                assert sha256(code(base)+b"\n").hexdigest()==ledger[("M9",h,q,shift,rev)]
                totals["byte_matched_archived_M9"]+=1
            for mode in ("assignment","one_slot"):
                altered,reads=replay(case,mode)
                assert altered==base
                assert [sorted(row) for row in reads["target"]]==case["identity"][3]["target"]
                totals[mode+"_exact_records"]+=1
            target_slot=parent["facts"]["target_order"].index(0)
            p=parent["facts"]["coexist_end"]
            t=base["facts"]["parent_boundaries"][p]
            endpoint=code(base["path"][p])
            classes[endpoint].append((shift,rev,reads["slot"]))
            by_key[(shift,rev)]=(target_slot, base, case, t)
            totals["runs_reading_one_slot" if reads["slot"] else "runs_reading_no_slot"]+=1
        for members in classes.values():
            if len(members)==1:
                assert not members[0][2]
            else:
                assert len(members)==n+1 and len({m[2][0] for m in members})==n+1
        strata.append(dict(h=h,q=q,class_sizes=sorted(len(c) for c in classes.values())))
        for rev in (0,1):
            # Use a single real caller and hold its complete prefix and actual target fixed.
            # The substituted value is the only changed read in the alternate decoder.
            _,fixed,case,t=by_key[(0,rev)]
            count=0
            for shift in [0,*range(n,2*n)]:
                slot,comparison,_,u=by_key[(shift,rev)]
                assert t==u and fixed["nested_path"][:t+1]==comparison["nested_path"][:u+1]
                alternative,_=replay(case,"one_slot",override=slot)
                assert alternative["identity"]==fixed["identity"]
                assert alternative["nested_path"]==comparison["nested_path"] and alternative["path"]==comparison["path"]
                if shift!=0:
                    assert alternative["nested_path"]!=fixed["nested_path"]
                if rev==0:
                    p=fixed["facts"]["parent_record"]["facts"]["coexist_end"]
                    prepared=fixed["path"][p]
                    assert prepared[slot:]+prepared[:slot]==comparison["identity"][3]["target"]
                count+=1
            crossed.append(dict(h=h,q=q,reverse=rev,slot_values=count,actual_donor_commands=count-1))
    return dict(totals=totals,current_parent_table_classes=strata,substitutions=crossed)


if __name__=="__main__":
    paths=[Path(p) for p in sys.argv[1:]] or [EVIDENCE / f"shard-{s}/original.zip.part0000" for s in ARCHIVES]
    print(json.dumps(main(paths), indent=2,sort_keys=True))
