import json
from v1653_stock_arrival_pair import producer, verifier
normalize = producer.normalize
model, path_check, topology = verifier.model, verifier.path_check, verifier.topology
leaf=()
binary=(leaf,leaf)
tree=(binary,binary,leaf,binary)
q=[3,2,2,2]
prior=[49,81,775,1283,139]  # Independently reviewed eleven-site peer-release arm.
end=model(tree,q,5)[2]
nodes, parents, _=topology(tree)
R={4,5,6}

def run(s):
    path=normalize(s,tree,5,q)
    peak=path_check(tree,5,q,path,s,end)
    tags=[{v:1<<v for v in nodes if bits>>v&1} for bits in s]
    word=[]; history=[]; sent=[]; prev=None; arrivals=[]
    for idx,(a,b) in enumerate(zip(path,path[1:]),1):
        j,=[i for i in range(5) if a[i]!=b[i]]
        v=(a[j]^b[j]).bit_length()-1
        add=bool(b[j]&(1<<v))
        edit=(v,j,add)
        if add:
            tags[j][v]=0
        else:
            n=tags[j].pop(v); tags[j][parents[v]]|=n
            if v==1 and j==2: sent.append((idx,n))
        if v in R:
            if edit==(4,2,True): arrivals.append((idx,prev))
            word.append(edit)
            history.append([[r.get(i,0) for i in sorted(R)] for r in tags])
        prev=edit
    return dict(word=word, tags=history, sent=sent,arrival=arrivals,pathlen=len(path)-1,peak=peak)

base=run(prior)
tests=[]
for replacement in (3,4):
    s=prior.copy();s[2]^=4;s[replacement]^=4
    try:
        f=run(s)
    except Exception as e:
        tests.append(dict(replacement=replacement,input=s,rejected=type(e).__name__))
        continue
    tests.append(dict(replacement=replacement,input=s,result=f,matched_trace=f["word"]==base["word"] and f["tags"]==base["tags"]))
assert base["sent"]==[(14,6)] and base["arrival"]==[(15,(1,2,False))]
good,bad=tests
assert good["matched_trace"] and good["result"]["sent"]==[(16,2)]
assert good["result"]["arrival"]==[(17,(1,2,False))]
assert (base["pathlen"],good["result"]["pathlen"])==(39,41)
assert base["peak"]==good["result"]["peak"]==1
assert "rejected" in bad
print(json.dumps(dict(base=base,tests=tests),indent=2))