"""Score the single missing parent label at each of the three productive siblings."""
from hashlib import sha256
from pathlib import Path
import json
import sys
entry=Path(sys.argv.pop(1))
assert sha256((entry/"test_entry.py").read_bytes()).hexdigest()=="e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0,str(entry))
from test_entry import left, native, packed, menu, update
def completions(state):
    return {tuple(sorted(t.items())) for t in native["completions"](packed(state))}
def score(state):
    old=completions(state)
    out={}
    for child in (1,6,10):
        missing=state[7] & ~state[child]
        if not missing: continue
        assert missing.bit_count()==1
        if (child,missing) not in menu(state,31):
            out[child]={"gain":missing,"allowed":False}
            continue
        new=completions(update(state,(child,missing)))
        assert old <= new
        out[child]={"gain":missing,"allowed":True,"compatible_after":len(new),"added":len(new-old)}
    return {"compatible_before":len(old),"candidates":out}
print(json.dumps({"initial":score(left),"after_site10":score(update(left,(10,4)))},indent=2))
