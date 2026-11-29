"""Independent finite-universe, endpoint, path, policy and historical-identity checks."""
import argparse
import base64
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/"one_loss_remote_receiver_geometry"
ANCHOR="830754cefa03a2a3d847f8a619aa3bafb9d69b62"
PRIMARY="87cc4e79ff29cef2c20bb5238265d77898f5dedf"
FROZEN={"PLAN.md":"33a7a4cd703118aa750a7d2a48db922459b89f43",
        "IDENTIFIABILITY_PLAN.md":"d0107f04ece5f1f48dfa40d48572f1ebcc20cb53",
        "REMOTE_HISTORY_PLAN.md":"4bbaa69be34081becb5d6f3e1cf4c14d6b8ed4cf"}
ARCHIVES={"baseline":"matched_native_paths","marked":"remote_atomic_receipts"}

def blob(p):
    b=p.read_bytes()
    return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()

def check_input():
    assert blob(BASE/"SHA256SUMS")=="36bfb14f32595eedc6e875163f49771e06201ed9"
    for line in (BASE/"SHA256SUMS").read_text().splitlines():
        digest,name=line.split("  ",1)
        assert hashlib.sha256((BASE/name).read_bytes()).hexdigest()==digest
    assert all(blob(HERE/n)==h for n,h in FROZEN.items())

def raw_bytes(data):
    return (json.dumps(data,sort_keys=True,separators=(",",":"))+"\n").encode()

def write(path,data):
    b=raw_bytes(data)
    if path.suffix==".gz":
        with path.open("wb") as f,gzip.GzipFile(filename="",mtime=0,fileobj=f,mode="wb") as z:z.write(b)
    else:path.write_bytes(b)

def read(path):
    return json.loads(gzip.decompress(path.read_bytes()))

@lru_cache(maxsize=65536)
def hitting(masks):
    labels=set().union(*(set(i for i in range(7) if m>>i&1) for m in masks))
    for size in range(1,len(masks)+1):
        for subset in combinations(labels,size):
            cover=sum(1<<j for j in subset)
            if all(m&cover for m in masks):return size
    raise AssertionError("uncovered child")

class Audit:
    def __init__(self,data,arch):
        self.data=data;self.arch=arch
        assert data["anchor"]==ANCHOR and data["freeze"]==PRIMARY
        self.names=[];self.children=[];self.parent=[]
        def visit(node,parent):
            n=len(self.names);name,children=node
            self.names.append(name);self.parent.append(parent);self.children.append([])
            self.children[n]=[visit(c,n) for c in children]
            return n
        visit(arch["tree"],-1)
        self.palette=arch["uncut"]["palette"]
        assert self.names==data["names"]==arch["uncut"]["names"] and self.palette==data["palette"]
        self.internal=[i for i,c in enumerate(self.children) if c]
        self.hidx=self.internal.index(self.names.index("H"))
        self.src=(self.names.index("R"),self.palette.index(2))
        self.a,self.b=(self.names.index(x) for x in ("A","B"))
        self.plans=data["plans"];self.paths=[];self.cases=[]
        self.failures=[i for i,p in enumerate(self.plans) if "failure" in p]
        if self.failures:raise ValueError("incomplete stock runs: "+str(self.failures))

    @lru_cache(maxsize=160000)
    def info(self,cols):
        rows=tuple(sum(1<<j for j,col in enumerate(cols) if col>>i&1) for i in range(len(self.names)))
        assert len(cols)==7 and rows[0]==127 and all(rows) and all(0<=z<1<<len(rows) for z in cols)
        assert all(rows[i]&~rows[p]==0 for i,p in enumerate(self.parent) if i)
        q=tuple(hitting(tuple(rows[c] for c in self.children[i])) for i in self.internal)
        return rows,q

    @lru_cache(None)
    def endpoint(self,q):
        goals=dict(zip(self.internal,q));w={}
        for i in reversed(range(len(self.names))):
            kids=self.children[i];sz=[w[c] for c in kids]
            if not kids:w[i]=1
            elif all(not self.children[c] for c in kids):w[i]=goals[i]
            elif goals[i]==1:w[i]=max(sz)
            elif goals[i]==len(sz):w[i]=sum(sz)
            else:
                assert len(sz)==3 and goals[i]==2
                w[i]=max(max(sz),(sum(sz)+1)//2)
        cols=[0]*7
        def fill(i,P):
            for j in P:cols[j]|=1<<i
            kids=self.children[i]
            if not kids:return
            r=goals[i];offset=0
            for k,c in enumerate(kids):
                if len(kids)==4:
                    # Fixed-width four singleton tips. The lexicographically first palette
                    # repeats the first role, then uses each remaining role once.
                    assert w[c]==1
                    sub=[P[max(0,k-(4-r))]]
                elif r==1:sub=P[:w[c]]
                elif r==len(kids):sub=P[offset:offset+w[c]]
                else:
                    use={(offset+j)%w[i] for j in range(w[c])}
                    sub=[v for j,v in enumerate(P) if j in use]
                fill(c,sub);offset+=w[c]
        fill(0,list(range(7)))
        return tuple(cols)

    def source(self,old,new):
        v,j=self.src
        return (old[j]^(1<<v)==new[j] and old[j]>new[j] and
                self.info(old)[1][self.hidx]==1 and self.info(new)[1][self.hidx]==2)

    def validate_plans(self):
        seen=set()
        for p in self.plans:
            s=tuple(p["start"]);assert s not in seen;seen.add(s)
            q=tuple(p["target"]);assert q==self.info(s)[1]
            path=[s];sources=[]
            for i,b in enumerate(base64.b64decode(p["word"],validate=True),1):
                v,j=divmod(b,7);assert 0<=v<len(self.names)
                dest=list(s);dest[j]^=1<<v;dest=tuple(dest)
                assert sum(abs(i-j) for i,j in zip(self.info(dest)[1],q))<=1
                if self.source(s,dest):sources.append(i)
                path.append(dest);s=dest
            assert s==tuple(p["end"])==self.endpoint(q)
            rows,last=self.info(s)
            assert last==q and (rows[self.a]&rows[self.b]).bit_count()==p["overlap"]
            assert sources==p["source"]
            self.paths.append(path)

    def validate_arm(self,arm):
        pack=self.data["arms"][arm];base=self.paths[pack["start_plan"]]
        assert base==list(map(tuple,self.arch[arm]["path"]))
        frames=pack["frames"]
        assert [f["index"] for f in frames]==list(range(len(base)))
        source_prefix=(arm=="cut")
        if source_prefix:
            start=tuple(self.arch["uncut"]["path"][0])
            assert self.source(start,base[0]) and sum((u^v).bit_count() for u,v in zip(start,base[0]))==1
        same=[];correlated=Counter();timing=Counter();cuts=Counter()
        all_control_source=Counter();all_added_source=Counter()
        def record(case,i,sub,vj,truth):
            edits=i+int(arm=="cut")+int(vj is not None)+len(self.paths[sub])-1
            self.cases.append(dict(case=case,index=i,arm=arm,site_label=vj,truth=truth,edits=edits,plan=sub))
        record(arm+"/continuous",0,pack["start_plan"],None,source_prefix or bool(self.plans[pack["start_plan"]]["source"]))
        for i,(s,f) in enumerate(zip(base,frames)):
            rows,q=self.info(s)
            assert f["source_before"]==source_prefix
            ctl=self.plans[f["control"]];assert tuple(ctl["start"])==s
            truth=source_prefix or bool(ctl["source"])
            assert f["control_full_source"]==truth
            timing[ctl["overlap"]]+=1
            all_control_source[str((ctl["overlap"],truth))]+=1
            record(f"{arm}/{i:03}/control",i,f["control"],None,truth)
            legal={(v,j) for v in range(1,len(rows)) if rows[v].bit_count()>1
                    for j in range(7) if rows[v]&(1<<j) and
                    not any(rows[c]&(1<<j) for c in self.children[v])}
            found=[(x["site"],x["label"]) for x in f["losses"]]
            assert len(found)==len(set(found)) and set(found)==legal
            for x in f["losses"]:
                v,j=x["site"],x["label"];k=x["plan"];dst=self.paths[k][0]
                expected=list(s);expected[j]&=~(1<<v)
                assert tuple(expected)==dst
                qt=self.info(dst)[1]
                delta=tuple(y-z for y,z in zip(qt,q))
                assert all(z==0 for h,z in enumerate(delta) if self.internal[h]!=self.parent[v])
                assert sum(delta) in (0,1) and bool(sum(delta))==x["positive"]
                truth=source_prefix or self.source(s,dst) or bool(self.plans[k]["source"])
                assert truth==x["full_source"]
                obs=self.plans[k]["overlap"];cuts[obs]+=1;correlated[str((ctl["overlap"],obs))]+=1
                all_added_source[str((obs,truth))]+=1
                record(f"{arm}/{i:03}/{v:02}/{j}",i,k,[v,j],truth)
                if i+1<len(base) and dst==base[i+1]:
                    same.append(dict(frame=i,site=v,label=j,plan=k))
            if i+1<len(base):source_prefix|=self.source(s,base[i+1])
        assert pack["coincident"]==same
        ref=self.plans[pack["start_plan"]]["overlap"]
        differing=[x for x in same if self.plans[x["plan"]]["overlap"]!=ref]
        return dict(reference=ref,frames=len(frames),added_counts=dict(cuts),timing=dict(timing),
                    added_vs_timing=dict(correlated),matched_next_loss=len(same),matched_next_changed=len(differing),
                    matched_profiles_changed=sum(self.plans[x["plan"]]["target"]!=self.plans[pack["start_plan"]]["target"] for x in same),
                    earliest_same_prefix=differing[:1],timing_by_truth=dict(all_control_source),
                    added_by_truth=dict(all_added_source))

    def diagnostics(self,arm,policy,run):
        state=tuple(self.arch[arm]["path"][0]);visits={};steps=0
        for idx,call in enumerate(run["calls"]):
            path=self.paths[call["plan"]];assert path[0]==state and state not in visits
            visits[state]=steps;target=self.info(state)[1]
            status="restart"
            if path[-1]==state:count=0;status="fixed point"
            else:
                for count,(a,b) in enumerate(zip(path,path[1:]),1):
                    if steps==4096:count-=1;status="budget";break
                    steps+=1;state=b;pre=self.info(a)[1];post=self.info(b)[1]
                    up=sum(post)>sum(pre);off=target!=post
                    if (policy=="positive" and up) or (policy=="deviation" and off) or (policy=="positive_off_target" and up and off):
                        break
                else:status="completed"
            assert count==call["taken"]
            if status!="restart":assert idx==len(run["calls"])-1
        if status=="restart":
            assert state in visits and run["repeat_from"]==visits[state];status="cycle"
        assert run["status"]==status and run["steps"]==steps
        if "overlap" in run:
            r,_=self.info(state);assert run["overlap"]==(r[self.a]&r[self.b]).bit_count()
        return {**{k:v for k,v in run.items() if k!="calls"},"invocations":len(run["calls"])}

    def joined(self,c):
        arm=c["arm"]
        path=[tuple(self.arch["uncut"]["path"][0])] if arm=="cut" else []
        path+=list(map(tuple,self.arch[arm]["path"][:c["index"]+1]))
        sub=self.paths[c["plan"]]
        if c["site_label"] is not None:path.append(sub[0])
        assert path[-1]==sub[0];path+=sub[1:]
        assert len(path)-1==c["edits"]
        hits=[]
        for i,(a,b) in enumerate(zip(path,path[1:]),1):
            assert sum((x^y).bit_count() for x,y in zip(a,b))==1
            if self.source(a,b):hits.append(i)
        assert bool(hits)==c["truth"]
        return dict(metadata=c,source_steps=hits,path=path)

    def collision(self):
        groups=defaultdict(list)
        for c in self.cases:groups[self.paths[c['plan']][-1]].append(c)
        def summary(prop):
            classes=Counter()
            for records in groups.values():
                vals={bool(c["truth"]) if prop=="event" else c["arm"]=="cut" for c in records}
                classes["ambiguous" if len(vals)==2 else ("true_only" if True in vals else "false_only")]+=1
            return dict(classes)
        pairs=[]
        for rows in groups.values():
            options=[]
            for truth in (False,True):
                same=[c for c in rows if c["truth"]==truth]
                if same:options.append(min(same,key=lambda c:(c["edits"],c["case"])))
            if len(options)==2:pairs.append(options)
        witness=None
        if pairs:
            pair=min(pairs,key=lambda p:(sum(c["edits"] for c in p),p[0]["case"],p[1]["case"]))
            a,b=map(self.joined,pair)
            assert a["path"][0]==b["path"][0] and a["path"][-1]==b["path"][-1]
            witness=dict(absent=a,present=b)
        return dict(full_terminals=len(groups),event=summary("event"),initial_arm=summary("arm"),
                    indexed_histories=len(self.cases)),witness

    def exterior(self):
        groups=[defaultdict(list),defaultdict(list)]
        exterior_sites={i for i,name in enumerate(self.names) if name.split(".")[0] in ("A","B")}
        def observations(path):
            word=[]
            for i,(a,b) in enumerate(zip(path,path[1:]),1):
                # The complete elementary path has already been checked by joined().
                j,=(j for j in range(7) if a[j]!=b[j])
                v=(a[j]^b[j]).bit_length()-1
                if v in exterior_sites:
                    word.append((i,self.names[v],self.palette[j],b[j]>a[j]))
            return tuple(x[1:] for x in word),(len(path)-1,tuple(word))
        for c in self.cases:
            word,clocked=observations(self.joined(c)["path"])
            groups[0][word].append(c);groups[1][clocked].append(c)
        result={};witness=None
        for name,group in zip(("exterior","clocked"),groups):
            counts=Counter();pairs=[]
            for key,records in group.items():
                truth={c["truth"] for c in records}
                counts["ambiguous" if len(truth)==2 else ("true_only" if True in truth else "false_only")]+=1
                if len(truth)==2:
                    pair=[min((c for c in records if c["truth"]==v),
                              key=lambda c:(c["edits"],c["case"])) for v in (False,True)]
                    pairs.append(pair)
            result[name]={k:counts[k] for k in ("ambiguous","true_only","false_only")}
            result[name]["distinct"]=len(group)
            if pairs:
                left,right=min(pairs,key=lambda p:(sum(c["edits"] for c in p),p[0]["case"],p[1]["case"]))
                ja,jb=self.joined(left),self.joined(right)
                obs_a,obs_b=observations(ja["path"]),observations(jb["path"])
                assert ja["path"][0]==jb["path"][0] and obs_a[0]==obs_b[0]
                if name=="clocked":assert obs_a[1]==obs_b[1]
                if witness is None:witness={}
                witness[name]=dict(absent=ja,present=jb,remote_edits=obs_a[0])
                result[name]["shortest_pair"]=[left["case"],right["case"]]
        return result,witness

def reject_controls(a):
    # Corrupt inputs in memory and require each audit to reject them. Restore every mutation.
    f=next(f for f in a.data["arms"]["uncut"]["frames"] if f["losses"])
    plan=a.plans[0];original=f["losses"]
    def test(obj,key,corrupt,work):
        old=obj[key]
        try:
            obj[key]=corrupt
            try:work()
            except (AssertionError,ValueError):return 1
            raise RuntimeError("corruption escaped validation: "+key)
        finally:obj[key]=old
    def fresh():return Audit(a.data,a.arch)
    controls={}
    for name,value in (("missing_case",original[1:]),("duplicate_case",original+[original[0]])):
        controls[name]=test(f,"losses",value,lambda:a.validate_arm("uncut"))
    controls["wrong_history"]=test(original[0],"full_source",not original[0]["full_source"],lambda:a.validate_arm("uncut"))
    controls["wrong_overlap"]=test(plan,"overlap",plan["overlap"]+1,lambda:fresh().validate_plans())
    bad=list(plan["end"]);bad[0]^=2
    controls["wrong_endpoint"]=test(plan,"end",bad,lambda:fresh().validate_plans())
    controls["wrong_anchor"]=test(a.data,"anchor","0"*40,fresh)
    return controls

def main(output):
    check_input()
    results={}
    for key,file in ARCHIVES.items():
        source=BASE/"results"/(file+".json.gz");data=read(output/(key+".json.gz"))
        assert data["presentation"]==key and data["fixture_sha256"]==hashlib.sha256(source.read_bytes()).hexdigest()
        assert set(data["arms"])==set(data["diagnostics"])=={"uncut","cut"}
        assert all(set(r)=={"positive","deviation","positive_off_target"} for r in data["diagnostics"].values())
        a=Audit(data,read(source));a.validate_plans()
        arms={arm:a.validate_arm(arm) for arm in ("uncut","cut")}
        diag={arm:{p:a.diagnostics(arm,p,run) for p,run in d.items()} for arm,d in data["diagnostics"].items()}
        identity,witness=a.collision()
        if witness:write(output/(key+"_collision.json.gz"),witness)
        exterior,remote_witness=a.exterior()
        if key == "baseline":
            # Regression for the published witness, checked after the registered search.
            clocked = remote_witness["clocked"]
            absent, present = clocked["absent"], clocked["present"]
            assert absent["source_steps"] == [] and present["source_steps"] == [1]
            assert len(absent["path"]) == len(present["path"]) == 155
            assert len(clocked["remote_edits"]) == 20
            assert absent["path"][-1] == present["path"][-1]
        if remote_witness:write(output/(key+"_exterior.json.gz"),remote_witness)
        controls=reject_controls(a)
        results[key]=dict(arms=arms,diagnostics=diag,full_state=identity,exterior=exterior,rejecting_controls=controls,
                          distinct_stock_calls=len(a.plans),failures=a.failures)
    write(output/"audit.json",results)
    return results
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    p=argparse.ArgumentParser();p.add_argument("output",type=Path)
    main(p.parse_args().output);print("Independent audit passed.")
