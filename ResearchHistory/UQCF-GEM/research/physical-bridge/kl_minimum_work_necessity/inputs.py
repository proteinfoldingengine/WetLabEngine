"""Verify all upstream Git blob IDs before replay."""
import hashlib,json,sys,runpy
from pathlib import Path
if not __debug__: raise RuntimeError('Run without -O')
root=Path(__file__).resolve().parent
base=root.parent/'kl_leaf_access'
stock=root/'stock'
def verify(p,sha):
 raw=p.read_bytes()
 assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha,p
for name,sha in json.loads((base/'pins.json').read_text()).items():verify(base/'stock'/name,sha)
for name,item in json.loads((root/'sources.json').read_text()).items():verify(stock/name,item['sha'])
sys.path[:0]=[str(base/'stock'),str(stock)]
atlas=runpy.run_path(str(base/'stock'/'orbit_probe.py'))
