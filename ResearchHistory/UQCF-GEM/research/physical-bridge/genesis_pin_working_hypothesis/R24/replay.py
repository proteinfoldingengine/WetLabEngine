"""Use reviewed source blobs from a local Git clone. Never fetch or install."""
import argparse, hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('repository',type=Path,help='WetLabEngine clone with all listed blobs')
args=parser.parse_args()
if not __debug__:raise RuntimeError('Enable assertions')
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
env.pop('PYTHONOPTIMIZE',None)
def run(script):
    return subprocess.check_output([sys.executable,str(script.resolve())],cwd=script.parent,env=env)
if run(root/'check.py')!=(root/'check.txt').read_bytes():raise ValueError('Exact check changed')
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d)
    for name,row in json.loads((root/'inputs.json').read_text()).items():
        path=(tmp/name).resolve()
        if not path.is_relative_to(tmp):raise ValueError(name)
        blob=row['blob']
        raw=subprocess.check_output(['git','-C',str(args.repository),'cat-file','blob',blob])
        if hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()!=blob:raise ValueError(name)
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes(raw)
    for name in ['necessity','redistribution','filter','downstream','always_on','persistence','intrinsic','token_lock']:
        script=tmp/(name+'.py') if name!='filter' else tmp/'check70/dependency_admissibility/replay.py'
        expected=(root if name=='filter' else tmp)/(name+'.txt')
        out=run(script)
        match=out==expected.read_bytes()
        print(name,'byte match' if match else 'different bytes, inspect residuals',out.decode().splitlines()[-1])
        if not match:
            Path(name+'.observed.txt').write_bytes(out)
            raise SystemExit(1)
