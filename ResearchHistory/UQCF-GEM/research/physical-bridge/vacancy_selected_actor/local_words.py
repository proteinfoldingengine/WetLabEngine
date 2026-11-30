"""Compare entire one-site words while withholding the transport phase from the readout."""
from collections import Counter, defaultdict
from itertools import groupby, permutations, product
import json
from replay import ID, TIPS, PAL, stock


def word(history,i,anonymous):
    return tuple(k for k,_ in groupby(len(s[i]) if anonymous else s[i] for s in history))


def main():
    tri=list(permutations(ID))
    bi=list(permutations(TIPS))
    panel={(o,m,r,h,w,PAL) for o,m,r,h,w in product(tri,tri,tri,bi,bi)}
    panel.update((ID,ID,ID,TIPS,TIPS,"".join(p)) for p in permutations(PAL))
    seen=defaultdict(lambda:[{},{}])
    differs=Counter()
    for *order,p in sorted(panel):
        a,b=(stock(tuple(order),p,s,wide=True) for s in "ba")
        assert a["end"]==b["end"]
        for i,name in ((1,"W"),(2,"N")):
            for anon in (True,False):
                tag=name+("_size" if anon else "_named")
                words=[word(t["history"],i,anon) for t in (a,b)]
                differs[tag]+=words[0]!=words[1]
                for arm,v in enumerate(words):
                    seen[tag][arm].setdefault(v,(*order,p))
    out={}
    for tag,(active,quiet) in sorted(seen.items()):
        overlap=sorted(set(active)&set(quiet),key=lambda x:(len(x),x))
        witness=None if not overlap else {"word":overlap[0],"active":active[overlap[0]],"quiet":quiet[overlap[0]]}
        out[tag]={"matched_differences":differs[tag],"active_words":len(active),"quiet_words":len(quiet),
                  "words_common_across_presentations":len(overlap),"collision_example":witness}
    return {"panel":len(panel),"word_results":out}


if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
