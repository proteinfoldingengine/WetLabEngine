"""Check the exact inherited blobs and reproduce all recorded outputs offline."""
from pathlib import Path
from hashlib import sha1
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run without -O")
root = Path(__file__).resolve().parent
p = "kl_correction_reference_reuse/"
pins = {
    p+"pins.json": "6c95f56692f907d87a9663000e1771e8a032b291",
    p+"response.py": "fc3623572f5104356d576b67b9bae53bce85b728",
    p+"repeat.py": "7094f3a294fb11ee371b0722f2e20cbca4446ee8",
    p+"stock/reversible.py": "79ef0ac81a8f1704e8feaa88007b6d9ff34e7dd6",
    "kl_leaf_access/stock/atomic.py": "c10ac57f988a439144e21898bd2b33ece0838a9b",
}
for rel, expected in pins.items():
    data = (root.parent/rel).read_bytes()
    blob = b"blob " + str(len(data)).encode() + b"\0" + data
    if sha1(blob).hexdigest() != expected:
        raise RuntimeError("Input changed: "+rel)
if (root.parent/p/"stock/atomic.py").exists():
    raise RuntimeError("Unexpected shadow copy of atomic.py")
print("5 inherited blob IDs match")
for name in ("leaves","receipts","flow","incomparable","reverse","phase","split"):
    result = subprocess.check_output([sys.executable,"-B",name+".py"],cwd=root)
    if result != (root/(name+".txt")).read_bytes():
        raise RuntimeError("Output mismatch: "+name)
    print(name, "byte match")
print("PASS")
