"""Load the pinned producer, independent verifier and prior P1 audit."""
import sys
from pathlib import Path

deps = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent
for directory in ('completed_role_read', 'equal_rank_record', 'local_role_swap'):
    sys.path.insert(0, str(deps / directory))
from slot import cases, producer, verifier
from symmetry import moves_and_priors, originals
from census import certified, prepared
