"""Bounded direct-call inventory and original transport helper controls.

This is a static inventory of named, hash-pinned files plus narrow executed
domain tests. It is not an exhaustive repository or dynamic call-graph proof.
"""
from pathlib import Path
import ast
import hashlib
import json
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
CACHE=HERE/'source_cache'
inventory=json.loads((HERE/'inventory.json').read_text())
for f in inventory:
    data=(CACHE/f['name']).read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert blob==f['sha'], (f['name'],blob,f['sha'])

TARGETS={
    'coordinate_plane_instrument','isometry_from_kraus',
    'qutrit_absorbing_channel_kraus','active_event_projectors',
    'active_qutrit_projectors','sequential_unnormalized',
    'direct_rotation','canonical_transport','polar_split',
    'global_writer','encoding','controller_gate','event_gate',
}

calls=[]
class Visitor(ast.NodeVisitor):
    def __init__(self,filename):
        self.filename=filename
        self.scope=['<module>']
    def visit_FunctionDef(self,node):
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()
    def visit_Call(self,node):
        callee=node.func.id if isinstance(node.func,ast.Name) else (node.func.attr if isinstance(node.func,ast.Attribute) else '')
        if callee in TARGETS:
            calls.append({'file':self.filename,'caller':'.'.join(self.scope),
                          'callee':callee,'line':node.lineno,
                          'expression':ast.unparse(node)})
        self.generic_visit(node)
for f in inventory:
    Visitor(f['name']).visit(ast.parse((CACHE/f['name']).read_text()))

sys.path.insert(0,str(CACHE))
import subspace_holonomy as sh
import event_geometry as eg
import record_dilation as rd

V=rd.isometry_from_kraus(rd.coordinate_plane_instrument())
J=np.zeros((9,3),complex)
for j in range(3):
    J[3*((j+1)%3)+j,j]=1/np.sqrt(2)
    J[3*((j+2)%3)+j,j]=-1/np.sqrt(2)
S=V@V.conj().T
T=J@J.conj().T
Q=S+T
metric=np.eye(9)-(S-T)@(S-T)
assert np.linalg.norm(S@T)<1e-12
assert np.linalg.norm(metric-(np.eye(9)-Q))<1e-12

expected_rejections=[]
def rejected(name,fn):
    try:
        fn()
    except ValueError as exc:
        expected_rejections.append({'test':name,'exception':str(exc)})
    else:
        raise AssertionError('expected rejection: '+name)

rejected('direct_rotation(S,T)',lambda:sh.direct_rotation(S,T))
for j in range(3):
    p=np.outer(V[:,j],V[:,j].conj())
    q=np.outer(J[:,j],J[:,j].conj())
    rejected(f'canonical_transport(v{j},w{j})',lambda p=p,q=q:eg.canonical_transport(p,q))
rejected('polar_split(VJdagger,T)',lambda:sh.polar_split(V@J.conj().T,T))
rejected('polar_split(S_times_T,T)',lambda:sh.polar_split(S@T,T))

# A supplied nonorthogonal intermediate makes the original transport work.
# Its existence does not supply its orientation or make a caller choose it.
v=V[:,0]; w=J[:,0]
middle=(v+w)/np.sqrt(2)
p=np.outer(v,v.conj()); q=np.outer(middle,middle.conj())
unitary=sh.direct_rotation(p,q)
positive_error=float(np.linalg.norm(unitary@p@unitary.conj().T-q))
assert positive_error<1e-12

result={
    'scope':'36 named source files, direct calls plus narrow original-helper domain tests',
    'source_files_verified':len(inventory),
    'direct_calls':calls,
    'transport_metric_rank':int(np.linalg.matrix_rank(metric,tol=1e-12)),
    'transport_metric_nullity':9-int(np.linalg.matrix_rank(metric,tol=1e-12)),
    'expected_rejections':expected_rejections,
    'supplied_intermediate_transport_error':positive_error,
    'all_assertions_passed':True,
    'native_caller_found':False,
    'archive_wide_absence_proved':False,
}
(HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
