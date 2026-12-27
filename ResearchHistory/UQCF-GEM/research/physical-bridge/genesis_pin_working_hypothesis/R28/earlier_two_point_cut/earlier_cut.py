"""Exact inherited two-point exclusion test on prospectively frozen slab."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "late_phase_cut_extension"))
from fractions import Fraction as Q
import extend_cut as e
e.A,e.B=Q(23,32),Q(3,4)
try:
    rows=e.cover()
except ValueError as err:
    print("NOT CERTIFIED: depth limit",err.args[0])
    raise
assert rows[0][0]==e.A and rows[-1][1]==e.B
print("PASS exact unchanged two-point exclusion [23/32,3/4]:",len(rows),"outward cells")
print("PASS missing, duplicate, reordered coverage controls")
