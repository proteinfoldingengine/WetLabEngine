"""Rebuild v15.17–21 HTMLs from a frozen demos directory, without video."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

def check(ok,label):
    if not ok:
        raise ValueError(label)

def verify(path,record):
    data = path.read_bytes()
    check(len(data)==record["bytes"] and hashlib.sha256(data).hexdigest()==record["sha256"]
          and hashlib.sha1(b"blob %d\0"%len(data)+data).hexdigest()==record["blob"],path)
    return data

def run(demos,out):
    mf=Path(__file__).resolve().with_name("prior-assets.json").read_bytes()
    check(hashlib.sha256(mf).hexdigest()=="6d83d8e17b24cd68a828022cd03555b1b6188ece631fe00f17cf11caf2c115d0","manifest")
    meta=json.loads(mf)
    out.mkdir(exist_ok=False,parents=True)
    for f in meta["inputs"]:
        p=out/"sources"/f["path"]
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(verify(demos/f["path"],f))
    env=dict(PATH=os.environ.get("PATH",""),HOME=str(out),TMPDIR=str(out),
             OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
    for name,r in meta["assets"].items():
        wd=out/"sources"/r["source"]
        target=out/"render"/r["source"]
        subprocess.run([sys.executable,"-EBs","replay.py","--out",str(target)],
                       cwd=wd,env=env,check=True,timeout=300)
        raw=verify(target/name,r)
        prefix,suffix=(wd/"viewer.html").read_bytes().split(b"__DATA__")
        check(raw.startswith(prefix) and raw.endswith(suffix),name)
        data=json.loads(raw[len(prefix):-len(suffix)])
        check(data==json.loads((target/"replay_data.json").read_bytes()),name)
        (out/name).write_bytes(raw)
        print(name,"matched the recorded output")

if __name__=="__main__":
    if len(sys.argv)!=3:
        raise SystemExit("python prior-assets.py DEMOS NEW_OUTPUT_DIRECTORY")
    run(*[Path(x).resolve() for x in sys.argv[1:]])
