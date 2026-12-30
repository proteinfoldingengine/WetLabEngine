"""Read-only replay of the selected v15.83 witness. Requires mpmath 1.3.0.

Usage: python loop39.py [archive39] > loop39.json
Only the two archived RESULT.json files are read. No historical code is loaded.
"""
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

import mpmath
from mpmath import mp

mp.dps = 220  # Squaring the very small third singular value costs about 126 digits.
TOL = mp.mpf('1e-60')
TIGHT = mp.mpf('1e-90')
INDICES = [13,16,22,25,27,29,37,39,46,50,66,77]
PINS = {
    '82':'a60feb6ab4506e8049d72c6a4e85627ae6f9137e3509aa9da44e14f6f151df56',
    '83':'bb2299a633e857beeabce7b05208b9c924d88b3bbceb1f033f772657457c7166',
}
EDGES = [[0,1],[1,2],[2,0]]
DELTAS = ['1e-3','1e-5','1e-7']
CUTS = [mp.mpf(k) for k in ['1e-9','1e-10','1e-11']]
I = mp.eye(3)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def pinned(data, v):
    check(hashlib.sha256(data).hexdigest() == PINS[v], 'archive hash '+v)
    return json.loads(data)


def maximum(A):
    return max(abs(x) for x in A)


def trace(A):
    return mp.fsum(A[i,i] for i in range(A.rows))


def frob(A):
    return mp.sqrt(mp.fsum(abs(x)**2 for x in A))


def pauli(axis, site):
    # Basis |abc>, with site zero the high bit. Preserve the complex Y phase.
    B = mp.zeros(8)
    bit = 4 >> site
    for col in range(8):
        sign = -1 if col & bit else 1
        if axis == 'Z':
            B[col,col] = sign
        else:
            B[col ^ bit,col] = 1 if axis == 'X' else mp.j*sign
    return B


def polar(C, keep):
    # Right spectral calculus, no archived singular vectors or SVD call.
    ev, W = mp.eigsy(C.T*C)
    check(min(ev)>0, 'finite midpoint or side is singular')
    s = [mp.sqrt(ev[j]) for j in (2,1,0)]
    V = mp.zeros(3)
    for j in range(keep):
        w = W[:,2-j]
        V += (C*w)*w.T/s[j]
    check(maximum(V*V.T*V-V)<TIGHT, 'partial isometry')
    check(maximum(V.T*C-C.T*V)<TIGHT, 'polar symmetry')
    check(min(mp.eigsy(V.T*C, eigvals_only=True))>=-TIGHT, 'positive factor')
    limit = mp.mpf('1e-45') if keep==2 else TIGHT
    check(maximum(C-V*(V.T*C))<limit, 'polar reconstruction')
    if keep == 3:
        check(maximum(V.T*V-I)<TIGHT, 'orthogonality')
    return V,s


def power_rows(L):
    P = L.T*L
    ev, U = mp.eigsy(I-P)
    check(max(abs(a-b) for a,b in zip(ev,[0,0,1]))<TIGHT, 'initial support rank')
    # Loss at each traversal is a single normal component.
    normal = U[:,2]
    obs = mp.zeros(4,3)
    rows, B, gram = [], I, mp.zeros(3)
    for n in range(1,5):
        obs[n-1,:] = normal.T*B
        gram += B.T*(I-P)*B
        B = L*B
        A = B.T*B
        G = I-A
        check(maximum(G-gram)<TIGHT, 'telescoping loss')
        check(maximum(G-obs.T*obs)<TIGHT, 'stacked normal constraints')
        loss = list(mp.eigsy(G, eigvals_only=True))
        check(min(loss)>-TIGHT and max(loss)<1+TIGHT, 'contraction')
        # These decompositions do not enter polar extraction.
        s = list(mp.svd_r(B,compute_uv=False))
        ss = list(mp.svd_r(obs,compute_uv=False))
        dims = [sum(abs(x)<c for x in loss) for c in CUTS]
        sdims = [sum(x*x<c for x in ss) for c in CUTS]
        check(dims==sdims, 'inconsistent lossless dimensions')
        rows.append(dict(n=n, matrix=B.tolist(), singular_values=s,
                         partial_isometry_defect=frob(A*A-A),
                         loss_gramian=G.tolist(), loss_eigenvalues=loss,
                         lossless_dimensions=dims, stacked_constraint_singular_values=ss,
                         stacked_lossless_dimensions=sdims, telescoping_residual=maximum(G-gram),valid=True))
    # Explicit triple product also handles exactly singular synthetic examples.
    det = sum(obs[0,k]*(obs[1,(k+1)%3]*obs[2,(k+2)%3]-obs[1,(k+2)%3]*obs[2,(k+1)%3]) for k in range(3))
    return rows, abs(det)


def synthetic():
    S = mp.diag([1,1,0])
    a,b = mp.mpf(3)/5,mp.mpf(4)/5
    tests = [S,S*mp.matrix([[0,1,0],[0,0,1],[1,0,0]]),S*mp.matrix([[a,0,b],[0,1,0],[-b,0,a]])]
    proj,cycle,tilted = [power_rows(X)[0] for X in tests]
    d = lambda rows: [r['lossless_dimensions'][0] for r in rows]
    defect = tilted[1]['partial_isometry_defect']
    sv = tilted[1]['singular_values']
    err = max(abs(x-y) for x,y in zip(sv,[1,a,0]))
    check(d(proj)==[2,2,2,2] and d(cycle)==[2,1,0,0], 'control dimensions')
    check(cycle[2]['singular_values'][0]<TIGHT and abs(defect-a*a*b*b)<TIGHT and err<TIGHT, 'control maps')
    return dict(valid=True,projector_dimensions=d(proj),cycle_dimensions=d(cycle),
                projector_max_defect=max(r['partial_isometry_defect'] for r in proj),
                attenuated_square_singular_values=sv, attenuated_square_defect=defect,
                attenuated_spectrum_error=err,attenuated_defect_error=abs(defect-a*a*b*b),
                cycle_cubed_norm=cycle[2]['singular_values'][0])


def rebuild(src):
    check(src['version']=='15.82' and src['candidate_index']==46 and src['candidate_indices']==INDICES
          and src['lambda']==-1 and src['edge']==[0,1] and src['all_valid'] is True
          and src['verdict']=='POLAR_CONTINUATION_OBSTRUCTION_CONFIRMED','v15.82 metadata')
    interval, = src['root_intervals']
    lo,hi = (Fraction(interval[k]) for k in ['left','right'])
    check(Fraction(1,5)<lo<hi<Fraction(9,20) and hi-lo<=Fraction(1,10**60) and
          interval['multiplicity']==1 and src['unique_simple_root'] is True, 'midpoint interval')
    mid = (lo+hi)/2
    q = mp.mpf(mid.numerator)/mid.denominator
    u = -mp.log(q)/2
    check(abs(q-mp.mpf(src['root']['q_midpoint']))<mp.mpf('1e-78'), 'midpoint')
    check(abs(u-mp.mpf(src['root']['strength']))<mp.mpf('1e-78'), 'strength')
    rho = mp.matrix([[mp.mpc(float.fromhex(a),float.fromhex(b)) for a,b in row] for row in src['input_hex']])
    check(rho.rows==rho.cols==8 and max(abs(mp.im(x)) for x in rho)>0,'input')
    axes = [[pauli(a,i) for a in 'XYZ'] for i in range(3)]
    jump = (axes[0][2]-axes[0][0]*axes[1][0])/mp.sqrt(2)
    check(maximum(jump*jump-mp.eye(8))<TIGHT and maximum(jump-jump.H)<TIGHT, 'source')
    alt = jump*rho*jump
    densities = []

    def density(label,D):
        low = min(mp.eighe(D,eigvals_only=True))
        te,he = abs(trace(D)-1),maximum(D-D.H)
        check(low>0 and max(te,he)<mp.mpf('1e-12'),'density '+label)
        densities.append(dict(label=label,value=dict(minimum_eigenvalue=low,trace_error=te,hermiticity_error=he)))

    def extract(q_i,label):
        D = ((1+q_i)*rho+(1-q_i)*alt)/2
        density(label,D)
        def moment(M):
            x = trace(D*M)
            check(abs(mp.im(x))<TIGHT,'non-real moment')
            return mp.re(x)
        singles = [[moment(a) for a in site] for site in axes]
        records,L = [],I
        for i,j in EDGES:
            C = mp.matrix([[moment(A*B)-singles[i][a]*singles[j][b]
                            for b,B in enumerate(axes[j])] for a,A in enumerate(axes[i])])
            partial = label=='root' and i==0
            V,s = polar(C,2 if partial else 3)
            row = dict(edge=[i,j],factor=V.tolist(),singular_values=s)
            if partial:
                check(s[1]>mp.mpf('1e-4') and s[2]<mp.mpf('1e-45'),'rank two guard')
                for name,M in [('correlation',C),('partial_isometry_approximation',V)]:
                    a = mp.matrix([[mp.mpf(x) for x in r] for r in src['root'][name]])
                    check(maximum(a-M)<TOL, 'source root '+name)
                row['factor_kind']='rank_two_partial_isometry_approximation'
            else:
                row.update(factor_kind='orthogonal_polar',determinant=mp.det(V))
                if label=='root':
                    check(s[2]>mp.mpf('1e-4') and abs(mp.det(V)-1)<TIGHT,'regular edge')
            records.append(row)
            L = L*V
        return records,L

    density('original',rho)
    edges,L = extract(q,'root')
    P,Q = L.T*L,L*L.T
    check(max(maximum(P*P-P),maximum(Q*Q-Q),maximum(L*L.T*L-L),abs(trace(P)-2),abs(trace(Q)-2))<TIGHT, 'support')
    c2 = trace((I-P)*(I-Q))
    comm = frob(P*Q-Q*P)
    rows,det_obs = power_rows(L)
    check(0<c2<1 and abs(rows[1]['singular_values'][1]-mp.sqrt(c2))<TIGHT,'square spectrum')
    check(abs(rows[1]['partial_isometry_defect']-c2*(1-c2))<TIGHT and abs(comm**2/2-c2*(1-c2))<TIGHT,'square defect')
    crossing = []
    for d in DELTAS:
        line = {'delta':d}
        pair = []
        for side,sign in [('before',-1),('after',1)]:
            t = u+sign*mp.mpf(d)
            _,B = extract(mp.exp(-2*t),d+'_'+side)
            check(abs(mp.det(B)+sign)<TIGHT,'orientation')
            line[side]=dict(strength=t,loop=B.tolist(),determinant=mp.det(B),restricted_error=frob(B*P-L))
            pair.append(B)
        jumpL = pair[0]-pair[1]
        line.update(restricted_difference=frob(jumpL*P),full_difference=frob(jumpL))
        crossing.append(line)
    last = crossing[-1]
    check(max(last['before']['restricted_error'],last['after']['restricted_error'],last['restricted_difference'])<=mp.mpf('1e-5')
          and last['full_difference']>=mp.mpf('1.9'),'restricted crossing')
    check(rows[1]['partial_isometry_defect']>mp.mpf('1e-8'),'composition obstruction')
    check(rows[2]['lossless_dimensions']==[0,0,0] and det_obs>mp.mpf('1e-9') and 0<rows[2]['singular_values'][0]<1, 'lossless core')
    zero = mp.mpf(0)
    # Compare all published result fields. Historical bookkeeping flags are
    # checked for their recorded values only. The selector is not re-run.
    controls = {k:True for k in ['parent_hash_valid','parent_verdict_valid','selector_valid',
        'source_unitary_exact','root_rank_two_guard','other_root_edges_regular','density_valid',
        'powers_valid','c_squared_range_valid']}
    controls.update(input_selector_error=0.0,complex_roundtrip_error=0.0,
        projector_checks={k:zero for k in ['P_symmetry','Q_symmetry','P_idempotence','Q_idempotence',
                        'partial_isometry','P_trace','Q_trace']},synthetic=synthetic())
    for k in ['root_source_edge_identity_error','max_polar_residual','square_spectrum_error',
              'square_defect_formula_error','commutator_formula_error']:
        controls[k]=zero
    result = dict(version='15.83',candidate_index=46,candidate_indices=INDICES,precision_digits=80,
            parent_result_sha256=PINS['82'],root_q_midpoint=q,root_strength=u,all_valid=True,
            crossing_verdict='SUPPORT_RESTRICTED_CROSSING_CONFIRMED',
            composition_verdict='SUPPORT_LOOP_COMPOSITION_OBSTRUCTED',core_verdict='LOSSLESS_LOOP_CORE_TRIVIAL',
            controls=controls,root_edges=edges,loop=L.tolist(),initial_projector=P.tolist(),final_projector=Q.tolist(),
            c_squared=c2,projector_commutator_norm=comm,crossing_rows=crossing,powers=rows,
            three_traversal_operator_norm=rows[2]['singular_values'][0],densities=densities,root_Q=None,root_E=None,
            scope='Raw spatial loop composition at one frozen slice. Common frames for cross-slice comparisons; no repolarization.')
    result['lambda']=-1
    return result,det_obs


def compare(expected, actual):
    errors = {}
    def visit(x,y,path):
        if isinstance(x,mp.mpf):
            check(type(y) is str, path)
            z = mp.mpf(y)
            err = abs(x-z)
            check(mp.isfinite(z) and err<mp.mpf('1e-75'),path+' mismatch '+mp.nstr(err,6))
            errors[path]=err
            return
        check(type(x) is type(y),path+' type')
        if isinstance(x,dict):
            check(set(x)==set(y),path+' keys '+str(set(x)^set(y)))
            for k in x:
                visit(x[k],y[k],path+'/'+k)
        elif isinstance(x,list):
            check(len(x)==len(y),path+' length')
            for i,xx in enumerate(x):
                visit(xx,y[i],path+'/'+str(i))
        else:
            check(x==y,path+' value')
    visit(expected,actual,'')
    return errors


def negative_controls(ref, actual, raw):
    rejected = []
    def changed(name,path,replacement):
        altered=deepcopy(actual)
        row=altered
        for k in path[:-1]:
            row=row[k]
        if replacement is None:
            del row[path[-1]]
        else:
            row[path[-1]]=replacement
        try:
            compare(ref,altered)  # bypass SHA check so the mathematics is exercised
        except ValueError as exc:
            rejected.append(dict(control=name,failure=str(exc)))
        else:
            raise RuntimeError('false acceptance '+name)
    changed('missing edge',['root_edges',2],None)
    changed('duplicate edge',['root_edges',2],actual['root_edges'][1])
    changed('reversed edge orientation',['root_edges',2,'edge'],[0,2])
    changed('zeroed midpoint smallest singular value',['root_edges',0,'singular_values',2],'0')
    changed('substituted full polar factor',['root_edges',0,'factor'],actual['root_edges'][1]['factor'])
    changed('rounded root',['root_q_midpoint'],'0.21949303')
    changed('nonfinite loop',['loop',1,1],'nan')
    changed('reversed side sign',['crossing_rows',2,'after','determinant'],'1')
    changed('incorrect restriction',['crossing_rows',1,'restricted_difference'],'0')
    changed('swapped support',['initial_projector'],actual['final_projector'])
    changed('missing power',['powers',1],None)
    changed('duplicated traversal',['powers',3],actual['powers'][2])
    changed('repolarized square',['powers',1,'singular_values',1],'1')
    changed('forged Gramian',['powers',2,'loss_gramian',0,2],'0')
    changed('false lossless core',['powers',2,'lossless_dimensions'],[1,1,1])
    changed('stacked constraints omitted',['powers',2,'stacked_constraint_singular_values'],None)
    changed('zero cube',['three_traversal_operator_norm'],'0')
    changed('invented singular response',['root_Q'],'0')
    changed('false parent digest',['parent_result_sha256'],'0'*64)
    changed('overturned verdict',['composition_verdict'],'SUPPORT_LOOP_COMPOSITION_CLOSED')
    try:
        pinned(raw+b' ','82')
    except ValueError as exc:
        rejected.append(dict(control='changed source bytes',failure=str(exc)))
    else:
        raise RuntimeError('wrong source digest accepted')
    return rejected


def run(folder):
    raw=(folder/'82'/'RESULT.json').read_bytes()
    ref,det=rebuild(pinned(raw,'82'))
    actual=pinned((folder/'83'/'RESULT.json').read_bytes(),'83')
    errors=compare(ref,actual)
    rejected=negative_controls(ref,actual,raw)
    return {
        'scope':'Local numerical replay of the archived candidate 46. No reselection, fresh root isolation, CI audit or new scientific stage.',
        'archive_sha256':PINS,
        'precision_digits':mp.dps,
        'mpmath_version':mpmath.__version__,
        'method':'Complex binary64 entries, bitwise Pauli action, rational bracket midpoint, right Gram eigendecomposition and direct normal constraints. No historical code imported.',
        'comparison':'Exact field sets, ordered records, identifiers and verdicts. Absolute tolerance 1e-75 on decimal result strings. Bookkeeping flags are checked as metadata and reported numerical residuals against zero.',
        'decimal_fields':len(errors),
        'max_abs_difference':max(errors.values()),
        'max_by_group':{k:max(v for path,v in errors.items() if path.startswith('/'+k+'/'))
                        for k in ('root_edges','loop','powers','crossing_rows','densities','controls')},
        'absolute_determinant_first_three_normal_constraints':det,
        'replayed':{k:ref[k] for k in ['candidate_index','root_q_midpoint','root_strength','root_edges','loop',
            'initial_projector','final_projector','c_squared','projector_commutator_norm','crossing_rows','powers',
            'three_traversal_operator_norm','crossing_verdict','composition_verdict','core_verdict']},
        'rejected_variants':rejected,
        'status':'matched'
    }


if __name__=='__main__':
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'archive39'
    print(json.dumps(run(folder),indent=2,allow_nan=False,default=lambda x: mp.nstr(x,84)))
