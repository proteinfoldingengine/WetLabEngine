# Retained-record persistence and uniform-strength claims

Status: **FROZEN FOR INDEPENDENT CHALLENGE; NOT YET ACCEPTED**

This supplement records three claims posted after the independently accepted joint-interaction review. It is separate from both the accepted connection-rule packet and the prior joint-interaction supplement. It does not claim a native caller, receiver, physical clock, event schedule, positive interaction law, record disposal rule, or autonomous Genesis operation.

Use the frozen retained pointer–carrier notation from PR #270: intact sector (S), defective sector (T), exclusion sector (E), (Q=S+T), and an invariant fresh-record blank (|aangle).

## Claim A: finite closed reuse cannot make exact repair permanent

Let
[
T_0=Totimes |aangle
]
be the three-dimensional initial defect subspace. Let one fixed unitary (U) act repeatedly on the same pointer–carrier object and the same finite record. Assume:

1. the original clean blank subspace (Sotimes|aangle) is fixed;
2. for every (n=1,ldots,N), the complete subspace (U^nT_0) lies in (Sotimes R_{m rec}).

For (i<j),
[
langle U^ix,U^jyangle
=langle x,U^{j-i}yangle=0
]
because (xin T_0) and (U^{j-i}yin Sotimes R_{m rec}). Thus the (N) repaired images are mutually orthogonal three-dimensional subspaces, each also orthogonal to the unchanged clean blank subspace. Dimension counting gives
[
Nle dim(R_{m rec})-1.
]
Infinite exact persistence is impossible under these premises. A new blank, an open bath, changing accessible algebra, record transport out of reach, or changing dynamics can evade the bound, but each is an additional physical resource whose provenance must be identified.

### Sharper ordinary-record symmetry bound

Under simultaneous (S_3) label permutations,
[
Ssimeq mathbf 1oplusmathbf 2,qquad
Tsimeq mathrm{sgn}oplusmathbf 2.
]
One ordinary three-label record has representation (mathbf1oplusmathbf2). Therefore (Sotimes R_{m rec}) contains exactly one sign copy. An equivariant first exact repair maps the sign line of (T_0) into that unique repaired sign line. Orthogonality of consecutive repaired images then excludes a second exact repaired checkpoint:
[
Nle1.
]

For the existing disturbed fixture, the normalized defect sign ray has weight
[
rac{29}{324}.
]
The stated (T)-block has diagonal (H_{jj}/4) and off-diagonal (-H_{jk}/8), yielding this value. After one exact equivariant repair, the sign component must leave (S) on the second reuse of the same attached record. If (Q) remains invariant, it returns to (T); otherwise it leaves (Q).

Source discussion: https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7592978398

## Claim B: tight symmetric record capacity and approximate recurrence

Let the record representation contain (a) trivial, (b) sign, and (c) standard copies, with one invariant blank. The repaired target (Sotimes R_{m rec}), after reserving the clean blank copy, contains
[
b+c
]
available sign copies and
[
(a-1)+b+2c
]
available standard copies. Since every repaired image of (T_0) requires one sign and one standard copy and the second count is never smaller, the exact symmetric ceiling is
[
N=b+c.
]
Disjoint equivariant intertwiners attain the ceiling as a supplied unitary.

For (k) ordinary three-label records, the tensor-power character has identity value (3^k), transposition value (1), and three-cycle value (0). The sign-plus-standard capacity is therefore
[
N=rac{3^k-1}{2},
]
giving (1,4,13) for (k=1,2,3).

A conditional numerical construction for (k=2) reports four mutually orthogonal equivariant (27	imes3) embeddings into the repaired target, orthogonal to the unchanged blank, with covariance error at most (1.23	imes10^{-15}), isometry error at most (6.45	imes10^{-15}), and mutual/blank overlap at most (4.35	imes10^{-15}). Binding those four images to the tail blocks of the archived
[
	exttt{shift_history.finite_cyclic_power_dilation}
]
using a supplied zero (3	imes3) contraction and two tail pairs gives the pinned block cycle
[
2	o1	o0	o4	o3	o2.
]
It supplies four repaired checkpoints and exact wraparound on the fifth. The zero contraction, binding, repeated calls, and initial use are not inherited live dynamics.

### Approximate one-record control

On the sign sector, let (x) be the initial defect ray and (y=Ux) the unique repaired sign ray. Then (xperp y), and
[
p_S(n)+p_S(n+1)
=
|langle y,U^nxangle|^2+
|langle x,U^nxangle|^2
le1.
]
Consequently at least one use in each adjacent pair leaves at least half of the fixture's initial sign weight outside (S):
[
rac{29}{648}.
]
This does not require later checkpoints to be exactly repaired. It is a recurrence/accessibility control, not a physical time law.

Source discussion: https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7593133253

## Claim C: symmetry and population conservation leave one constant transfer strength

Let (Phi) be a fixed CPTP channel on (Q) satisfying:

1. every (S)-supported state is fixed;
2. every carrier-coordinate population is preserved;
3. (Phi) is covariant under simultaneous label permutations.

For a Kraus representation ({K_ell}), define transfer blocks
[
B_ell=SK_ell T.
]
Population preservation on the pure input (w_j) forces every (B_ell w_j) into the one-dimensional (v_j) line. Hence each (B_ell) is diagonal between the (w_j) and (v_j) fibers. Because the (v_jotimes|jangle) columns are mutually orthogonal, the positive effect
[
sum_ell B_ell^dagger B_ell
]
is diagonal in the (w_j) coordinates. Covariance makes its three diagonal entries equal. Therefore some constant
[
0le gle1
]
satisfies
[
sum_ell B_ell^dagger B_ell=gT.
]

Pointwise fixation of the full (S) matrix algebra makes the (S)-to-(T) leakage vanish and trace preservation cancels cross-block contributions. Thus, for every operator (Y) on (Q),
[
operatorname{Tr}(TY)-operatorname{Tr}!left(TPhi(Y)ight)
=g,operatorname{Tr}(TY).
]
This is unconditional transferred sector mass, not an observed outcome branch unless a physical branch read is supplied.

A proposed state-dependent rule (g=g(t)), (t=operatorname{Tr}(TY)), is not obtained from an affine CPTP law. Linearity on mixtures of one (S) input and one (T) input forces (g(t)=g(1)) for every (t>0). Nonlinear feedback would require a readable record and controller, which is the missing physical path.

### Historical source checks

The frozen v15.55 source–compatibility classifier imposes three homogeneous branch-swap equalities on seven scalar response coefficients. Its response space is four-dimensional and includes the all-zero response. It detects compatibility structure but supplies neither normalization nor a live response constructor.

The archived renewable four-root handoff restores its auxiliary and floors but explicitly receives the next apex, phase, and resolved execution as inputs. It is a conditional legal path, not a native caller.

These source results do not identify the current quantum pair with either historical object. They support only the distinction between detecting a defect and selecting or invoking a nonzero response.

Source discussion: https://github.com/proteinfoldingengine/WetLabEngine/pull/270#issuecomment-7593784851

## Required independent challenges

1. Prove or reject the mutual-orthogonality argument for (U^nT_0), checking whether the repair and fixed-clean premises are sufficient and whether dimension counting uses the correct ambient space.
2. Recompute the (S_3) decompositions and verify whether the unique sign copy really forces (Nle1) for one ordinary record.
3. Recompute the fixture sign weight (29/324) and the adjacent-pair lower bound (29/648).
4. Derive the general (N=b+c) capacity formula and the tensor-power values ((3^k-1)/2). State all representation and equivariance assumptions.
5. Treat the four-embedding and five-use wraparound statements as conditional numerical claims unless independently reproducible from frozen code; do not infer a live call.
6. Prove or reject that population preservation forces each transfer block (B_ell) to be coordinate diagonal and that covariance reduces the total transfer effect to (gT).
7. Check the cross-block cancellation needed for the all-(Y) transfer identity. Pointwise fixation of (S), trace preservation, and Kraus-representation freedom must be handled explicitly.
8. Check the affine-mixture argument excluding state-dependent (g(t)) without an added controller.
9. Verify the bounded historical source conclusions from their exact frozen premises; do not map their scalar coefficients to the quantum return without a correspondence.
10. Keep persistence capacity, mathematical interaction strength, physical selection of (g>0), actual record accessibility, invocation, and event occurrence separate.

The strongest possible result would be a finite-record persistence obstruction plus a one-parameter theorem for all fixed quiet population-preserving covariant returns. The first unsupported correspondence remains a live inherited joint law selecting (g>0) and changing access to the exported record.
