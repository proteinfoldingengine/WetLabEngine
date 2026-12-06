"""Rank-preserving commutation of the two steps around the archived full-palette barrier."""
import json
from v1653_live_frame import TREE, PROFILE, R, FIRST, SECOND, PEER, initial_state, origin_states
from v1653_stock_arrival_pair import producer, verifier, edit_stream

def test(k):
    start=initial_state(k,True)
    stock=producer.normalize(start,TREE,k,PROFILE)
    end=verifier.model(TREE,PROFILE,k)[2]
    assert edit_stream(stock)[2:4]==[(PEER,1,True),(R,2,False)]
    mid=stock[2].copy()
    mid[2]^=1<<R
    alternate=stock[:3]+[mid]+stock[4:]
    for path in (stock,alternate):
        assert verifier.path_check(TREE,k,PROFILE,path,start,end)==0
    assert edit_stream(alternate)[2:4]==[(R,2,False),(PEER,1,True)]
    sites=(R,4,PEER,6)
    def full(path):
        return [i for i,state in enumerate(path) if all(m&(1<<v) for m in state for v in sites)]
    assert full(stock)==[3] and full(alternate)==[]
    def word(p,site_set): return [e for e in edit_stream(p) if e[0] in site_set]
    assert all(word(stock,{v})==word(alternate,{v}) for v in range(7))
    assert word(stock,{R,FIRST,SECOND})==word(alternate,{R,FIRST,SECOND})
    a,b=[origin_states(TREE,p) for p in (stock,alternate)]
    assert a[4:]==b[4:]
    def own(s): return tuple(tuple(row[i] for i in (R,FIRST,SECOND)) for row in s)
    assert own(a[2])==own(a[3])
    return dict(palette=k,stock_full=full(stock),alternate_full=full(alternate),
                local_word=word(stock,{R,FIRST,SECOND}),length=len(stock)-1)

print(json.dumps([test(k) for k in range(4,33)],indent=2))
