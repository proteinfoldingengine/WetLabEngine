"""All frames from the source-fork start, plus same-prefix admissible controls."""
from collections import Counter
from itertools import permutations
import json
from independent import reconstruct
from replay import outer, raw, seeded, Q, T, v

start = (0,0,1,2)
focus = (7,7,2,5)
focal_order = (2,3,0,1)
palette = (0,1,2)
factual, _, _, endpoint = reconstruct(start, focal_order, palette)
prefix = factual[:5]
def site_words(seq):
    return tuple(tuple(e for e in seq if (e//2)%10==s) for s in range(10))

def stock():
    stats = {}
    cases = []
    for order in permutations(range(4)):
        for pal in permutations(range(3)):
            word, frames, events, end = reconstruct(start, order, pal)
            assert outer(start,order,pal,False)[0] == word
            for step, rows in enumerate(frames):
                if rows != focus or any(e in (4,6) for e in word[:step]):
                    continue
                suffix = word[step:]
                losses = [i+1 for i,e in enumerate(suffix) if e in (4,6)]
                receipts = [i+1 for i,e in enumerate(suffix) if e==9]
                case = dict(order=order,pal=pal,step=step,prefix=word[:step].hex(),
                            suffix=suffix.hex(),end=end,losses=losses,receipts=receipts)
                cases.append(case)
                filters = {'all':True,'palette':pal==palette,
                           'local':site_words(word[:step])==site_words(prefix),
                           'local_palette':site_words(word[:step])==site_words(prefix) and pal==palette,
                           'global':word[:step]==prefix,'global_palette':word[:step]==prefix and pal==palette,
                           'endpoint':end==endpoint}
                for k,yes in filters.items():
                    if not yes: continue
                    c=stats.setdefault(k,Counter())
                    c.update(frames=1,immediate_original=int(bool(losses and losses[0]==1)),
                             eventual_original=int(bool(losses)), receipt=int(bool(receipts)),
                             receipt_before_original=int(bool(receipts and (not losses or receipts[0]<losses[0]))),
                             both_originals_survive=int(not losses))
    return dict(stats=stats,cases=cases)

def controls():
    tree=(Q,T)
    ranks=[2,3,2]
    initial=raw([range(5),range(3),*[(z,) for z in start],(3,4),(3,),(4,),(3,)],range(5))
    swap=bytes([10,9]) # physical -0@5, +0@4
    undo=lambda word: bytes(e^1 for e in reversed(word))
    out={}
    for name,order,word in [('stock_endpoint',focal_order,prefix+swap+undo(swap)+factual[5:]),
                            ('originals_retained',tuple(range(4)),prefix+swap+undo(swap)+undo(prefix))]:
        # Check the exact goal of the original verifier under the relevant child presentation.
        sites=(0,1,*(2+i for i in order),6,7,8,9)
        path=seeded(initial,word,10)
        ordered=[[sum(1<<j for j,i in enumerate(sites) if col&(1<<i)) for col in state] for state in path]
        goal=v.model(tree,ranks,5)[2]
        peak=v.path_check(tree,5,ranks,ordered,ordered[0],goal)
        assert ordered[-1]==goal and peak==1
        assert all((state[0]&12)==12 for state in path[:8])
        assert path[7][0]&(1<<4)
        if name=='originals_retained': assert all((state[0]&12)==12 for state in path)
        out[name]=dict(word=word.hex(),peak=peak,endpoint=path[-1])
    # Supplemental sharpness checks: keep the receipt and either original through return.
    for survivor,donor in ((2,3),(3,2)):
        # After swap the four rows are (012,012,01,2).
        deletes = [(donor,0),(survivor,1),(survivor,2),(donor,2),(4,1)]
        word = prefix + swap + bytes(2*(10*x+s) for s,x in deletes)
        order = (survivor,4,donor,5)
        sites = (0,1,*order,6,7,8,9)
        path = seeded(initial,word,10)
        ordered = [[sum(1<<j for j,i in enumerate(sites) if col&(1<<i))
                    for col in state] for state in path]
        goal = v.model(tree,ranks,5)[2]
        peak = v.path_check(tree,5,ranks,ordered,ordered[0],goal)
        assert ordered[-1]==goal and peak==1
        assert all(state[0]&(1<<survivor) for state in path)
        assert all(state[0]&(1<<4) for state in path[7:])
        assert path[7][0]&(1<<donor) and not path[8][0]&(1<<donor)
        out['retain_4_and_'+str(survivor)]=dict(word=word.hex(),peak=peak,endpoint=path[-1])
    return out
if __name__=='__main__':
    print(json.dumps(dict(stock=stock(),controls=controls()),sort_keys=True,indent=2))
