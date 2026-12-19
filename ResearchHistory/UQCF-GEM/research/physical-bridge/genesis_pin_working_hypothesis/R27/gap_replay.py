"""Run from R27. Each check gets an isolated Python interpreter."""
import subprocess
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
for name in ("inner_arcs", "gap_floor", "gap_tails", "spectral_gap",
             "same_distances", "release_control", "reflection_bands"):
    print("Checking",name,flush=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name(name+'.py'))],check=True)
print("All checks passed.")
