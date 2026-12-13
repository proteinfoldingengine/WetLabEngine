"""Run the stock caller and re-evaluate the construction on its corrected writer."""
import contextlib
import io
import json
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as study
m=study.m
eye, z,x,u=study.eye,study.z,study.x,study.u
dag,proj,act=m.dag,m.proj,m.act
w=study.writer
start=study.image_projector(w@study.dark)
end=study.image_projector(np.kron(study.record,study.anchor)@w@study.dark)
errors=[]


def check(actual,expected):
    err=float(np.linalg.norm(np.asarray(actual)-expected))
    assert err<1e-9,err
    errors.append(err)


closed=study.hol.loop_holonomy([start,end])
check(closed,np.eye(15))
p,post=study.hol.sequential_projection(proj(w@x),[end])
check(p,.5)
check(post,proj(study.rotate@w@x))
pz,_=study.hol.sequential_projection(proj(w@z),[end])
check(pz,1)

new=study.branches["anchored"]
stationary=study.density_fixed_point(new)
check(stationary,study.anchor)
dark_planes=[]
found=[]
for idx,op in enumerate(new):
    ker=eye-study.image_projector(dag(op))
    if abs(np.trace(ker)-2)<1e-10 and all(np.linalg.norm((eye-ker)@k@ker)<1e-10 for k in new):
        dark_planes.append(ker)
        found.append(idx)
assert len(dark_planes)>=1
for plane in dark_planes:
    check(plane,study.dark)
# Any candidate common invariant plane with a u component must contain n2 and
# z (K2 and K0). K4 acting on n2 then supplies a third independent direction.
tspan=proj(z)+proj(m.d)
outside=np.linalg.norm((eye-tspan)@new[4]@m.n2)
assert outside>.01
new_writer=study.isometry_from_kraus(tuple(new))
new_start=study.image_projector(new_writer@dark_planes[0])
new_end=study.image_projector(np.kron(study.record,stationary)@new_writer@dark_planes[0])
check(new_start,new_end)
check(study.hol.direct_rotation(new_start,new_end),np.eye(15))
check(sum(dag(op)@proj(u)@op for op in new),5*proj(u)/9)
print(json.dumps(dict(checks=len(errors),maximum_residual=max(errors),
    closed_loop_identity_residual=float(np.linalg.norm(closed-np.eye(15))),
    planar_projection_success_on_x=float(p),postcorrection_dark_labels=found,
    outside_alternative_plane=float(outside),
    second_application_distance=float(np.linalg.norm(new_start-new_end))),
    sort_keys=True,indent=2))
