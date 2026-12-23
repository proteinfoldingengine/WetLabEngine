"""One fixed next-gate effect for five reached histories.

Run with no arguments for exact arithmetic. Pass the pinned physical-bridge
directory to compare with the archived NumPy programs and manifest as well.
"""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

# In order x,u write each pointer density as D r D, D=diag(sqrt(3),1).
# A return is encoded below as (rho_xx, rho_xu/sqrt(3), rho_uu).
def block(a, b, c, e, scale):
    # Apply an integer matrix [[a,b],[c,e]] to r=[[3,-2],[-2,5]]/14.
    # The physical amplitude matrix is sqrt(scale) D [[a,b],[c,e]] D^-1.
    def bilinear(x, y, z, w):
        return scale * Q(3*x*z - 2*(y*z+x*w) + 5*y*w, 14)
    out = (3*bilinear(a,b,a,b), bilinear(a,b,c,e), bilinear(c,e,c,e))
    weight = out[0] + out[2]
    return weight, tuple(v/weight for v in out)


def exact():
    pa, A = block(2,0,0,1, Q(1))
    pb, B = block(9,1,3,9, Q(1,36))
    pc, C = block(0,-1,3,0, Q(1,18))
    assert (pa,pb,pc) == (Q(41,14), Q(40,21), Q(1,6))
    rows = (A,B,C)
    assert all(x+u == 1 and x*u > 3*y*y for x,y,u in rows)
    (a,b,c),(e,f,h),(i,j,k) = rows
    det = a*(f*k-h*j)-b*(e*k-h*i)+c*(e*j-f*i)
    assert det == Q(-437,18368)
    coeff = (7011,-7360,2534)
    combine = lambda row: sum(v*n for v,n in zip(row,coeff))/2185
    assert tuple(map(combine, zip(*rows))) == (1,0,0)
    targets = tuple(Q(2,3)*x for x,y,u in rows)
    assert targets == (Q(24,41), Q(53,120), Q(5,21))
    threshold = combine(targets)
    assert max(targets) < Q(3,5) < threshold == Q(2,3)
    error_bound = (threshold-Q(3,5))*2185/sum(map(abs,coeff))
    assert error_bound == Q(19,2205)
    # In-plane carrier x gives labels 3,4,1 in proportions 1/4,1/4,1/2.
    p3 = pc/(pb+pc)/4
    assert (pb/(pb+pc),p3) == (Q(80,87),Q(7,348))
    return rows, dict(
        order=['quiet_x/0','quiet_in_plane/0','quiet_in_plane/3'],
        pointer_entries=['xx','xu/sqrt(3)','uu'],
        densities=[list(map(str,row)) for row in rows],
        determinant=str(det), numerator=coeff, denominator=2185,
        target_pass=list(map(str,targets)), threshold=str(threshold),
        lower_bound_max_return_error_at_d_3_over_5_with_exact_skips=str(error_bound))


def archived(root, manifest, rows):
    import contextlib
    import io
    import numpy as np
    for src in json.loads(manifest.read_text())['files']:
        if hashlib.sha256((root/src['path']).read_bytes()).hexdigest() != src['sha256']:
            raise ValueError(src['path'])
    sys.path.insert(0, str(root/'repeated_quiet_receiver'))
    with contextlib.redirect_stdout(io.StringIO()):
        import two_rounds as run
    m = run.m
    def check(a,b):
        np.testing.assert_allclose(a,b,atol=1e-12,rtol=0)
    z,x,u = m.z,m.x,m.u
    gate = np.kron(m.eye,m.p0)
    embed = np.kron(m.eye,z[:,None])
    H = embed.conj().T @ run.unitary.conj().T @ gate @ run.unitary @ embed
    check(H,np.diag([1/2,2/3,0]))
    # At the threshold both a pure and a mixed flag suffice for this statistic.
    R = np.diag([1.,0.])
    P = np.eye(2)-R
    flags = [m.proj(np.sqrt([1/3,2/3])),np.diag([1/3,2/3])]
    effect = np.kron(gate,np.eye(2)) + np.kron(np.kron(H*1.5,m.proj(z)),P)
    ev = np.linalg.eigvalsh(effect)
    assert ev[0] >= -1e-12 and ev[-1] <= 1+1e-12
    A,B,C = [np.array([[0,0,0],[0,float(a),np.sqrt(3)*float(b)],
                      [0,np.sqrt(3)*float(b),float(c)]]) for a,b,c in rows]
    tests = [('quiet_x',0,A,1,24/41), ('quiet_in_plane',0,B,80/87,53/120)]
    for name,tau,w,g in [('quiet_in_plane',C,7/348,5/21),('quiet_perp',m.proj(z),5/688,1/2)]:
        tests += [(name,3,tau,w,g),(name,4,tau,w,1),(name,1,tau,2*w,1/2)]
    for name,j,tau,w,g in tests:
        state = m.act(run.unitary, run.conditions[name])
        out = m.act(run.legs[j],state)/w
        ray = {0:z,3:z,4:x,1:(x+z)/np.sqrt(2)}[j]
        check(out,np.kron(tau,m.proj(ray)))
        returns = j in (0,3)
        check(np.trace(gate @ (m.act(run.unitary,out) if returns else out)),g)
        for flag in flags:
            check(np.trace(effect @ np.kron(out,flag if returns else R)),g)
    return dict(histories=len(tests),flag_models=len(flags),absolute_tolerance=1e-12)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    rows, result = exact()
    if len(sys.argv)>1:
        sys.dont_write_bytecode = True
        result['replay'] = archived(Path(sys.argv[1]).resolve(),
                                    Path(__file__).with_name('manifest.json'),rows)
    print(json.dumps(result,indent=2))
