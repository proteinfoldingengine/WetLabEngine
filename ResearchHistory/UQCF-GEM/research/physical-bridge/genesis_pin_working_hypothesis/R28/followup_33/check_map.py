"""Check the 33 study mappings and the adopted text without network access.
Example: python -B check_map.py /path/to/genesis_pin_working_hypothesis
No Git history is required. Use verify.py for the separate executable replays.
"""
import csv
import hashlib
from pathlib import Path
import re
import sys


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def load(name):
    with Path(__file__).with_name(name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def require(valid, label):
    if not valid:
        raise ValueError(label)


root = Path(sys.argv[1])
adopted = root / 'REVISION_28_ADOPTED.md'
require(blob(adopted) == '50d13ad25f6f943d42226aefe379dcaee732d93e', 'changed adopted edition')
text = adopted.read_text(encoding='utf-8')
register = text.split('## Evidence register', 1)[1]
refs = {int(i): entry for i, entry in re.findall(r'^([0-9]+)\. (.+)$', register, re.M)}
require(sorted(refs) == list(range(1, 190)), 'adopted register')
rows = load('studies.csv')
runs = load('runs.csv')
require(len(rows) == 33 and len(runs) == 34, 'row totals')
require(len({r['source_commit'] for r in rows}) == 33, 'distinct commits')
require(len({r['report'] for r in rows}) == 33, 'distinct reports')
prior = '0c769f0e5a4d4a60314511270f311693aaf9ec05'
path = 'ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/'
by_script = {r['program']: r for r in runs}
files = {}
cited = 0
for i, row in enumerate(rows, 1):
    require(int(row['row']) == i and row['parent'] == prior, 'ancestry at row %d' % i)
    prior = row['source_commit']
    name = row['report']
    require(re.fullmatch(r'[A-Z_]+\.md', name), name)
    require(row['source_url'] == 'https://github.com/proteinfoldingengine/WetLabEngine/blob/'
            + prior + '/' + path + name, 'report URL ' + name)
    files[name] = row['report_blob']
    require('### ' + row['section'] + ' ' in text, 'section ' + row['section'])
    ref = row['adopted_reference']
    if ref:
        require('/R27/' + name in refs[int(ref)], 'incorrect reference ' + ref)
        cited += 1
    else:
        require('/R27/' + name not in register, 'missing prior citation for ' + name)
    programs = row['programs'].split()
    require(len(programs) == (2 if i == 26 else 1), 'program count ' + name)
    require(sorted(by_script[p]['log'] for p in programs) == sorted(row['outputs'].split()), name)
    for script in programs:
        run = by_script[script]
        files[script] = run['program_blob']
        files[run['log']] = run['log_blob']
require(prior == 'b0834f533abee278daff12b4ddaff19816232660' and cited == 16, 'comparison endpoints')
require(len(files) == 101, 'evidence inventory')
for name, digest in files.items():
    require(Path(name).name == name and blob(root / 'R27' / name) == digest, 'invalid evidence ' + name)
print('Adopted 189-entry edition unchanged. 33 linked commits, 16 prior citations, 17 additional sources.')
print('101 original file identities matched, including 34 programs and 34 logs.')
