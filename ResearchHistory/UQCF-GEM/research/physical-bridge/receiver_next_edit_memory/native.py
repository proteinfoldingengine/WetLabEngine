"""Classify viable native first edits at the marked 29-edit reunion."""
import argparse
import gzip
import json
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "one_loss_remote_receiver_geometry"
sys.path.insert(0,str(PARENT))
import model_run


def solve(folder):
    marked = json.loads((folder/"marked.json").read_text())
    fork = marked["graph"]["branching_example"]
    diag = fork["diagnostic"]
    length = diag["first_meeting_depth"]
    words = [[e["code"] for e in path[:length]] for path in diag["paths"]]
    bits = sorted(words[0])
    assert len(set(bits)) == length and sorted(words[1]) == bits
    start = int(fork["holdings_hex"],16)
    end = start ^ sum(1<<b for b in bits)
    fixture = json.loads(gzip.decompress((PARENT/"results/remote_atomic_receipts.json.gz").read_bytes()))
    names,_,tree = model_run.layout(fixture["tree"])
    palette = fixture["uncut"]["palette"]
    target = fork["target"]

    @lru_cache(maxsize=100000)
    def legal(state):
        columns = [sum(1<<v for v in range(len(names)) if state & (1<<(7*v+j))) for j in range(7)]
        try:
            profile = model_run.verifier.profile_check(tree,7,columns)
        except model_run.verifier.InterfaceNotPreserved:
            return False
        return sum(abs(x-y) for x,y in zip(profile,target)) <= 1

    assert legal(start) and legal(end) and (start^end).bit_count() == length
    def replay(word):
        state = start
        for edit in word:
            state ^= 1<<edit
            if not legal(state):
                return None
        return state

    def classify(prefix):
        current = replay(prefix)
        if current is None:
            return dict(status="inadmissible")
        for i,word in enumerate(words):
            candidate = prefix + [edit for edit in word if edit not in prefix]
            if replay(candidate) == end:
                return dict(status="witness",method="prefix on path "+str(i),edits=candidate)
        exhausted = set()
        expanded = 0
        class Budget(Exception):
            pass
        def search(state):
            nonlocal expanded
            if state == end:
                return []
            if state in exhausted:
                return None
            if expanded >= 100000:
                raise Budget
            expanded += 1
            for edit in bits:
                mask = 1<<edit
                if (state^end) & mask and legal(state^mask):
                    suffix = search(state^mask)
                    if suffix is not None:
                        return [edit]+suffix
            exhausted.add(state)
            return None
        try:
            suffix = search(current)
        except Budget:
            return dict(status="unresolved",expanded=expanded)
        if suffix is None:
            return dict(status="exhausted",expanded=expanded)
        return dict(status="witness",method="subset search",expanded=expanded,edits=prefix+suffix)

    first = []
    for bit in bits:
        v,j = divmod(bit,7)
        first.append(dict(code=bit,site=names[v],label=palette[j],gain=not bool(start&(1<<bit)),
                          **classify([bit])))
    original = [word[0] for word in words]
    squares = [dict(prefix=order,**classify(order)) for order in (original,list(reversed(original)))]
    unrestricted = []
    for code in range(len(names) * 7):
        if legal(start ^ (1 << code)):
            site, slot = divmod(code,7)
            unrestricted.append(dict(code=code,site=names[site],label=palette[slot],
                                     gain=not bool(start & (1 << code))))
    return dict(fork_hex=hex(start)[2:],reunion_hex=hex(end)[2:],target=target,
                hamming=length,first=first,original_first_pair=squares,
                admissible_first_edits_without_endpoint=unrestricted)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("results",type=Path)
    folder = p.parse_args().results
    report = solve(folder)
    (folder/"native.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("Viable first moves",[(r["site"],r["label"],r["gain"]) for r in report["first"] if r["status"]=="witness"])
    print("Two orders",[r["status"] for r in report["original_first_pair"]])
