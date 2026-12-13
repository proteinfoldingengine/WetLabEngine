"""Settle the stopped writer's intrinsic quiet plane on its stationary carrier ray."""
import contextlib
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"repeated_quiet_receiver"))
sys.path.insert(0,str(root/"rank_access_frontier"))
import subspace_holonomy as hol
with contextlib.redirect_stdout(io.StringIO()):
    import two_rounds as previous
m = previous.m
stock = m.stock
from record_dilation import isometry_from_kraus

def git_blob(module):
    data=Path(module.__file__).read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()

assert git_blob(hol)=="b98ed71c7faa01a501c6de62b269d4b5ff2645c5"
assert git_blob(previous)=="2db9bc9c30e99cdfac0e14e4a53976596e5ed64b"
dag,proj=m.dag,m.proj
z,x,u=m.eye
record=np.eye(5,dtype=complex)
eye=m.eye
joint=np.eye(15)
counts=Counter()
errors=[]
rng=np.random.default_rng(365044)


def check(label,actual,expected):
    err=float(np.linalg.norm(np.asarray(actual)-expected))
    assert err<1e-9,(label,err)
    counts[label]+=1
    errors.append(err)


def image_projector(columns):
    left,s,_=np.linalg.svd(columns,full_matrices=False)
    occupied=left[:,s>1e-10]
    return occupied@dag(occupied)


def density_fixed_point(legs):
    # Column-vectorization, with trace normalization after finding the fixed line.
    superoperator=sum(np.kron(k.conj(),k) for k in legs)
    _,s,right=np.linalg.svd(superoperator-np.eye(9))
    check("fixed_space_dimension",sum(s<1e-10),1)
    fixed=right[-1].conj().reshape(3,3,order="F")
    fixed/=np.trace(fixed)
    return (fixed+dag(fixed))/2


def derive(legs):
    anchor=density_fixed_point(legs)
    candidates=[]
    for index,k in enumerate(legs):
        kernel=eye-image_projector(dag(k))
        if np.trace(kernel).real>1.5 and all(np.linalg.norm((eye-kernel)@j@kernel)<1e-10 for j in legs):
            candidates.append((index,kernel))
    check("unique_resolved_dark",len(candidates),1)
    index,dark=candidates[0]
    writer=isometry_from_kraus(tuple(legs))
    initial=image_projector(writer@dark)
    anchored=image_projector(np.kron(record,anchor)@writer@dark)
    correction=hol.direct_rotation(initial,anchored)
    check("carried_range",m.act(correction,initial),anchored)
    return index,anchor,dark,writer,correction


index,anchor,dark,writer,rotate=derive(m.legs)
check("original_label",index,2)
check("anchor",anchor,proj(z))
check("dark",dark,eye-proj(u))
check("operator_norm_gap",np.linalg.norm(image_projector(writer@dark)-image_projector(np.kron(record,anchor)@writer@dark),ord=2),1/np.sqrt(2))
b=(record[1]+record[4])/np.sqrt(2)
p=(z+2*x)/np.sqrt(5)
one=joint+np.kron(proj(b),m.move(p,z)-eye)
r=m.move(m.n1,z)
two=joint+np.kron(proj(record[1]),r-eye)+np.kron(proj(record[4]),r@r-eye)
unchanged_loss=joint+np.kron(proj(record[1]),r-eye)+np.kron(proj(record[2]),m.move(m.n2,z)-eye)
corrections=dict(identity=joint,anchored=rotate,one_mode=one,two_labels=two,
                 original_loss_transport=unchanged_loss)
branches={}
fixed_outputs={}
for name,unitary in corrections.items():
    check("unitary",dag(unitary)@unitary,joint)
    corrected=unitary@writer
    branches[name]=list(corrected.reshape(5,3,3))
    check("complete",dag(corrected)@corrected,eye)
    if name in ("anchored","one_mode","two_labels"):
        check("anchored_code",(joint-np.kron(record,anchor))@corrected@dark,0.)
        check("retained_full_hit_branch",branches[name][2],m.legs[2])
        # Check preservation and recovery of unknown quiet states and matrix units.
        embed=corrected.reshape(5,3,3)[:,0,:]@eye[:,:2]
        check("reference_isometry",dag(embed)@embed,np.eye(2))
        for i in range(2):
            for j in range(2):
                unit=np.outer(eye[i],eye[j])
                rec=m.act(corrected,unit).reshape(5,3,5,3)
                tag=np.einsum("aibi->ab",rec)
                check("recovered_matrix_unit",dag(embed)@tag@embed,unit[:2,:2])
        phases=[m.act(embed,proj(np.array([1,sign])/np.sqrt(2))) for sign in (-1,1)]
        check("coherent_phase_difference",np.abs(np.linalg.eigvalsh(phases[0]-phases[1])).sum()/2,1)
        check("resolved_phase_difference",np.diag(phases[0]-phases[1]),0)
    effects=[dag(op)@op for op in branches[name]]
    fixed_outputs[name]=dict(
        quiet_input_x=[float(np.vdot(x,e@x).real) for e in effects],
        label_one_on_u=float(np.vdot(u,effects[1]@u).real),
        effect_changes=[float(np.linalg.norm(e-dag(k)@k)) for e,k in zip(effects,m.legs)],
        quiet_cost=float(np.linalg.norm((corrected-writer)@dark)**2))
check("canonical_cost",fixed_outputs["anchored"]["quiet_cost"],2-np.sqrt(2))
check("label_cost",fixed_outputs["two_labels"]["quiet_cost"],1.5-1/np.sqrt(2))
check("all_effects_preserved",fixed_outputs["two_labels"]["effect_changes"],np.zeros(5))
check("direct_redistribution",fixed_outputs["anchored"]["quiet_input_x"],[0,.5,0,.5,0])
check("mode_redistribution",fixed_outputs["one_mode"]["quiet_input_x"],
      [0,(3+np.sqrt(5))/8,0,.25,(3-np.sqrt(5))/8])
check("anchor_mode",np.kron(b.conj(),eye)@writer@x,np.sqrt(5/8)*p)

# Complex changes of coordinates, Kraus phases and outcome reordering.
for _ in range(20):
    basis=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
    order=rng.permutation(5)
    phases=np.exp(2j*np.pi*rng.random(5))
    ordered=[phase*basis@m.legs[i]@dag(basis) for i,phase in zip(order,phases)]
    tag_frame=np.diag(phases)@record[order]
    frame=np.kron(tag_frame,basis)
    idx,a,d,v,rot=derive(ordered)
    check("transported_label",order[idx],2)
    check("transported_anchor",a,m.act(basis,anchor))
    check("transported_dark",d,m.act(basis,dark))
    check("covariant_correction",rot,m.act(frame,rotate))

# Dephase the native record before the candidate correction, then use all joint
# paths i->j without combining their amplitudes. K2 remains the reported hit j.
def transition_rows(unitary,dephase):
    blocks=unitary.reshape(5,3,5,3)
    if dephase:
        return [[np.kron(eye,blocks[j,:,i,:]@m.legs[i]) for i in range(5)] for j in range(5)]
    return [[np.kron(eye,k)] for k in (unitary@writer).reshape(5,3,3)]


def first_hits(state,rows,depth):
    remaining=state.copy()
    hits=[]
    for _ in range(depth):
        contacted=m.act(previous.unitary,remaining)
        outputs=[previous.channel(row,contacted) for row in rows]
        hits.append(float(np.trace(outputs[2]).real))
        remaining=outputs[0]+outputs[1]+outputs[3]+outputs[4]
        check("mass_balance",np.trace(remaining)+sum(hits),1)
    return hits


table={}
for name,unitary in corrections.items():
    table[name]={}
    for read in (False,True):
        rows=transition_rows(unitary,read)
        records={label:first_hits(state,rows,8) for label,state in previous.conditions.items()}
        table[name]["dephased" if read else "coherent"]={key:vec[:2] for key,vec in records.items()}
        check("first_focus",records["opening_focus"][0],1/110)
        if name=="two_labels" or (name in ("anchored","one_mode") and not read):
            for label,vec in records.items():
                if label.startswith("quiet"):
                    check("no_false_response",vec,0)
        if name in ("anchored","one_mode") and read:
            assert records["quiet_in_plane"][1]>1e-5
        if name=="original_loss_transport":
            check("uncorrected_survival_contribution",records["quiet_in_plane"][1],7/2088)
print(json.dumps(dict(counts=dict(counts),max_residual=max(errors),
    output_controls=fixed_outputs,first_hit_probabilities=table),
    indent=2,sort_keys=True))
