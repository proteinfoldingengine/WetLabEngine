"""Pin dependencies already present on the research branch."""
import sys, runpy
from pathlib import Path
from hashlib import sha1
from contextlib import redirect_stdout
from io import StringIO
if not __debug__:
    raise RuntimeError('Run without -O')
ROOT=Path(__file__).resolve().parent.parent
src=ROOT/'kl_correction_reference_reuse'
chart=ROOT/'kl_leaf_access'/'stock'
def pin(path,expected):
    data=path.read_bytes()
    assert sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==expected,path
pin(chart/'atomic.py','c10ac57f988a439144e21898bd2b33ece0838a9b')
pin(chart/'pr169_replay.py','96f4436608d080bc1f3441b3f3eb64560b0a7aab')
pin(chart/'orbit_probe.py','45eaeb0df71e6f6a5d9e205332f3bc015fcb4c8b')
def replay():
    pin(src/'response.py','fc3623572f5104356d576b67b9bae53bce85b728')
    pin(src/'stock'/'reversible.py','79ef0ac81a8f1704e8feaa88007b6d9ff34e7dd6')
    with redirect_stdout(StringIO()):
        return runpy.run_path(str(src/'response.py'))
