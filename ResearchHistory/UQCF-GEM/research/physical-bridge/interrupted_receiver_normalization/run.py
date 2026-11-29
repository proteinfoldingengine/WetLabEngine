"""Execute the preregistered interrupted-normalization experiment."""
import argparse
import base64
import gzip
import hashlib
import json
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "one_loss_remote_receiver_geometry"
sys.path.insert(0, str(PARENT))
import model_run as w

FILES = {"baseline": "matched_native_paths", "marked": "remote_atomic_receipts"}
ANCHOR = "830754cefa03a2a3d847f8a619aa3bafb9d69b62"
FREEZE = "87cc4e79ff29cef2c20bb5238265d77898f5dedf"
POLICIES = ("deviation", "positive", "positive_off_target")

def write(path, obj):
    data = (json.dumps(obj, sort_keys=True, separators=(",", ":"))+"\n").encode()
    if path.suffix == ".gz":
        with path.open("wb") as out, gzip.GzipFile(filename="",fileobj=out,mode="wb",mtime=0) as z:
            z.write(data)
    else:
        path.write_bytes(data)

def changed(a,b):
    j, = (j for j,(u,v) in enumerate(zip(a,b)) if u!=v)
    bit = a[j]^b[j]
    assert bit.bit_count()==1
    return bit.bit_length()-1,j

class Experiment:
    def __init__(self, key):
        self.key = key
        self.fixture_file = PARENT/"results"/(FILES[key]+".json.gz")
        self.fixture = json.loads(gzip.decompress(self.fixture_file.read_bytes()))
        self.names,self.parents,self.shape = w.layout(self.fixture["tree"])
        self.palette = self.fixture["uncut"]["palette"]
        children,_,self.internal = w.verifier.topology(self.shape)
        self.h_coord = self.internal.index(self.names.index("H"))
        self.src = self.names.index("R"),self.palette.index(2)
        self.receivers = tuple(self.names.index(n) for n in ("A","B"))
        self.plans = []
        self.plan_ids = {}

    def overlap(self,frame):
        a,b=self.receivers
        return sum(1 for col in frame if col&(1<<a) and col&(1<<b))

    @lru_cache(maxsize=100000)
    def profile(self,frame):
        return tuple(w.verifier.profile_check(self.shape,len(frame),list(frame)))

    @lru_cache(maxsize=512)
    def canonical(self,target):
        return w.verifier.model(self.shape,list(target),len(self.palette))[2]

    def source_step(self,a,b):
        site,j=changed(a,b)
        return ((site,j)==self.src and a[j]>b[j] and
                self.profile(a)[self.h_coord]==1 and self.profile(b)[self.h_coord]==2)

    @lru_cache(maxsize=16384)
    def atomic(self,frame,site,j):
        views=[[v for v in range(len(self.names)) if col&(1<<v)] for col in frame]
        try:
            rec=w.engine.atomic(self.parents,views,j,site)
        except ValueError:
            return None
        assert w.verify.verify_atomic(rec)==(rec["delta_h"],rec["trigger"])
        out=tuple(sum(1<<v for v in view) for view in rec["after"])
        assert changed(frame,out)==(site,j)
        return out,rec["trigger"]

    def plan(self,frame):
        frame=tuple(frame)
        if frame in self.plan_ids:
            return self.plan_ids[frame]
        target=self.profile(frame)
        try:
            run=w.producer.normalize(list(frame),self.shape,len(frame),list(target))
        except w.producer.ConstructionFailure as err:
            payload=dict(start=frame,target=target,failure=str(err),partial=err.path)
        else:
            w.verifier.path_check(self.shape,len(frame),list(target),run,list(frame),self.canonical(target))
            path=list(map(tuple,run)); codes=[];source=[]
            for i,(a,b) in enumerate(zip(path,path[1:]),1):
                site,j=changed(a,b)
                codes.append(site*len(frame)+j)
                if self.source_step(a,b):source.append(i)
            payload=dict(start=frame,target=target,word=base64.b64encode(bytes(codes)).decode(),
                         end=path[-1],overlap=self.overlap(path[-1]),source=source)
        idx=len(self.plans);self.plans.append(payload);self.plan_ids[frame]=idx
        return idx

    def path(self,plan_id):
        plan=self.plans[plan_id];state=tuple(plan["start"]);yield state
        for code in base64.b64decode(plan["word"]):
            v,j=divmod(code,len(state));u=list(state);u[j]^=1<<v;state=tuple(u);yield state

    def one_arm(self,arm):
        raw=self.fixture[arm]
        path=list(map(tuple,raw["path"]))
        start_plan=self.plan(path[0])
        assert list(self.path(start_plan))==path
        before_source=(arm=="cut")
        frames=[];coincident=[]
        for i,s in enumerate(path):
            timing=self.plan(s)
            losses=[]
            for j,col in enumerate(s):
                for v in range(len(self.names)):
                    if not col&(1<<v):continue
                    answer=self.atomic(s,v,j)
                    if answer is None:continue
                    t,flag=answer
                    idx=self.plan(t);result=self.plans[idx]
                    during=before_source or self.source_step(s,t)
                    outcome=None if "failure" in result else bool(during or result["source"])
                    loss=dict(site=v,label=j,positive=flag,plan=idx,full_source=outcome)
                    losses.append(loss)
                    if i+1<len(path) and t==path[i+1]:
                        coincident.append(dict(frame=i,site=v,label=j,plan=idx))
            control=self.plans[timing]
            frames.append(dict(index=i,control=timing,source_before=before_source,
                               control_full_source=None if "failure" in control else bool(before_source or control["source"]),
                               losses=losses))
            if i+1<len(path):before_source|=self.source_step(s,path[i+1])
        return dict(start_plan=start_plan,frames=frames,coincident=coincident)

    def diagnostic(self,arm,policy):
        start=tuple(self.fixture[arm]["path"][0])
        seen={};steps=0;calls=[]
        while True:
            if start in seen:
                return dict(status="cycle",steps=steps,repeat_from=seen[start],calls=calls)
            seen[start]=steps
            idx=self.plan(start);p=self.plans[idx]
            call=dict(plan=idx,taken=0);calls.append(call)
            if "failure" in p:return dict(status="worker failure",steps=steps,calls=calls)
            if tuple(p["end"])==start:
                return dict(status="fixed point",steps=steps,overlap=self.overlap(start),calls=calls)
            path=self.path(idx);a=next(path)
            for b in path:
                if steps==4096:return dict(status="budget",steps=steps,calls=calls)
                steps+=1;call["taken"]+=1
                off=self.profile(b)!=p["target"]
                v,j=changed(a,b);raise_cover=False
                if a[j]>b[j]:
                    out=self.atomic(a,v,j)
                    assert out is not None and out[0]==b
                    raise_cover=out[1]
                if ((policy=="deviation" and off) or (policy=="positive" and raise_cover) or
                    (policy=="positive_off_target" and raise_cover and off)):
                    start=b
                    break
                a=b
            else:
                return dict(status="completed",steps=steps,overlap=p["overlap"],calls=calls)

    def execute(self):
        arms={arm:self.one_arm(arm) for arm in ("uncut","cut")}
        diagnostics={arm:{p:self.diagnostic(arm,p) for p in POLICIES} for arm in arms}
        return dict(anchor=ANCHOR,freeze=FREEZE,fixture_sha256=hashlib.sha256(self.fixture_file.read_bytes()).hexdigest(),
                    presentation=self.key,names=self.names,palette=self.palette,arms=arms,
                    diagnostics=diagnostics,plans=self.plans)

def main():
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    parser=argparse.ArgumentParser()
    parser.add_argument("output",type=Path);parser.add_argument("--presentation",choices=list(FILES))
    args=parser.parse_args();args.output.mkdir(exist_ok=True,parents=True)
    for key in ([args.presentation] if args.presentation else FILES):
        data=Experiment(key).execute();write(args.output/(key+".json.gz"),data)
        print(key,len(data["plans"]),sum("failure" in p for p in data["plans"]),flush=True)
if __name__=="__main__":main()
