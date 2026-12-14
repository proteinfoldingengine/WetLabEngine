# Genesis Pin • Exact fixed pairwise handoff
14 December 2026 | Constructive result under the guarded writer contract | Independent review pending

## Scope and reproduction

Run python verify.py with NumPy, SciPy and mpmath, assertions enabled. The replay is deterministic. results.txt records the run. search.py is the optional seeded numerical discovery search. Only verify.py defines the certificate. Inputs follow [the guarded writer specification](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7712305120) and [one-sided rank restriction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7712963442). The pinned matrices are reconstructed in the script. No repository runtime or independent reviewer was used.

O is the old pointer, R the five-tag record, C the three-level carrier. E consists of tags 0 and 3. For the stopped writer W the two E amplitudes are arbitrary record coefficients times carrier z. The target replaces z there by cos(theta) z + sin(theta) x, with theta = (-pi/4, -atan(sqrt(2)), 0) in pointer order z,x,u. All other amplitudes must remain unchanged. This is an isometry equality on the full input domain, including coherent superpositions. It does not prescribe an arbitrary unitary outside that domain.

## The two fixed interactions

Use units of 2 pi per common duration and write plus and minus for (z ± i x)/sqrt(2). In carrier-major order (+0,+3,-0,-3,u0,u3) choose the record-carrier matrix

    A = [ a   f   0   0   g   0 ]
        [ f   b   0   0   h   0 ]
        [ 0   0   U   o   0   0 ]
        [ 0   0   o*  V   0   0 ]
        [ g   h   0   0   c   0 ]
        [ 0   0   0   0   0   w ]

The pointer-record interaction is block diagonal in the pointer, with B_u=0, B_x=diag(d1,d2), B_z=[[d,k],[k*,S-d]]. Both interactions extend by zero outside E. The Hamiltonian is 2 pi times their sum with identities on omitted factors. In each pointer block this gives A + I3 tensor B_i before scaling. Thus the entire nonfailure sector is stationary at every duration. Only plus couples to u, with rank one. B_z mixes both receiving lines while B_x and B_u leave them separate. All terms act simultaneously. The identity of the pointer sector is quantum control internal to the operator.

## Exact spectral design

Set t=-atan(sqrt(2))/(2 pi), s=-1/8. The following lists give eigenvalues before scaling. A shift applies to every entry.

| Pointer | Plus with accessible spare states | Minus |
|---|---|---|
| u | (-3,1,3) | (-1,0) |
| x | (-3,2,4)+t | (-2,1)-t |
| z | (-4,-1,2,3)+s | (-3,0)-s |

In u and x the uncoupled u3 eigenvalue is unrestricted. In z both spare states participate. Exponentiation returns plus and minus with opposite phases exp(∓i theta), hence the required rotation and zero residual guarded spare amplitude. This explains how the differing block dimensions evade the common determinant obstruction.

### Constructing the entries

Let P,X,M,N,Z,J denote respectively the u plus, x plus, u minus, x minus, z plus and z minus lists above. Write sum for trace. Set D=sum N−sum M, d1=sum X−sum P−D, d2=D−d1, delta=d2−d1. The x change on the three-state block is d1 I plus delta times the projector on coordinate two. In the P eigenbasis take that coordinate to have positive components

    r_p² = - product over x in X of (p-x+d1) / (delta product over q in P except p of (p-q)).

All are positive. The determinant lemma, or expansion at each p, gives the desired characteristic polynomial after the rank-one update. Indeed the monic cubics agree at all three points and the quadratic coefficient gives unit norm. Complete r to the second row of R by the cross products and fixed rotation in verify.py. Then R diag(P) R transpose gives entries (a,f,g / f,b,h / g,h,c).

For minus, fix U+V=-1, |o|²=UV, and determine V by matching the trace of the square after subtracting d1 I from the x block. Trace and determinant then give exactly M,N. Set S=sum J−sum M, w=sum Z−sum P−2S. This fixes the z traces.

### Existence certificate for the remaining three real variables

For k=x+iy solve F(d,x,y)=0, the three determinants of the four-state z block minus each of the first three Z eigenvalues times identity. The fourth is fixed by trace. The script evaluates these real quartics by expansion on the last coordinate. On the closed infinity-norm box of radius 10^-6 around (-2.23370711,0.43643908,0.69677469), use G(v)=v−L F(v), with L the numerical inverse of the central Jacobian treated as a fixed matrix. The four-point symmetric derivative formula is exact for quartics. Outward interval evaluation at 45 decimal digits gives

- Maximum absolute row sum of I−L DF below 0.000076.
- Central displacement below 4.8 times 10^-9.

Thus G maps the box strictly inside itself and is a contraction. L is nonsingular since L DF is within distance one of identity. Its unique fixed point in this box solves F exactly. The verifier also bounds (|o|−|k|)² < (U+d)(V+S−d)−product J < (|o|+|k|)² throughout. Consequently the free phase of o can realize the z minus determinant, preserving both other spectra. This is a computer-assisted existence proof using interval arithmetic. The decimal matrix printout alone approximates the solution.

## Cross-checks and limits

The replay assembles the full 45 by 45 generator two ways, checks the guard and compares the propagated 45 by 9 writer with the original target rotations. Errors are operator norms of amplitude differences. Removing g,h while leaving everything else fixed gives 1.23064. Extending the duration by 1% gives 0.14349. For pointer z and input z, the guarded spare probability reaches 0.005297 at duration 0.1 and returns to numerical zero at 1. These controls test this construction only.

The inherited third level provides enough space. The entries, access to unpooled records, factor roles and common duration are supplied. In particular the construction uses tuned spectra and a free rotation. Nothing here forces this Hamiltonian, initiates its action or makes the return permanent. The next physical test is whether inherited operations constrain the couplings and determine when a subsequent operation uses the return.
