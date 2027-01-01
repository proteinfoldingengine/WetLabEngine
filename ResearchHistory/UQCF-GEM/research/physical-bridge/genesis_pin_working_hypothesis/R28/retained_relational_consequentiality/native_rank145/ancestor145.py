"""Post-primary shared-ancestor and event-order diagnostic. No new scientific runtime assumption."""
import itertools,json,hashlib,pathlib
import pruning,producer,verifier
P=(-1,0,0,0,0);TREE=producer.Q
S=({0,1,2},{0,2},{0,2,3,4});A=({0,1,2},{0,2},{0,3,4})
def trans(vs,cp,lp):return [sorted(0 if x==0 else cp.index(x)+1 for x in vs[j]) for j in lp]
def event(y,cp,lp,i):return pruning.atomic(P,y,lp.index(i),cp.index(2)+1)
def roots(ys):return [sorted(j for j,v in enumerate(ys) if i in v) for i in range(1,5)]
def id0(ys):return ["R",3,*roots(ys)]
def key(x):return json.dumps(x,separators=(",",":"))
def menu(y):
 out=[]
 for i,row in enumerate(y):
  for leaf in row:
   if not leaf:continue
   try:d=pruning.atomic(P,y,i,leaf)
   except ValueError:continue
   out.append([i,leaf,d["delta_h"]])
 return sorted(out)
cases=[];ids={};checks=0
def check(x,why):
 global checks
 checks+=1
 assert x,why
for cp in itertools.permutations(range(1,5)):
 for lp in itertools.permutations(range(3)):
  start=trans(S,cp,lp)
  f=event(start,cp,lp,2);e=event(start,cp,lp,0)
  ef=event(e["after"],cp,lp,2);fe=event(f["after"],cp,lp,0)
  check(f["after"]==trans(A,cp,lp),"active source comes from same ancestor by original f")
  check(ef["after"]==fe["after"],"exact same two-event endpoint")
  check([f["h_before"],f["h_after"],fe["h_after"]]==[2,2,3],"f then e")
  check([e["h_before"],e["h_after"],ef["h_after"]]==[2,2,3],"e then f")
  check([e["delta_h"],fe["delta_h"]]==[0,1],"same e has different contribution after f")
  check([f["delta_h"],ef["delta_h"]]==[0,1],"same f has different contribution after e")
  check(ef["h_after"]-e["h_after"]-f["h_after"]+e["h_before"]==1,"old positive four-state diamond")
  check(len(menu(e["after"]))==2 and len(menu(fe["after"]))==0,"native next-event menu contingent on earlier f")
  er,fer,efr=(id0(y["after"]) for y in (e,fe,ef))
  check(fer==efr,"same R caller identity after both events")
  for x in (er,fer):ids[key(x)]=x
  cases.append((cp,lp,er,fer))
original=producer.specs
subset=[i for i in original() if key(i) in ids]
check(len(subset)==len(ids),"all event-conditioned inputs in actual R specs")
producer.specs=lambda:subset
res=producer.produce()
producer.specs=original
records={key(x["identity"]):x for x in res["records"]}
check(set(records)==set(ids),"exact original R subset")
for row in records.values():
 check(row["status"]=="ok","original caller succeeds")
 q=row["q"];k=row["k"]
 verifier.path_check(TREE,k,q,row["path"],verifier.raw_roots(k,row["identity"][2:]),verifier.model(TREE,q,k)[2])
 checks+=1
for cp,lp,a,b in cases:
 ra,rb=records[key(a)],records[key(b)]
 check(ra["q"]==[2] and rb["q"]==[3],"R caller computes rank from same-ancestor event record")
 check(ra["end"]!=rb["end"],"conditional R endpoint distinguishes whether f preceded e")
summary={"cases":len(cases),"unique_R_rows":len(ids),"checks":checks,"common_ancestor":True,"same_final_endpoint_for_both_deletion_orders":True,"same_unique_R_input_after_both_events":True,"event_contribution_different_before_after_f":144,"receiver_rank_record_different_if_R_called_after_same_e":144,"menus_after_e_if_f_absent_vs_present":[2,0],"scope":"actual original atomic events conditionally called; R invocation/handoff supplied; no physical occurrence/clock/selector inferred"}
raw=(json.dumps(summary,sort_keys=True,separators=(",",":"))+"\n").encode()
pathlib.Path("ANCESTOR.json").write_bytes(raw)
print(json.dumps(summary,sort_keys=True));print("sha256",hashlib.sha256(raw).hexdigest())
