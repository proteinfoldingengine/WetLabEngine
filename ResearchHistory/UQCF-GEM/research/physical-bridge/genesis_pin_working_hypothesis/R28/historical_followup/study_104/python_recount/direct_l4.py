"""Run the archived L4 calculation uncached with only the stops changed.
Pass a path to kl_chart_model_tests_2026-12 at 66a31a33. Takes several minutes.
"""
import ast
from contextlib import chdir, redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError('Assertions required')
base=Path(sys.argv[1]).resolve()/'04_labeled_lift'
def read(name, expected):
    data=(base/('l4_proof_check.'+name)).read_bytes()
    assert sha256(data).hexdigest()==expected
    return data
src=read('py','5de564aa23b08fa994768cfb80eab1f8808c1d426e366fc1299cb5adb68345bb').decode()
record=read('out.json','c2ee3af63300a6b93ef0b035908b21191e6595fc431c9f610fc5fceb1156abde')
log=read('log','ff81296412aa719c759261f927751546dbc30b2b9b829ac5dce688521014aca7')
def records(data):
    return [ast.literal_eval(d.decode()) for d in re.findall(rb'\{[^{}]+\}',data)]
for original,replacement in [('while time.time()-t0<180:',"while stats['worlds']<76369:"),
                             ('while time.time()-t1<45 and found<3:','while tested<1000 and found<3:')]:
    assert src.count(original)==1
    src=src.replace(original,replacement)
assert sha256(src.encode()).hexdigest()=='8e7d9f8d7323cc191e7ab74e3e702add272519c56594af795b9999cde59ee4eb'
with TemporaryDirectory() as d, chdir(d):
    out=StringIO()
    with redirect_stdout(out):
        exec(compile(src,'l4_proof_check.py','exec'),{})
    direct=records(out.getvalue().encode())
    assert len(direct)==16 and direct==records(log)[:16]
    assert Path('l4_proof_check.out.json').read_bytes()==record
    print('04: 15 checkpoints, final entry and original JSON match',sha256(record).hexdigest())
