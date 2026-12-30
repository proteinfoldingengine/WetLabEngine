"""Verify two October studies in a local WetLabEngine repository.

Run python packets41.py /path/to/WetLabEngine with the named revisions
available locally. For an offline export use --export /root containing
<commit>/<repository-relative-path>. No network access or project imports.
The checks establish byte identities and specific textual differences.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

BASE = 'ResearchHistory/UQCF-GEM/research/physical-bridge/'
URL = 'https://github.com/proteinfoldingengine/WetLabEngine/commit/'
SNAPSHOT = '7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0'
STUDIES = [
    ('center_access_growth', 'e3e156d63c0fa505d36c4d2eba7e62fcac124784',
     'd63aea606eb9e73bab812aef2934f799f3bb281a', 9),
    ('center_growth_law_screen', '8667d59b5b067be3d8936794e3d3e167ecf374f7',
     '560731329e33ee2ed85b4c38103c3b16ce15353f', 16),
]


def require(valid, label):
    if not valid:
        raise ValueError(label)


def check(get):
    report = {'archive_snapshot': URL + SNAPSHOT}
    repaired_review = get(SNAPSHOT, BASE + 'analytical_repair/CODEX_ARGUMENT_REVIEW.md')
    for name, head, parent, count in STUDIES:
        prefix = BASE + name + '/'
        original_review = get(SNAPSHOT, prefix + 'ANALYTICAL_REVIEW_RAW.md')
        bound = {}
        for filename in ('source_identities.json','source_packet.json','RESULT.md',
                         'INDEX_APPEND.md','PREREGISTRATION.md'):
            data = get(head, prefix + filename)
            digest = hashlib.sha256(data).hexdigest()
            require(digest.encode() in original_review, name + '/' + filename)
            bound[filename] = data
        ids = json.loads(bound['source_identities.json'])
        packet = json.loads(bound['source_packet.json'])
        require(ids['parent_commit'] == packet['parent_commit'] == parent, name)
        sources = packet['sources']
        require(len(sources) == count, 'embedded file count')
        if isinstance(sources,list):
            sources = {x['path']:x['content'] for x in sources}
        require(len(sources) == len(ids['sources']) == count, 'file count')
        require(set(sources) == {x['path'] for x in ids['sources']}, 'path binding')
        for x in ids['sources']:
            path = x['path']
            data = get(parent, path)
            require(len(data) == x['bytes'], path)
            require(hashlib.sha256(data).hexdigest() == x['sha256'], path)
            require(hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
                    == x['git_blob'], path)
            require(sources[path].encode() == data, path)
        old = bound['RESULT.md']
        new = get(SNAPSHOT,prefix + 'RESULT.md')
        new_digest = hashlib.sha256(new).hexdigest()
        require(new != old and new_digest.encode() in repaired_review, 'repair binding')
        report[name] = dict(original_source_occurrences=count,
                            original_scientific_head=URL+head, source_parent=URL+parent,
                            original_review_hashes_matched=len(bound),
                            original_result_sha256=hashlib.sha256(old).hexdigest(),
                            repaired_result_sha256=new_digest)
        if name == 'center_growth_law_screen':
            stripped = new.split(b'\n\n',2)
            require(stripped[1].startswith(b'**2026-10-16 repair notice:**') and
                    stripped[0]+b'\n\n'+stripped[2]==old,'law-screen notice')
            v15 = sources['ResearchHistory/UQCF-GEM/v15/v15.11/ontology_continuity_audit.py']
            write = sources[BASE+'retained_reader_write/RESULT.md']
            require('Z(A) subset B implies Z(A) subset Z(B)' in v15 and
                    'Z(A) ⊂ B implies Z(A) ⊂ Z(B)' in new.decode(), 'symbol rendering')
            require('does not select it or derive its occurrence.' in write and
                    b'does not select it or declare its occurrence.' in new, 'verb')
            report[name].update(only_change='repair notice',
                                nonliteral_wording=['3.1 subset symbols','3.4 declare vs derive'])
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--export', action='store_true')
    args = parser.parse_args()
    def read(revision,path):
        require(path.startswith('ResearchHistory/UQCF-GEM/') and '..' not in path.split('/'),
                'path outside archive')
        if args.export:
            return (args.root/revision/path).read_bytes()
        return subprocess.check_output(['git','-C',str(args.root),'cat-file','blob',
                                        revision+':'+path])
    print(json.dumps(check(read),indent=2,sort_keys=True))
