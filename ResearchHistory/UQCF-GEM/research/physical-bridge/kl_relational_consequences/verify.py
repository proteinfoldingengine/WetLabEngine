"""Check inherited Git blob IDs, then replay eight self-contained calculations."""
from hashlib import sha1
from pathlib import Path
import subprocess
import sys
root=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without -O")
for f,digest in [["kl_leaf_access/stock/atomic.py","c10ac57f988a439144e21898bd2b33ece0838a9b"],["kl_correction_reference_reuse/stock/reversible.py","79ef0ac81a8f1704e8feaa88007b6d9ff34e7dd6"],["kl_correction_reference_reuse/response.py","fc3623572f5104356d576b67b9bae53bce85b728"],["kl_correction_reference_reuse/pins.json","6c95f56692f907d87a9663000e1771e8a032b291"]]:
    b=(root.parent/f).read_bytes()
    assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==digest,f
print("4 inherited Git blob IDs verified",flush=True)
for name in ["cover","readers","invariants","real","star","noswap","permuted","path"]:
    result=subprocess.check_output([sys.executable,"-B",name+".py"],cwd=root)
    assert result==(root/(name+".txt")).read_bytes(),name
    print(name,"reproduced byte for byte",flush=True)
print("PASS")
