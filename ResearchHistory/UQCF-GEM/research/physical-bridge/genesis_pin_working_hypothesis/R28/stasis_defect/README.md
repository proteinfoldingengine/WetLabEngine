# Does the unchanged state violate any of the three relationships?

F16/Q02-R28-STASIS-DEFECT · Working R28 §5.10.14.9 · analytical companion [195] · 29 December 2026

**None.** In the ten-qubit example, retaining the spectrum and all three defining correlations at their original values actually fixes the density operator. If a comparator is a trace distance D away with the same spectrum, at least one of the three correlations has negative-sign weight at least D²/3. This lower bound is attained at every distance from zero to one.

## What is being compared

Take the fixed global operators [of §5.10.14.8](https://github.com/proteinfoldingengine/WetLabEngine/blob/96fe9bdc999b2682ebcd2040d7f115ecaac1f4d0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/partition_free_recovery/README.md). They are commuting Hermitian involutions g₁,g₂,g₃. Each of the eight simultaneous sign sectors has rank r=128 because each nonempty product is traceless. Let P be the all-positive projector, τ=P/r and Eᵢ=(I−gᵢ)/2. No qubit labels enter the argument once the operators and state are specified.

The quantities eᵢ=Tr(σ Eᵢ)=(1−Tr(σ gᵢ))/2 are static weights. They would be probabilities for hypothetical sign tests. No measurement is assumed to occur. At σ=τ they vanish. Every constraint already satisfied by this state, its fixed operators and their joint static relationships is still satisfied by leaving that same input intact. The identity also preserves any correlations with an existing reference. A distinct required output, a prescribed transition or an initial mismatch would require a separate premise. See §5.10.13 for the static extension.

We compare possible density matrices in a fixed operator frame. For the quantitative result impose only the same spectrum, so σ=Q/r for some rank-r projector Q. This mathematical comparison class is larger than exact preservation of the state and all reference correlations. Fixed-frame saturation is tested separately. No process or law conserving the three operators is deduced. Rotating the operators and state together merely gives another coordinate description.

## Necessary loss and exact attainment

Use D=‖σ−τ‖₁/2 and q=Tr(σ(I−P)). Let sₐ be the sines of the r principal angles between the ranges of P and Q, including zeros. On each two-dimensional principal plane Q−P has trace zero and determinant −sₐ², hence eigenvalues ±sₐ. Coincident directions contribute zero and orthogonal pairs give ±1. Thus D is the mean of the sₐ and q is their mean square. On each joint sign sector the operator Σ Eᵢ counts minus signs. Consequently

    D² ≤ q ≤ e₁ + e₂ + e₃ ≤ 3 maxᵢ eᵢ.

In particular all eᵢ=0 forces σ=τ. Equivalently the support must lie in P and has the same flat spectrum there. Conversely τ satisfies the exact constraints. Dropping the spectrum allows any pure vector in P to have all eᵢ=0 and D=127/128.

For any d in [0,1], choose isometries Vᵢ from the range of P onto the sector where only sign i is negative. With J the original inclusion, the isometry

    W = √(1−d²) J + (d/√3)(V₁ + V₂ + V₃)

has orthogonal component ranges. For Q=WW† every principal sine is d and each eᵢ=d²/3. This proves the sharp minimum of maxᵢ eᵢ at fixed D=d. The comparison uses arbitrary choices of bases in degenerate sectors. The input does not select W. The bound requires no positive distance of its own.

## Which triples of deficits are possible?

Analytical follow-up to the scoped test. Put k=floor(rd) and u=(k+(rd−k)²)/r. At distance d a nonnegative triple is attainable in this isospectral class exactly when

    maxᵢ eᵢ ≤ u     and     Σ eᵢ ≥ d².

Each Eᵢ ≤ I−P. The largest possible mean square at fixed mean d is u, since moving mass from the smaller of two interior entries to the larger until one reaches 0 or 1 increases the sum of squares. This proves necessity.

For sufficiency take q=max(d²,maxᵢ eᵢ). It lies between d² and u and is at most the sum of the deficits. If q=0 use P. Otherwise e/q belongs to the cube [0,1]³ cut by Σ xᵢ ≥ 1. Its vertices are the seven nonzero binary vectors, since the cutting plane meets the edges only at integral endpoints or along them. Thus choose probabilities p_L on the nonempty sets of negative signs with these coordinate means. For isometries V_L from P into those sectors, V=Σ √p_L V_L is an isometry orthogonal to P. Choose sₐ in [0,1] of mean d and mean square q by continuous interpolation of the constant and maximal-square lists, both at the same mean. For an orthonormal basis uₐ of P use the span of

    √(1−sₐ²) uₐ + sₐ V uₐ.

These vectors are orthonormal with exactly the requested principal sines and deficits. This argument uses the equal multiplicities.

## Intrinsic selection is a stronger question

For the ordered commuting triple alone (with τ determined by it), an equivariant assignment has to be invariant under the full unitary group inside each sign sector independently. Relative phases remove cross terms and the within-sector rotations give a scalar on each sector. At the stated spectrum such an output is one of the eight normalized sector projectors. Any different one has D=1 and at least one eᵢ=1. The original is still permitted. These symmetry restrictions need not hold if extra data, such as complete record algebras, are also supplied. The distance bound above holds without this equivariance condition.

The theorem concerns the unchanged **state**. It does not decide whether an operation invisible to that state occurred. It gives neither a physical onset nor a reason any deficit must be positive.

## Reproduction

[Scope](SCOPE.md) · [Exact verifier](verify.py) · [Replay](REPLAY.txt) · [Initial failed assertion](CONTROL_FAILURE.txt)

Python 3.12.16, SymPy 1.14.0, `python3 -I verify.py`. The eight-dimensional sign space is tensored with a common multiplicity of 128, so normalized trace distance and the three weights for these witnesses reduce exactly to the eight-dimensional calculation. The script variable t equals d². It checks the sign counting inequality sector by sector, the witness polynomial, five distances, orthogonal controls and deliberate invalid cases. These tests support the analytic argument. They do not enumerate the continuous comparison class or establish a physical transformation.
