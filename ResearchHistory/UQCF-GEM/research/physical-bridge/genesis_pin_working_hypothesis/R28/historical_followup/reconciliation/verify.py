"""Offline consistency check. Run python verify.py in the research Git checkout."""
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
PAPER = 'ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md'
ORIGINAL = '3fbb63b53e63e9c84f821ebdb26ff380c9f72181'
LATER = '7b9daa04ecab6745b157b7ceeee74ee3690ae5d6'
FIRST = 'badbbfb305c48172ca55644b66ff0ba9dc2d397d'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_csv(name):
    with (BASE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def manuscript(commit, expected):
    raw = subprocess.check_output(['git', 'show', commit + ':' + PAPER], cwd=BASE)
    if hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest() != expected:
        raise ValueError('Unexpected manuscript at ' + commit)
    return raw.decode('utf-8')


def register(s, count):
    rows = re.findall(r'^\d+\. .+$', s.split('## Evidence register\n')[1], re.M)
    if [int(line.split('.')[0]) for line in rows] != list(range(1, count + 1)):
        raise ValueError('Unexpected register order')
    return {n: digest(line.encode()) for n, line in enumerate(rows, 1)}


def verify():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    old = manuscript(ORIGINAL, 'c7e115bd0b978624d964ad746e5ee17d42fc3c4e')
    new = manuscript(LATER, '5418ef556361eb802a9f859d47d627532c4880ee')
    scoped = manuscript(FIRST, '052732cebcaa7fb22336794c998d1eaf0983f245')
    before, after = register(old, 183), register(new, 188)
    assert old.split('### 1.2 ')[1].split('### 1.3 ')[0] == new.split('### 1.2 ')[1].split('### 1.3 ')[0]
    assert scoped.split('### 5.4 ')[1].split('## 6. ')[0] == new.split('### 5.4 ')[1].split('## 6. ')[0]
    assert register(scoped, 186)[186] == after[186]
    rows = read_csv('historical.csv')
    assert [int(row['id']) for row in rows] == list(range(1, 184))
    sources = read_csv('sources.csv')
    source_urls = {r['url'] for r in sources}
    assert len(source_urls) == len(sources)
    for source in sources:
        assert source['reviewer'] == 'proteinfolding-grokbot'
        assert source['url'].endswith('/pull/284#issuecomment-' + source['id'])
        path = BASE / ('grok-' + source['id'] + '.md')
        if int(source['id']) >= 7895253820:
            assert digest(path.read_bytes()) == source['body_sha256'], source['id']
    for row in rows:
        i = int(row['id'])
        assert row['original_row_sha256'] == before[i]
        assert row['row_sha256_at_7b9daa04'] == after[i]
        assert row['row_changed_at_7b9daa04'] == str(before[i] != after[i])
        assert {row['review'], row['initial_evidence']} <= source_urls
    changes = read_csv('changes.csv')
    assert [int(row['id']) for row in changes] == [i for i in after if before.get(i) != after[i]]
    for row in changes:
        i = int(row['id'])
        assert row['before_sha256'] == before.get(i, '') and row['after_sha256'] == after[i]
    assert Counter(r['initial_status'] for r in rows) == dict(verified=112, reused=16, metadata=9, unverified=46)
    totals = Counter(r['current_status'] for r in rows)
    assert totals == dict(verified=156, reused=16, metadata=11)
    assert Counter(r['current_status'] for r in rows if r['initial_status']=='unverified') == dict(verified=44,metadata=2)
    assert rows[103]['review'].endswith('issuecomment-7896471497')
    expected = [totals[k] for k in ('verified', 'reused', 'metadata', 'unverified', 'disputed')]
    lines = (BASE / 'README.md').read_text(encoding='utf-8').splitlines()
    table = [line for line in lines if line.startswith('| [') and line.count('|') == 7]
    assert [int(x) for x in table[-1].split('|')[2:-1]] == expected
    evidence = json.loads((BASE.parent / 'evidence.json').read_bytes())
    log = [s.split() for s in (BASE / 'coordinator-32.txt').read_text().splitlines()]
    assert len(log) == 32 and all(s[2:] == ['matches', 'coordinator'] for s in log)
    assert {s[0]: s[1] for s in log} == {i: item['stdout_sha256'] for i, item in evidence.items() if 'inputs' in item}
    for i, reference in (('35','287b3d5ee884edb94ffa4987f5a457808af5ff3116d807223a3dba41821dd5a1'),
                         ('36','9d8bbe34f8d9061ec2cc94d334bdb6ae9d2c645373424ed07a2c648a671580a1')):
        folder = BASE.parent / 'recovered' / i
        assert digest((folder / 'results.json').read_bytes()) == reference
        entries = (folder / 'MANIFEST.sha256').read_text().splitlines()
        assert len(entries) == 4
        for line in entries:
            expected_hash, name = line.split()
            assert Path(name).name == name and digest((folder / name).read_bytes()) == expected_hash
    assert digest((BASE.parent / 'recovered/104/twin_analog.out.json').read_bytes()) == '4e528f10a034c945d8168f8b42cbd219e84ddfcd62b0d10e183d7a9700ccf45a'
    print('183 original entries, 6 edited rows and 5 additions checked.')
    print('Current historical counts', dict(totals))
    print('Content identity and accounting only. Scientific scope is in the linked reviews.')


if __name__ == '__main__':
    verify()
