"""Finite exact controls for the Genesis Pin scope distinction."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
from zipfile import ZipFile
import json
import re
import xml.etree.ElementTree as ET

HERE=Path(__file__).resolve()
FROZEN=Path(".uqcf-hypothesis-freeze")/"ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis"

def frozen_parity(doc, md):
    m=md.read_text()
    body=re.split(r'\n\[\^1\]:',m,1)[0]
    body=re.sub(r'^#+ +','',re.sub(r'\[\^\d+\]','',body),flags=re.M)
    links=set(re.findall(r'\]\((https://[^)]+)\)',m))
    norm=lambda s:' '.join(s.split())
    tag='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    with ZipFile(doc) as f:
        xml=ET.fromstring(f.read("word/document.xml"))
        p=[''.join((e.text or '') if e.tag==tag+'t' else ' ' if e.tag==tag+'br' else '' for e in row.iter())
            for row in xml.iter(tag+'p')]
        rel=ET.fromstring(f.read("word/_rels/footnotes.xml.rels"))
        foot={x.attrib['Target'] for x in rel if 'Target' in x.attrib}
        assert norm('\n'.join(p))==norm(body) and foot==links and len(foot)==9
    return len(p),len(foot)

def diag_action(k,r):
    return tuple(k[i]*r[2*i+j]*k[j] for i,j in product(range(2),repeat=2))
def scale(a,m):return tuple(a*x for x in m)
def trace(m):return m[0]+m[3]

def instrument():
    A=(F(3,5),F(5,13));B=(F(4,5),F(12,13))
    assert all(a*a+b*b==1 for a,b in zip(A,B))
    states=[(h,c,c,1-h) for h,c in product((F(0),F(1,4),F(1,2),F(3,4),F(1)),(F(0),F(1,8),F(-1,4),F(1,2))) if c*c<=h*(1-h)]
    checked=0
    example=[]
    for r in states:
        outcomes=tuple(diag_action(k,r) for k in (A,B))
        pr=tuple(trace(z) for z in outcomes)
        assert trace(r)==sum(pr)==1 and min(pr)>0
        ref=tuple(scale(1/p,d) for p,d in zip(pr,outcomes))
        for rate in (F(1),F(1,2),F(1,8)):
            ops=tuple(scale(rate,d) for d in outcomes)
            idle=scale(1-rate,r)
            p=tuple(trace(q) for q in ops)
            assert sum(p)+trace(idle)==1
            assert tuple(q/sum(p) for q in p)==pr
            assert tuple(scale(1/q,d) for q,d in zip(p,ops))==ref
            assert trace(idle)==1-rate
            checked+=1
            if r==(F(1,2),F(1,8),F(1,8),F(1,2)):
                example.append(dict(nonidle_rate=str(rate),idle=str(trace(idle)),conditioned=[str(x) for x in pr]))
    return dict(exact_states=len(states),checks=checked,example=example)

def symmetry():
    sites=tuple(range(3))
    directed=set(permutations(sites,2))
    gs=list(permutations(sites))
    images=lambda e:{(g[e[0]],g[e[1]]) for g in gs}
    # If all six permutations stabilize the input data, the output may
    # not single out a directed edge; one orbit also permits exact uniform
    # conditional selection with many possible idle weights.
    assert all(images(e)==directed for e in directed)
    assert not any(all((g[e[0]],g[e[1]])==e for g in gs) for e in directed)
    for idle in (F(0),F(1,2),F(7,8)):
        each=(1-idle)/len(directed)
        assert each*len(directed)+idle==1
        assert {e:each for e in directed}=={(g[e[0]],g[e[1]]):each for e in directed for g in gs}
    return dict(directed_edges=len(directed),stabilizer_size=len(gs),fixed_edges=0)

def run():
    p=FROZEN
    if not p.is_dir():p=Path(".")
    a=p/"Genesis_Pin_Working_Hypothesis.docx";b=p/"README.md"
    if not a.is_file():a=p/"hypothesis.docx";b=p/"mirror.md"
    return dict(frozen_word_markdown_parity=frozen_parity(a,b),conditional_control=instrument(),symmetry_control=symmetry())
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
