"""Compare maximal and nonmaximal copy actions of the original normalizer on fixed trees."""
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys,json
entry=Path(sys.argv.pop(1))
assert sha256((entry/"test_entry.py").read_bytes()).hexdigest()=="e20073467e7d6ecfdc535dd1c6b2ff52a870509ca66eb5230f49342c33d48c67"
sys.path.insert(0,str(entry))
from test_entry import native, packed, menu, left, producer, encode, update

classes=set(left)
maximal={v for v in classes if not any(v!=p and v&p==v for p in classes)}
copies={e for e in menu(left,31) if e[1]>0 and left[e[0]]|e[1] in classes}
good={e for e in copies if (left[e[0]]|e[1]) in maximal}
bad=copies-good
assert good=={(10,4),(6,1)} and bad=={(5,2)}
def inspect(idx,t,cols,q,rev):
    try:path=producer.normalize(cols,t,5,q,order=list(reversed(range(5))) if rev else None)
    except producer.ConstructionFailure as e:path=e.path
    state=left
    edits=[]
    for a,b in zip(path,path[1:]):
        if a==b:continue
        diff=[(idx[j],1<<k if b[k]>>j&1 else -(1<<k)) for k in range(5)
              for j in range(len(idx)) if (a[k]^b[k])>>j&1]
        if len(diff)!=1 or diff[0] not in menu(state,31):break
        e=diff[0]
        state=update(state,e)
        if 31 in state:break
        edits.append(e)
        if len(edits)==2:break
    return edits

counts=Counter()
examples={}
for t in native["completions"](packed(left)):
    runs={}
    for desc in (False,True):
        data=encode(left,t,desc)
        for rev in (False,True):
            path=inspect(*data,rev)
            runs[desc,rev]=path
            counts["runs"]+=1
            if path and path[0] in good:counts["maximal_first"]+=1
            if path and path[0] in bad:counts["lock_first"]+=1
            if set(path)==good:counts["prepared_first_two"]+=1
    categories=set()
    for a,p in runs.items():
        for b,v in runs.items():
            if not (p and v and p[0] in good and v[0] in bad):continue
            change="palette_only" if a[0]==b[0] else "children_only" if a[1]==b[1] else "both"
            for kind in (["first","prepared"] if set(p)==good else ["first"]):
                for key in (kind,kind+"_"+change):
                    categories.add(key)
                    examples.setdefault(key,{"tree":sorted(t.items()),"max_order":a,"max_edits":p,"lock_order":b,"lock_edits":v})
    counts.update(categories)
    counts["trees"]+=1
locked=update(left,(5,2))
assert locked[5]==locked[1] and all(i not in (1,5) for i,b in menu(locked,31))
print(json.dumps({"input":left,"maximal_masks":sorted(maximal),"proper_copy_moves":sorted(copies),
                  "counts":counts,"examples":examples},sort_keys=True,indent=2))
