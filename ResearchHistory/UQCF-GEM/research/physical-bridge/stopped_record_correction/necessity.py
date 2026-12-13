"""Two-round necessity of the local anchor, and a matched K2-only alternative."""
import contextlib
import io
import json
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import record_correction as core

prior=core.previous
m=core.m
dag,proj,act=m.dag,m.proj,m.act
z,x,u=m.eye
d=m.d
k=(z-x)/np.sqrt(2)
ell=(z+x)/np.sqrt(2)
tperp=(x-u)/np.sqrt(2)
checks=[]


def check(actual,expected):
    err=float(np.linalg.norm(np.asarray(actual)-expected))
    assert err<1e-10,err
    checks.append(err)


def local_row(operators):
    return [np.kron(m.eye,op) for op in operators]


def one_reported_output(rows,label,rho):
    return sum((act(op,rho) for op in rows[label]),np.zeros_like(rho))


# These weights are computed from the true post-weak pair, before any new output
# completion is applied, and therefore test all candidate completions uniformly.
sample=act(prior.unitary,prior.avg).reshape(3,3,3,3)
rs=sample[1,:,1,:]+sample[2,:,2,:]
rz=sample[0,:,0,:]
check(rz,np.trace(rz)*proj(k))
check(np.linalg.matrix_rank(rs,tol=1e-11),2)
weights={}
for key,v in (("z",z),("x",x)):
    a=np.vdot(v,rs@v).real
    b=np.vdot(v,rz@v).real
    matrix=a*proj(tperp)+b*proj(u)
    values,axes=np.linalg.eigh(matrix)
    lower=(a+b-np.sqrt(a*a+b*b))/2
    check(values[1],lower)
    weights[key]=(a,b,lower,matrix,axes[:,1])


def check_formula(ops):
    check(sum(dag(op)@op for group in ops for op in group),m.eye)
    check(sum(dag(op)@op for op in ops[0]),proj(z))
    check(sum(dag(op)@op for op in ops[2]),proj(u)/3)
    taus=[sum(act(op,proj(v)) for group in ops for op in group) for v in (z,x)]
    predicted=sum(np.trace(weights[key][3]@tau).real for key,tau in zip(("z","x"),taus))/3
    floor=sum(weights[key][2]*(1-np.vdot(z,tau@z).real) for key,tau in zip(("z","x"),taus))/3
    rows=[local_row(group) for group in ops]
    actual=core.first_hits(prior.avg,rows,2)[1]
    check(actual,predicted)
    assert actual+1e-12>=floor
    return actual, floor


rng=np.random.default_rng(365282)
for _ in range(48):
    unitaries=[np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0] for k0 in m.legs]
    unitaries[2]=m.eye
    check_formula([[a@b] for a,b in zip(unitaries,m.legs)])
check_formula([[op] for op in core.branches["two_labels"]])
# Make tau_z or tau_x leak into the actual least-sensitive direction. Keep all
# five probabilities and the complete K2 branch. This attains the bound.
sharp=[]
for selected in ("z","x"):
    images={key:(weights[key][4] if key==selected else z) for key in ("z","x")}
    ops=[]
    for label,native in enumerate(m.legs):
        if label==2:
            ops.append([native])
            continue
        dest=images["z" if label==0 else "x"]
        ops.append([np.outer(dest,native[i,:]) for i in range(3)])
        check(sum(dag(op)@op for op in ops[-1]),dag(native)@native)
    actual,floor=check_formula(ops)
    check(actual,floor)
    sharp.append(actual)

# Relax K0 probability only as a premise (other unprotected label probabilities
# may change). J sends k to z and its orthogonal partner to d.
j=np.outer(z,k.conj())+np.outer(d,ell.conj())
check(dag(j)@j,core.dark)
against=core.writer@proj(u)+np.kron(core.record[0][:,None],j)
check(dag(against)@against,m.eye)
alternative=list(against.reshape(5,3,3))
check(alternative[2],m.legs[2])
check(np.vdot(x,dag(alternative[0])@alternative[0]@x),1)
check(j@k,z)
check(np.linalg.matrix_rank(j,tol=1e-10),2)
rows=[local_row([op]) for op in alternative]
for _ in range(20):
    coeff=rng.normal(size=3)+1j*rng.normal(size=3)
    for mask in (z+u,x+u):
        check(core.first_hits(prior.posterior(m.stock.unit(coeff*mask)),rows,12),0)
check(core.first_hits(prior.conditions["opening_focus"],rows,1)[0],1/110)
print(json.dumps(dict(checks=len(checks),maximum_residual=max(checks),
    quiet_test_weights={key:dict(pointer_S=a,pointer_z=b,minimum_positive_eigenvalue=lower)
        for key,(a,b,lower,_,_) in weights.items()},
    sharp_second_response_at_full_leakage=dict(zip(("z","x"),sharp)),
    k2_only_alternative_quiet_code_rank=2),sort_keys=True,indent=2))
