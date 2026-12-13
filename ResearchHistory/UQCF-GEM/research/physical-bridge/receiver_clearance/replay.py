"""Whole historical calls and narrowly targeted counterfactuals at the first U lift."""
import json
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DEMOS = HERE.parents[2] / 'demos'
if not DEMOS.is_dir():
    DEMOS = HERE.parent / 'demos'
sys.path.insert(0,str(DEMOS/'v16.53-four-child-boundary'))
import producer as p
import verifier as v

L=()
B=(L,L)
U=(B,L,L,B)
TREE=(L,L,U,((L,L,L),L))
Q=[2,1,2,1,2,2]
ROWS=[(0,1,2),(2,),(2,),(0,1),(0,1),(0,),(1,),(0,),(0,),(0,),(0,),(0,),
      (0,1,2),(0,1),(0,),(1,),(0,),(2,)]


def diagnostic(mode,role):
    # Only the counterfactual copies change. The standard call is imported above.
    source=Path(p.__file__).read_text()
    needle='        for step in root_path[1:]:'
    assert source.count(needle)==1
    hook="""        selected = tree == WATCH and not VISITS
        if tree == WATCH:
            VISITS.append(True)
        if selected and MODE == 'passive':
            assert ROLE not in root_path[0][3] and ROLE not in root_path[-1][3]
            filtered=[]
            for original in root_path:
                row=[set(s) for s in original]
                row[3].discard(ROLE)
                if not filtered or filtered[-1]!=row:
                    filtered.append(row)
            assert len(root_path)-len(filtered)==2
            root_path=filtered
"""
    source=source.replace(needle,hook+needle)
    needle='                current[x]&=~(1<<child)'
    assert source.count(needle)==1
    source=source.replace(needle,"""                if selected and MODE == 'keep' and step is root_path[-1] and i==3 and x==ROLE:
                    SKIPS.append((i,x))
                    continue
"""+needle)
    ns=dict(WATCH=U, VISITS=[], MODE=mode, ROLE=role, SKIPS=[])
    exec(compile(source,'<single-source-control>','exec'),ns)
    return ns


def physical_edits(path,sites,pal):
    result=[]
    for before,after in zip(path,path[1:]):
        [(z,mask)]=[(z,a^b) for z,(a,b) in enumerate(zip(before,after)) if a!=b]
        assert mask.bit_count()==1
        result.append(2*(18*pal[z]+sites[mask.bit_length()-1])+bool(after[z]&mask))
    return bytes(result).hex()


def experiment(pal,reverse_tips,reverse_heads):
    sites=list(range(18))
    if reverse_tips:
        sites[10],sites[11]=11,10
    if reverse_heads:
        sites[1],sites[2]=2,1
    start=[sum(1<<i for i,site in enumerate(sites) if z in ROWS[site]) for z in pal]
    end=v.model(TREE,Q,3)[2]
    def run(worker,initial):
        path=worker(initial,TREE,3,Q)
        peak=v.path_check(TREE,3,Q,path,initial,end)
        return dict(edits=physical_edits(path,sites,pal),peak=peak)
    factual=run(p.normalize,start)
    role=[z for z in pal if z in (0,1)].index(1)
    ns=diagnostic('keep',role)
    kept=run(ns['normalize'],start)
    eligible=bool(ns['SKIPS'])
    assert len(ns['VISITS'])==2 and len(ns['SKIPS'])==int(eligible)
    if not eligible:
        assert kept==factual
    row=dict(palette=pal,tips=reverse_tips,heads=reverse_heads,factual=factual,eligible=eligible)
    if eligible:
        row['kept']=kept
        ns=diagnostic('passive',role)
        row['passive']=run(ns['normalize'],start)
        with_bit=start[:]
        with_bit[pal.index(1)] |= 1<<sites.index(9)
        row['initially_present']=run(p.normalize,with_bit)
    return row


def stock_histories():
    cases=[]
    end=v.model(TREE,Q,3)[2]
    for pal in permutations(range(3)):
        a,b,c=pal
        for A in [*combinations(pal,2),pal]:
            first,second=A[:2]
            for full in (False,True):
                rows=[pal,(a,),(b,),A,(first,second),(first,),(second,),(first,),(first,),
                      A if full else (first,),(first,),(first,),pal,(a,b),(a,),(b,),(a,),(c,)]
                start=[sum(1<<i for i,row in enumerate(rows) if z in row) for z in pal]
                path=p.normalize(start,TREE,3,Q)
                peak=v.path_check(TREE,3,Q,path,start,end)
                codes=bytes.fromhex(physical_edits(path,list(range(18)),pal))
                cases.append(dict(palette=pal,A=A,full=full,peak=peak,steps=len(codes),
                                  digest=sha256(codes).hexdigest()))
    return cases


if __name__=='__main__':
    args=product(permutations(range(3)),(False,True),(False,True))
    print(json.dumps(dict(paired=[experiment(*a) for a in args],stock=stock_histories()),
                     sort_keys=True,separators=(',',':')))
