"""Bounded original-code reentry; scope frozen before this replay."""
import hashlib,json,itertools,pathlib
PINNED={"pruning.py":"c10ac57f988a439144e21898bd2b33ece0838a9b","producer.py":"0501a1b32c0a660646ff95ecbb8a37a8f2e04b80","feasibility.py":"9e995e21c9a477034a2fd4be615e28a2551b0bf9","cover.py":"7680cbacb22eac984f5377ad0b679e95b4632785","verifier.py":"54e23706c170d0bb82c1b78161290145b6b99af7","coverage.py":"e90576a0285357f62ca2f9d9cac872b2a226e823"}
for file,pin in PINNED.items():
    b=pathlib.Path(file).read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==pin
import pruning,producer,verifier
P=(-1,0,0,0,0);TREE=producer.Q
ACTIVE=({0,1,2},{0,2},{0,3,4})
QUIET=({0,1,2},{0,2},{0,2,3,4})
NEG=({0,1,2},{0,2,3},{0,3,4})
cases=[];specids={};checks=0
def check(condition,msg):
    global checks
    checks+=1
    assert condition,msg
def rank(roots):
    for n in range(1,4):
        if any(all(set(S)&set(A) for A in roots) for S in itertools.combinations(range(3),n)):return n
    raise AssertionError("noncover")
def supports(views):
    return tuple(tuple(j for j,v in enumerate(views) if i in v) for i in range(1,5))
def key(x):return json.dumps(x,separators=(",",":"))
def trans(vs,cp,lp):
    return [sorted(0 if x==0 else cp.index(x)+1 for x in vs[j]) for j in lp]
def untrans(vs,cp,lp):
    ans=[None]*3
    for j,row in enumerate(vs):ans[lp[j]]={0 if x==0 else cp[x-1] for x in row}
    return tuple(ans)
def original_end_roots(raw,cp,lp):
    return tuple(frozenset(lp[j] for j,z in enumerate(raw) if z&(1<<(cp.index(v)+1))) for v in range(1,5))
def anonpart(rs):
    return tuple(rs[i]==rs[j] for i,j in itertools.combinations((0,2,3),2))
def edits(raw_path,cp,lp):
    count=[0]*4
    for pre,post in zip(raw_path,raw_path[1:]):
        pairs=[(j,p^q) for j,(p,q) in enumerate(zip(pre,post)) if p!=q]
        check(len(pairs)==1 and pairs[0][1].bit_count()==1,"one primitive write")
        bit=pairs[0][1].bit_length()-1
        check(bit in range(1,5),"leaf write")
        count[cp[bit-1]-1]+=1
    return count
for cp in itertools.permutations(range(1,5)):
    for lp in itertools.permutations(range(3)):
        arms=[]
        for original,name,want in [(ACTIVE,"active",3),(QUIET,"quiet",2),(NEG,"negative",3)]:
            before=trans(original,cp,lp)
            cert=pruning.atomic(P,before,lp.index(0),cp.index(2)+1)
            check(cert["h_before"]==rank(supports(before))==2,"common before rank")
            check(cert["h_after"]==rank(supports(cert["after"]))==want,"exact after rank")
            check(cert["trigger"]==(want==3),"original trigger matches rank increment")
            check(set.union(*map(set,before))==set.union(*map(set,cert["after"]))==set(range(5)),"same union")
            expected=tuple(set(x) for x in original)
            expected[0].remove(2)
            check(untrans(cert["after"],cp,lp)==expected,"same original named cut under presentation")
            roots=supports(cert["after"]);identity=["R",3,*[list(v) for v in roots]]
            specids[key(identity)]=identity
            arms.append((name,cert,identity))
        check(all(supports(ACTIVE)[i]==supports(QUIET)[i] for i in (0,2,3)),"unaffected receivers before")
        ar,qr=(supports(untrans(a[1]["after"],cp,lp)) for a in arms[:2])
        check(all(ar[i]==qr[i] for i in (0,2,3)),"unaffected receivers after same selected cut")
        cases.append((cp,lp,arms))
# Actual original R branch invoked, domain restricted to a true subset of original specs.
original_specs=producer.specs
all_specs=original_specs()
keys={key(i) for i in all_specs}
check(set(specids)<=keys,"all requested R identities in original caller domain")
subset=[i for i in all_specs if key(i) in specids]
check(len(subset)==len(specids),"unique true subset")
producer.specs=lambda:subset
actual=producer.produce()
producer.specs=original_specs
byid={key(row["identity"]):row for row in actual["records"]}
check(set(byid)==set(specids),"complete original caller subset")
for ident in subset:
    row=byid[key(ident)]
    check(row["status"]=="ok",f"original caller failure {row}")
    roots=ident[2:];q=rank(roots)
    independent_start=verifier.raw_roots(3,roots)
    independent_end=verifier.model(TREE,[q],3)[2]
    check(row["start"]==independent_start and row["end"]==independent_end,"independent original input/canonical endpoint")
    check(row["q"]==[q] and row["k"]==3,"internally computed rank verified")
    verifier.path_check(TREE,3,[q],row["path"],independent_start,independent_end)
    check(verifier.profile_check(TREE,3,row["path"][0])==[q],"independent rank check")
    check(verifier.profile_check(TREE,3,row["path"][-1])==[q],"independent endpoint rank")
    checks+=1
counts={"one_receiver":0,"two_receivers":0,"anonymous_different":0,"anonymous_same":0,"negative_matched":0}
detail=[];always=set((0,2,3))
for cp,lp,arms in cases:
    R=[byid[key(a[2])] for a in arms]
    end=[original_end_roots(r["path"][-1],cp,lp) for r in R]
    changed={i for i in (0,2,3) if end[0][i]!=end[1][i]}
    check(len(changed) in (1,2),"at least one originally untouched receiver differs")
    always &=changed
    # Original child presentation determines two differing endpoints, independent of role relabeling.
    check(sum(a!=b for a,b in zip(end[0],end[1]))==2,"two total distinctly assigned endpoint leaves")
    counts["one_receiver" if len(changed)==1 else "two_receivers"]+=1
    same=anonpart(end[0])==anonpart(end[1])
    counts["anonymous_same" if same else "anonymous_different"]+=1
    check(end[0]==end[2],"negative same-rank arm canonical endpoint")
    counts["negative_matched"]+=1
    editcounts=[edits(r["path"],cp,lp) for r in R]
    for i in changed:check(editcounts[0][i]+editcounts[1][i]>0,"actual original leaf write, not computed endpoint alone")
    detail.append({"child_order":cp,"role_order":lp,"changed_receivers":[i+1 for i in sorted(changed)],"anonymous_different":not same,"rank":[r["q"][0] for r in R],"edits":editcounts,"end":[[sorted(x) for x in a] for a in end]})
check(counts=={"one_receiver":72,"two_receivers":72,"anonymous_different":108,"anonymous_same":36,"negative_matched":144},"frozen exact counts")
check(not always,"no named receiver uniformly distinguished")
# Reject original illegal cut, wrong q, and altered canonical path.
try:pruning.atomic(P,ACTIVE,0,1)
except ValueError:check(True,"sole holder deletion rejected")
else:raise AssertionError("illegal sole holder deletion admitted")
sample=byid[key(cases[0][2][0][2])]
try:verifier.path_check(TREE,3,[2],sample["path"],sample["start"],sample["end"])
except verifier.InterfaceNotPreserved:check(True,"wrong rank rejected")
else:raise AssertionError("wrong rank accepted")
bad=sample["path"][:-1]+[sample["path"][0]]
try:verifier.path_check(TREE,3,[3],bad,sample["start"],sample["end"])
except verifier.InterfaceNotPreserved:check(True,"wrong endpoint rejected")
else:raise AssertionError("wrong endpoint accepted")
res={"source_pins":PINNED,"cases":len(cases),"unique_original_R_rows":len(subset),"counts":counts,"always_changed_receiver":sorted(always),"checks":checks,"details":detail,"identity_order_example":{"active":byid[key(cases[0][2][0][2])],"quiet":byid[key(cases[0][2][1][2])],"negative":byid[key(cases[0][2][2][2])]},"claim_scope":"actual original Python restricted R-case replay after supplied cut and data handoff; no physical event or native source grade correspondence."}
raw=(json.dumps(res,sort_keys=True,separators=(",",":"))+"\n").encode()
pathlib.Path("RESULT.json").write_bytes(raw)
print(json.dumps({k:v for k,v in res.items() if k not in ("details","identity_order_example","source_pins")},sort_keys=True))
print("result sha256",hashlib.sha256(raw).hexdigest())
