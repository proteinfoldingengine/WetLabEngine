"""Run from a clean 04_labeled_lift scratch directory with verified src inputs."""
import tempfile
if not __debug__: raise RuntimeError("Assertions required")
import json,collections,subprocess,concurrent.futures,pathlib
a=collections.defaultdict(dict)
for f in ['labeled_pr169.jsonl','labeled_variants.jsonl']:
 for l in open(f):
  x=json.loads(l);d=a[x['mode']];assert d.setdefault(x['index'],x)==x
def run(job):
 m,start,end=job;f=pathlib.Path(tmp)/str(start+10000*list(a).index(m))
 subprocess.run(['python','labeled_lift.py',str(start),str(end),'900',str(f),m],check=True,stderr=subprocess.DEVNULL)
 assert list(map(json.loads,f.read_text().splitlines()))==[a[m][i] for i in range(start,end)]
 print(m,start,end,flush=True)
with tempfile.TemporaryDirectory() as tmp, concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(run,[(m,k,min(k+400,len(d))) for m,d in a.items() for k in range(0,len(d),400)]))
