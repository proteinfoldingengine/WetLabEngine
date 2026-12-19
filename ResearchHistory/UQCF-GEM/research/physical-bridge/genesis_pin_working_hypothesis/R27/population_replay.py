"""Run all new population tests with assertions enabled."""
import os
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
checks = ("writer_strength", "population_arc", "one_cycle_population",
          "five_complex", "shared_excursion", "population_pointer")
for name in checks:
    print("Checking",name,flush=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name(name+".py"))],
                   env={**os.environ, "OPENBLAS_NUM_THREADS":"1"}, check=True)
print("All six population checks passed.")
