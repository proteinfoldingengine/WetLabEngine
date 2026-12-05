"""Counterexample to replacing the live stock execution state by its membership frame."""
import json
from v1653_stock_arrival_pair import producer, verifier, binary, leaf, edit_stream

tree=(binary,binary,leaf,binary)
profile=[3,2,2,2]
start=[49,81,775,1283,139]
end=verifier.model(tree,profile,5)[2]
full=producer.normalize(start,tree,5,profile)
assert verifier.path_check(tree,5,profile,full,start,end)==1

boundary=full[34]
assert boundary==[55,1291,849,129,257]
assert verifier.profile_check(tree,5,boundary)==profile
continuation=full[34:]
restart_trace=[]
restart=producer.normalize(boundary,tree,5,profile,trace=restart_trace)
for candidate in (continuation,restart):
    assert verifier.path_check(tree,5,profile,candidate,boundary,end)<=1
cw,rw=map(edit_stream,(continuation,restart))
assert (len(cw),len(rw))==(5,19)
assert (cw[0],rw[0])==((8,4,False),(9,1,True))
print(json.dumps(dict(boundary=boundary,continued=cw,restarted=rw,restart_trace=restart_trace),indent=2))
