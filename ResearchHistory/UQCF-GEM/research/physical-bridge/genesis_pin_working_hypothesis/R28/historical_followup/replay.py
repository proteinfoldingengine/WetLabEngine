"""Offline replay in a separate scratch directory. Use a full WetLabEngine clone with the cited PR objects fetched.
Run in a disposable environment after inspecting the pinned scripts. Requires NumPy and SymPy.
Example: python replay.py 99 100 102 103 109 112 114 117 123
"""
import hashlib, io, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path

def git_blob(data):
    return hashlib.sha1(b'blob %d\0' % len(data)+data).hexdigest()

def read_blob(pin):
    data = subprocess.check_output(['git', 'cat-file', 'blob', pin])
    if git_blob(data) != pin:
        raise ValueError(f'Git blob mismatch: {pin}')
    return data

def pinned_inputs(inputs):
    # An archived script's Git-style hash identifies its bytes, but it may
    # never have been committed as a standalone Git object. Read only named
    # inputs, never extract archive paths or stage previously saved outputs.
    archives = {name: read_blob(pin) for name, pin in inputs.items()
                if name.endswith('.zip')}
    members = {}
    for data in archives.values():
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            for entry in archive.infolist():
                name = entry.filename
                if name not in inputs or name in archives or entry.is_dir():
                    continue
                if name in members:
                    raise ValueError(f'Ambiguous ZIP member: {name}')
                source = archive.read(entry)
                if git_blob(source) != inputs[name]:
                    raise ValueError(f'ZIP member hash mismatch: {name}')
                members[name] = source
    for name, pin in inputs.items():
        if name in members:
            yield name, members[name]
        elif name in archives:
            yield name, archives[name]
        else:
            yield name, read_blob(pin)

def replay(index, item):
    if 'inputs' not in item:
        raise ValueError(f'{index} requires the separate procedure in README')
    with tempfile.TemporaryDirectory() as root:
        for name, data in pinned_inputs(item['inputs']):
            if not (Path(root)/name).resolve().is_relative_to(root):
                raise ValueError(name)
            dst=Path(root)/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(data)
        cmd=item['command'].split()
        if cmd[:2]!=['python','-B']:
            raise ValueError(cmd)
        stdout=subprocess.check_output([sys.executable,*cmd[1:]],cwd=root,timeout=600,
            env={'PATH':os.environ['PATH'],'HOME':root,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
        h=hashlib.sha256(stdout).hexdigest()
        match=h==item['stdout_sha256']
        if 'generated_result_sha256' in item:
            name={'154':'reactivation_result.json','155':'guard_result.json'}.get(index,'result.json')
            result=stdout if index=='158' else (Path(root)/name).read_bytes()
            match &= hashlib.sha256(result).hexdigest()==item['generated_result_sha256']
        print(index,h,'matches coordinator' if match else 'inspect environment and numeric differences')
        return match

if __name__=='__main__':
    items=json.loads(Path(__file__).with_name('evidence.json').read_text())
    keys=sys.argv[1:] or [i for i,v in items.items() if 'inputs' in v]
    sys.exit(0 if all([replay(i,items[i]) for i in keys]) else 1)
