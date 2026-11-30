"""Compare single-site interventions with the archived leaf and label orders fixed."""
from collections import Counter, defaultdict
from itertools import combinations
import gzip
import hashlib
import json
from replay import ARCHIVE, cover, edit, producer, show, verifier


def compare(entry):
    m=entry["m"]
    graph=entry["graph"]
    audit=verifier.verify({"schema":1,"domain":[[m,3]],"entries":[entry]},domain=((m,3),))
    assert not audit["construction_failures"] and not audit["classification_failures"]
    states=graph["states"]
    rows=[tuple(sum(1<<j for j,z in enumerate(raw) if z & (1<<(v+1))) for v in range(m))
          for raw in states]
    groups=defaultdict(list)
    for rec in entry["normalizations"]:
        ids=rec["path"]
        if len(ids)<3:
            continue
        i=ids[0]
        start,post,then=(rows[x] for x in ids[:3])
        s,b,direction=edit(start,post)
        dst,label,sign=edit(post,then)
        if direction!=-1 or sign!=1 or label!=b:
            continue
        for c in range(m):
            if c in (s,dst):
                continue
            others=start[:c]+start[c+1:]
            groups[c,others,s,b,rec["q"],ids[-1]].append((dst,i,ids))
    counts=Counter()
    eligibility=Counter()
    best=None
    best_key=None
    for (c,others,s,b,q,end),group in groups.items():
        for x,y in combinations(group,2):
            if (x[0]==s)==(y[0]==s):
                continue
            rb,fw=(x,y) if x[0]==s else (y,x)
            dst=fw[0]
            assert c not in (s,dst)
            r,f=rows[rb[1]],rows[fw[1]]
            assert sum(a!=b for a,b in zip(r,f))==1
            bits=(r[c]^f[c]).bit_count()
            counts[bits]+=1
            def possible(start):
                if start[dst] & (1<<b):
                    return False
                trial=list(start)
                trial[dst]|=1<<b
                return cover(trial)==q
            eligibility[str((possible(r),possible(f)))]+=1
            key=(bits,rb[1],fw[1])
            if best_key is None or key<best_key:
                best_key=key
                def witness(row):
                    _,i,ids=row
                    assert producer.normalize(states[i],m,3,q)==[states[t] for t in ids]
                    return {"archive_id":i,"initial_rows":show(rows[i]),"archived_path":ids,
                            "events":[edit(rows[a],rows[b]) for a,b in zip(ids,ids[1:])]}
                best={"source":s,"receiver":dst,"intervention_site":c,"label":b,"q":q,
                      "canonical_endpoint":show(rows[end]),"rollback":witness(rb),"propagation":witness(fw)}
    return {"archived_starts":len(states),"pairs":sum(counts.values()),"changed_bits":dict(counts),
            "remote_gain_legal_before_by_arm_rollback_then_propagation":dict(eligibility),
            "witness_minimum_bits":best}


if __name__=="__main__":
    data=(ARCHIVE/"evidence/science/scientific/CERTIFICATE.json.gz").read_bytes()
    assert hashlib.sha256(data).hexdigest()=="f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25"
    entries=json.loads(gzip.decompress(data))["entries"]
    print(json.dumps({e["m"]:compare(e) for e in entries if e["k"]==3 and e["m"] in (4,5)},
                     sort_keys=True,indent=2))
