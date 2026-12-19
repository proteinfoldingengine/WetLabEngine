"""R27. Exact retained-record test. Run with assertions enabled."""
import contextlib
import io
import sympy as s
with contextlib.redirect_stdout(io.StringIO()):
    from native_link import J, W, I, Q, R, check_zero, kron, tok, original

# Each row is a retained record amplitude, columns are pointer coordinates.
def bell_rows(V):
    return s.Matrix.vstack(*(V[:,j].reshape(9,3) for j in range(3)))/s.sqrt(3)

stacks = [J[:,3*i:3*i+3] for i in range(3)]
V = [bell_rows(j) for j in stacks]
def orthogonal_frames(frames):
    F = s.Matrix.hstack(*frames)
    check_zero(3*F.H*F-s.eye(F.cols))

orthogonal_frames(V)
# Coherent old relay branches. Separate flags stand for P, SQ, TQ.
P = original[:,0]*original[:,0].H/72
S = s.diag(1,0,0)
branches = [P,S*(I-P),(I-S)*(I-P)]
check_zero(sum((b.H*b for b in branches),s.zeros(3))-I)
def recorded(i):
    return s.Matrix.vstack(*(sum((b[j,i]*V[j] for j in range(3)),s.zeros(27,3))
                             for b in branches))

records = [recorded(i) for i in range(3)]
orthogonal_frames(records)
print('Old frame overlaps: scalar on the pointer, before and with all three flags.')
# Re-encode pointer. Use inner products to avoid huge ambient matrices.
def fresh(X,L):
    return s.Matrix.vstack(*[(L*X[j,:].T).reshape(9,3) for j in range(X.rows)])

for data in (V,records):
    frames = [fresh(x,l) for x in data for l in stacks]
    orthogonal_frames(frames)
    # D_ab B_c = B_a (B_b^* B_c) for all 9^3 triples.
    for x in data:
        check_zero(Q*W*x.T)
    print('Retained rows',data[0].rows,'all 81 fresh overlaps verified, 729 actions implied.')
# Block Gram for the original W. The retained row frames are isometries
# after scaling by sqrt(3). Compute the common core using all matrix units.
def block(x):
    return Q*kron(tok(W*x*W.H),I)*W

core = s.Matrix.vstack(*(s.Matrix.hstack(*(block(I[:,j]*I[:,k].T)/3
                                           for k in range(3))) for j in range(3)))
assert (core.H*core).trace().simplify()==R(49,768)
assert core.rank()==8
check_zero(core*I.reshape(9,1))
print('Off-block core squared HS norm 49/768, rank 8. Bell vector in kernel.')
# Nonzero contrast on the inherited A and B columns.
a,b = [original[:,i]/s.sqrt(72) for i in (0,1)]
X = a*a.H-b*b.H
assert (X*X).trace().simplify()==R(335,648)
print('A-B squared HS norm',s.simplify((X*X).trace()))
print('Off-block squared HS norm',s.simplify(R(49,768)*(X*X).trace()))
print('Restricted marginal contrast squared HS norm',s.simplify((X*X).trace()/9))
# Converse for a code with at least one full Schmidt rank input.
columns = [ (Q*kron(s.eye(9),I[:,j]*I[:,k].T)*W).reshape(81,1)
            for j in range(3) for k in range(3) ]
obstruction = s.Matrix.hstack(*columns)
check_zero(obstruction*I.reshape(9,1))
assert obstruction.rank()==8
print('Pointer multiplier kernel dimension 1, spanned by identity.')
print('PASS')
