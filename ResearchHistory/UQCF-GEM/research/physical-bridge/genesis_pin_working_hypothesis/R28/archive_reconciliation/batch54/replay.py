"""Run from v15.46 directory in the v15.46 tree with inventory-pinned inputs with Python 3.13.5."""
from pathlib import Path
from hashlib import sha256
import evidence_preflight as a, native_record_trace as b, native_record_search as b2
import stage_c_contract as sc, stage_c_nonuniqueness as sn, stage_c_verify as sv, stage_c_gate as sg
root=Path.cwd().parents[3]
docs=Path('docs')
c=sc.load_contract(root)
w=sn.find_witness(c)
v=sv.verify_witness(c,w)
results=[
('A',a,a.preflight(root,(docs/'INPUT_TYPE_INVENTORY.json').read_bytes(),(docs/'SOURCE_INTERFACE_SUBMISSIONS.json').read_bytes(),inventory_pin='fadf983aee8aae196d2e8a960673901d03c994f3')),
('B',b,b.trace_candidate(root)),
('B2',b2,b2.audit_scope(root)),
('C',sg,sg.adjudicate(c,w,v))]
for name,module,result in results:
    raw=module.canonical_bytes(result)
    assert raw==(docs/f'STAGE_{name}_RESULTS.json').read_bytes(),name
    print(name,sha256(raw).hexdigest())
