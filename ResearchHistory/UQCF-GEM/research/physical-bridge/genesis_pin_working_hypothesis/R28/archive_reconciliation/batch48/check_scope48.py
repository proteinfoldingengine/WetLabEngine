"""Replay the four earlier programs from a physical-bridge checkout, never in place."""
import hashlib
import io
import json
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import zipfile
import numpy as np

pins = {'intact_record_reactivation': {'REACTIVATION_EXECUTED.zip': '2daa5a9d54555e8fedc423f921115efc8d92afda',
                                'README.md': '86e598cea1aa66946fcd89c6b00979f66f732866',
                                'SCOPE.md': '15954059e5c4b7bae05d57923d298c263e467843',
                                'atomic_actualization.py': '3861dcad6b21d5f29a2888603fa94bb32e6d3c2c',
                                'record_dilation.py': '2b722dc944b0c36361265fcdc6e37bc2d841067b'},
 'one_bit_coherent_access': {'README.md': '49b7a1bacddf4ab6e78d63d22f7a66502ad61572',
                             'SCOPE.md': '53d6c79b470e3b99d5c1602eba7180e5847ceed3',
                             'access.py': '74b021edd5a0d67a99407fe22b3e2e2e8dc4bc55',
                             'atomic_actualization.py': '3861dcad6b21d5f29a2888603fa94bb32e6d3c2c',
                             'cut-result.json': 'f62b2e15a534e27cd37855e2ea3d98b0979ceead',
                             'cut.py': 'a903f964e03c62f5df8d5c36eb5accd8d46283e7',
                             'endpoint-result.json': 'cbe91af0679a8c1319612822f31721ab16afd352',
                             'endpoints.py': '3938d1c62e98ad66b75eeb9c9dcff172d869ab30',
                             'record_dilation.py': '2b722dc944b0c36361265fcdc6e37bc2d841067b',
                             'result.json': '9b0e6d579e65a3ea675035e086cfab88a299cb54',
                             'weak_ray.py': '1fb8d150a2e1373a094346dcceb8886e7b37ae65'}}

def check(data, name, digest):
    got = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
    if got != digest:
        raise ValueError(f'Wrong file identity for {name}: {got}')
    return data


def compare(a, b, changes, key=''):
    if type(a) != type(b):
        raise TypeError(key)
    if isinstance(a, dict):
        if a.keys() != b.keys():
            raise ValueError(key)
        for k in a:
            compare(a[k], b[k], changes, key + '/' + k)
    elif isinstance(a, list):
        if len(a) != len(b):
            raise ValueError(key)
        for i, (x, y) in enumerate(zip(a, b)):
            compare(x, y, changes, key + '/' + str(i))
    elif isinstance(a, float):
        if not math.isfinite(a) or not math.isfinite(b) or abs(a-b) > 1e-12:
            raise ValueError(key)
        if a != b:
            changes[key] = abs(a - b)
    elif a != b:
        raise ValueError(key)


def run(root):
    inputs = {}
    for folder, files in pins.items():
        for name, digest in files.items():
            data = check((root / folder / name).read_bytes(), name, digest)
            if name.endswith('.zip'):
                with zipfile.ZipFile(io.BytesIO(data)) as archive:
                    for item in ('reactivation.py','reactivation_result.json','reactivation_run.log'):
                        inputs[item] = archive.read(item)
            elif name.endswith(('.json','.py')):
                if name in inputs and inputs[name] != data:
                    raise ValueError(name)
                inputs[name] = data
    result = dict(python=platform.python_version(), numpy=np.__version__, runs_per_script=2,
                  input_files=sum(len(v) for v in pins.values()), comparisons={})
    for script, target in [('reactivation.py','reactivation_result.json'), ('access.py','result.json'),
                           ('endpoints.py','endpoint-result.json'), ('cut.py','cut-result.json')]:
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                for name, data in inputs.items():
                    if name.endswith('.py'):
                        (Path(tmp) / name).write_bytes(data)
                out = subprocess.check_output([sys.executable,'-EBs',script], cwd=tmp,
                                               env=dict(os.environ, OPENBLAS_NUM_THREADS='1'))
                files = {target: out}
                if script == 'reactivation.py':
                    files = {target: (Path(tmp) / target).read_bytes(), 'reactivation_run.log': out}
                outputs.append(files)
        if outputs[0] != outputs[1]:
            raise ValueError(f'Repeated output differs for {script}')
        for name, data in outputs[0].items():
            changes = {}
            compare(json.loads(inputs[name]), json.loads(data), changes)
            result['comparisons'][name] = dict(byte_identical=(data == inputs[name]),
                                                max_abs_change=max(changes.values(), default=0.0),
                                                changed_floating_values=changes)
    return result


if __name__ == '__main__':
    print(json.dumps(run(Path(sys.argv[1])), indent=2))
