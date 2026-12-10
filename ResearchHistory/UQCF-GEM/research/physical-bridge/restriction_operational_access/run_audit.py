"""Run the bounded retrospective audit and retain all process outputs.

Uses the bundled frozen source excerpts and modules. No network or credentials.
"""
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sys
import numpy
import sympy

HERE = Path(__file__).resolve().parent
LOG = HERE/'logs'
LOG.mkdir(exist_ok=True)
CASES = [
    ('support', 'restriction_math/exact.py'),
    ('compression', 'check_compression.py'),
    ('absorber', 'binding_audit/check_binding.py'),
    ('signed_rule', 'genesis_access_source/recheck.py'),
]
results = []
for name, relative in CASES:
    script = HERE/relative
    result = subprocess.run([sys.executable, str(script)], cwd=script.parent,
                            capture_output=True, text=True, timeout=300)
    (LOG/(name+'.stdout.log')).write_text(result.stdout)
    (LOG/(name+'.stderr.log')).write_text(result.stderr)
    entry = {'name': name, 'script': relative, 'returncode': result.returncode,
             'stdout_sha256': hashlib.sha256(result.stdout.encode()).hexdigest(),
             'stderr_sha256': hashlib.sha256(result.stderr.encode()).hexdigest()}
    results.append(entry)
    print(name, 'PASS' if result.returncode == 0 else 'FAIL', flush=True)
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        break
packet = {
    'scope': 'unnumbered retrospective audit and replication',
    'python': platform.python_version(),
    'numpy': numpy.__version__,
    'sympy': sympy.__version__,
    'cases': results,
    'all_assertions_passed': len(results) == len(CASES) and all(x['returncode']==0 for x in results),
    'native_initiation_derived': False,
    'external_review_completed': False,
    'inherited_github_stack_run': False,
    'merge_or_post_merge_audit_completed': False,
}
(HERE/'run_results.json').write_text(json.dumps(packet, indent=2)+'\n')
if not packet['all_assertions_passed']:
    raise SystemExit(1)
