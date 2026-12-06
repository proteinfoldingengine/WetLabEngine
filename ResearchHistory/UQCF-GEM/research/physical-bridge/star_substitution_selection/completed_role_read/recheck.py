"""Read the certificate directly and verify the two prediction counts using explicit grade pushes."""
import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

L=()
T=(L,L,L)
A=(T,L,L)
SHAPES={"A":A,"F":(T,T,L),"G":(T,T,T),"H":(A,T,(L,L)),"J":((T,L),(L,T),T)}

def layout(t):
    children=[]
    parent={}
    def add(sub):
        root=len(children)
        children.append([])
        for s in sub:
            v=add(s)
            children[root].append(v)
            parent[v]=root
        return root
    add(t)
    return children,parent

def supports(raw,n):
    return [set(j for j,mask in enumerate(raw) if mask&(1<<v)) for v in range(n)]

def scan(cert):
    data=cert.read_bytes()
    assert hashlib.sha256(data).hexdigest()=="374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9"
    cnt=Counter()
    for case in json.loads(gzip.decompress(data))["cases"]:
        spec=case["spec"]
        ch,parents=layout(SHAPES[spec["tree"]])
        n=len(ch)
        path=case["path"]
        initial=supports(path[0],n)
        final=supports(path[-1],n)
        targets=iter(spec["q"])
        parents_of_interest=[]
        for p,children in enumerate(ch):
            if children and next(targets)==len(children):
                assert sum(map(len,(initial[v] for v in children)))==len(set.union(*(initial[v] for v in children)))
                parents_of_interest.append(p)
        mass=[[int(j in row) for row in initial] for j in range(spec["k"])]
        previous=None
        for i,raw in enumerate(path):
            if i:
                a,b=path[i-1],raw
                cols=[j for j,(left,right) in enumerate(zip(a,b)) if left!=right]
                j,=cols
                diff=a[j]^b[j]
                assert diff.bit_count()==1
                v=diff.bit_length()-1
                previous=(j,v) if v != 0 and a[j]>b[j] else None
                if previous:
                    mass[j][parents[v]]+=mass[j][v]
                    mass[j][v]=0
            rows=supports(raw,n)
            for p in parents_of_interest:
                cs=ch[p]
                if any(len(rows[v])!=len(final[v]) for v in cs):
                    continue
                tally=Counter(label for v in cs for label in rows[v])
                duplicated=[j for j,k in tally.items() if k>1]
                if len(duplicated)!=1 or tally[duplicated[0]]!=2:
                    continue
                shared,=duplicated
                pair=[v for v in cs if shared in rows[v]]
                absent=rows[p]-tally.keys()
                cnt["one_overlap"]+=1
                if previous and previous[0] in absent and previous[1] in pair:
                    t=next(v for v in pair if v!=previous[1])
                    label=previous[0]
                    expected=list(raw)
                    expected[label]|=1<<t
                    assert i+1<len(path) and path[i+1]==expected
                    cnt["signed_matches"]+=1
                carrying=[v for v in pair if mass[shared][v]>0]
                if len(absent)!=1 or len(carrying)!=1:
                    continue
                dest,=carrying
                label,=absent
                expect=list(raw)
                expect[label]|=1<<dest
                assert i+1<len(path) and path[i+1]==expect
                cnt["static_matches"]+=1
                # A wrong receiver must disagree with the actual complete next table.
                other,=(v for v in pair if v!=dest)
                wrong=list(raw)
                wrong[label]|=1<<other
                assert wrong!=path[i+1]
                cnt["rejected_exchanged_receiver"]+=1
    return cnt

if __name__=="__main__":
    directory=Path(sys.argv[1])
    print(json.dumps(scan(directory/"evidence/science/scientific/CERTIFICATE.json.gz"),indent=2,sort_keys=True))
