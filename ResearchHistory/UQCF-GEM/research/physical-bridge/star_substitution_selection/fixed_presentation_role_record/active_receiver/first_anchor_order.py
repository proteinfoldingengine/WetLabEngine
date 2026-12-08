"""Observe the first original ternary anchor append in the binary-parent control."""
from collections import Counter
from itertools import permutations, product
import json
import sys

from descendant_delivery import producer, verifier


def run():
    totals=Counter()
    examples={}
    for order,a,t,roles in product(permutations('AT'),permutations(('a1','a2')),
                                   permutations(('t1','t2','t3')),permutations(range(4))):
        branches={'A':(((),()),['A',*a]),'T':(((),(),()),['T',*t])}
        tree=tuple(branches[x][0] for x in order)
        names=['R']+sum((branches[x][1] for x in order),[])
        h=dict(R='0123',A='01',a1='0',a2='0',T='23',t1='2',t2='2',t3='3')
        start=[sum(1<<n for n,name in enumerate(names) if str(z) in h[name]) for z in roles]
        q=verifier.profile_check(tree,4,start)
        _,_,end=verifier.model(tree,q,4)
        anchors=[]
        def observe(frame,event,callee):
            if (event!='c_return' or frame.f_code is not producer._normalize.__code__
                    or getattr(callee,'__name__',None)!='append'):
                return
            obj=getattr(callee,'__self__',None)
            loc=frame.f_locals
            if obj is not loc['trace'] or obj[-1]['kind']!='anchor':
                return
            ancestor=frame.f_back
            while ancestor and ancestor.f_code is not producer._normalize.__code__:
                ancestor=ancestor.f_back
            assert ancestor and ancestor.f_locals['t']==tree and loc['t']==((),(),())
            outer=ancestor.f_locals
            anchor_label=roles[outer['labels'][obj[-1]['label']]]
            anchors.append((len(outer['path'])-1,anchor_label))
        prior=sys.getprofile()
        try:
            sys.setprofile(observe)
            path=producer.normalize(start,tree,4,q)
        finally:
            sys.setprofile(prior)
        verifier.path_check(tree,4,q,path,start,end)
        (cut,label),=anchors
        assert label==2
        retired=[0]*4
        positive=[]
        for before,after in zip(path[:cut],path[1:cut+1]):
            z,=[j for j in range(4) if before[j]!=after[j]]
            delta=before[z]^after[z]
            if before[z]&delta:
                if start[z]&delta and not retired[z]&delta:
                    positive.append((names[delta.bit_length()-1],roles[z]))
                retired[z]|=delta
        assert bool(positive)==(order[0]=='A')
        if order[0]=='T':
            assert cut==0
        totals[order[0],cut,len(positive)]+=1
        examples.setdefault((order[0],tuple(positive)),dict(order=order,roles=roles,
                            anchor_after_edits=cut,positive=positive))
    return dict(distribution=[dict(first_child=x,edits_before_anchor=n,positive_cuts=p,count=c)
                for (x,n,p),c in sorted(totals.items())],example_outcomes=list(examples.values()))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
