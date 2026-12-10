"""Exact pinned inventory and bounded syntactic caller scan; no execution."""
from pathlib import Path
import ast
import hashlib
import json

HERE = Path(__file__).resolve().parent
archive = json.loads((HERE / 'current15_archive.json').read_text())
inventory = []
calls = []
for entry in archive['files']:
    data = entry['content'].encode()
    blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    assert len(data) == entry['bytes'] and blob == entry['git_blob'], entry['path']
    tree = ast.parse(entry['content'])
    inventory.append({'path': entry['path'], 'bytes': len(data), 'git_blob': blob,
                      'sha256': hashlib.sha256(data).hexdigest()})
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = ast.unparse(node.func)
        if name.split('.')[-1] in {'normalize', '_normalize', 'normalize_four',
                                  'lift_root_path', 'clear_role', 'load_clearance',
                                  'native', 'guards', 'packet'}:
            calls.append({'path': entry['path'], 'line': node.lineno,
                          'function': name, 'call': ast.unparse(node)})
inventory.sort(key=lambda x: x['path'])
calls.sort(key=lambda x: (x['path'], x['line']))
payload = {'snapshot': archive['snapshot'], 'base': archive['base'],
           'python_files': len(inventory), 'inventory': inventory,
           'relevant_direct_calls': calls,
           'direct_normalizer_calls': [c for c in calls if c['function'].split('.')[-1]
                                      in {'normalize', '_normalize', 'normalize_four'}],
           'direct_lift_root_path_calls': [c for c in calls if c['function'].split('.')[-1]
                                          == 'lift_root_path'],
           'scope': 'Syntactic scan of the complete fifteen-file pinned v16.54 Python subtree, including tests. Not general Python call-graph resolution or an archive-wide absence theorem. The scientific native/import chain is inspected separately.'}
assert payload['python_files'] == 15
(HERE / 'current15_scan.json').write_text(json.dumps(payload, indent=2, sort_keys=True) + '\n')
print(json.dumps({'files': payload['python_files'],
    'direct_normalizer_calls': len(payload['direct_normalizer_calls']),
    'direct_lift_root_path_calls': len(payload['direct_lift_root_path_calls']),
    'relevant_calls': len(calls)}, sort_keys=True))
