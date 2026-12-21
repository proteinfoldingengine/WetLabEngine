import json, os, pathlib, subprocess, tempfile
from collections import Counter
from pathlib import Path
tool=str(Path(__file__).with_name("access.py").resolve())
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    os.environ['WLE_LEDGER']=tmp+'/ledger'
    def call(*args,fail=False):
        p=subprocess.run(['python3',tool,*args],text=True,capture_output=True)
        assert bool(p.returncode)==fail,(p.returncode,p.stderr)
        return p.stdout.strip()
    k=call('start','test')
    call('receipt',k,fail=True)
    call('api',k)
    call('run',k,'--','sh','-ec',"""
        git init -q -b main redacted-repo
        git -C redacted-repo -c user.name=Test -c user.email=test@example.invalid commit -q --allow-empty -m 'omit_me'
        git clone -q --no-local redacted-repo copy
        git -C copy checkout -q -b redacted-branch
        git -C copy fetch origin
        git -C copy switch main
    """)
    call('reuse',k)
    call('run',k,'--','git','-C','copy','checkout','does-not-exist',fail=True)
    call('run',k,'--','git','clone','does-not-exist','not-created',fail=True)
    call('receipt','../x',fail=True)
    r=call('receipt',k)
    print(r)
    assert all(x not in r+Path('ledger',k).read_text() for x in ['redacted','omit_me','test@example','does-not-exist',tmp])
    assert Counter(x.split('=')[-1] for x in r.split()[2:])==Counter(['api','start','init','clone','checkout','fetch','switch','reuse','checkout-failed','clone-failed'])
    call('run',k,'--','true')
    assert call('receipt',k).endswith("=gap-incomplete")
