# When does a distinction contribute on occupied inputs?

F16 · proposed Q01-R27-OCCUPIED-LINK · 19 December 2026 MST · [shared thread](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · author replay passed · independent scientific review pending

**A logical distinction gives a nonzero cross block in the original R27 writer. A correlated input can still lie entirely in the kernel of its own block.** The existing relay supplies both a zero example and full-rank examples with a strictly positive contribution. The distinction between alternatives survives in the latter exactly when the retained joint states differ.

## Which connection?

Keep the [original writer and factorization](NATIVE_LINK.md). W encodes a qutrit into token and pointer, H projects onto the nine-dimensional span of the four writer ranges, Q = I − H has rank 18, and T traces the pointer out of W X W†. The objects below are contractions of existing tensors. No application of the marginal as a physical operator is postulated. Choosing this diagnostic uses the inherited tensor split. The abstract pairwise distances alone do not specify it.

    U(X) = Q (T(X) ⊗ I) W
    Z(ρ) = (I_R ⊗ Q) [(id_R ⊗ T)(ρ) ⊗ I] (I_R ⊗ W)
    C(ρ) = tr[ρ Z(ρ)† Z(ρ)] = ‖Z(ρ) √ρ‖²_HS

R is the retained spectator. C vanishes exactly when the cross block kills the entire support of its input. C is neither population in Q nor a transition probability. Every encoded input still has zero population in Q.

## A bound without selecting a probe

Write the traceless part X₀ of a Hermitian logical matrix as A+B, imaginary antisymmetric plus real symmetric traceless. Put k = 49/1536. By the predecessor's slice identity U(X) is √k times Q applied to the stacked traceless coefficients tensored with I. Subtracting the projection onto the three orthogonal stacks removes the squared contractions 0, A² and (3/5)B². Thus

    U(X)† U(X) = k [‖X₀‖²_HS I − A² − (3/5) B²]
                ≥ (49/3072) ‖X₀‖²_HS I.

A has eigenvalues 0, ±a. For B, the other two eigenvalues sum to the negative of any chosen one, so their squares sum to at least half its square. Hence A² ≤ ‖A‖²_HS I/2 and B² ≤ 2‖B‖²_HS I/3. For a difference of distinct logical density matrices the lower bound is strictly positive on every unit logical vector. This statement concerns the fixed W, not arbitrary changes of writer.

## Why correlations matter

Each spectator block of Z is U applied to the corresponding input block. The predecessor's complex Hilbert–Schmidt Gram matrix has entries 2k and 12k/5 on the eight traceless basis directions and zero on the scalar. Therefore

    Z(ρ) = 0  iff  ρ = ρ_R ⊗ I/3.
    ‖Z(Δ)‖²_HS ≥ (49/768) ‖Δ‖²_HS  whenever Tr_logical Δ = 0.

The second line handles differences between alternatives with the same spectator marginal. Full rank of ρ ensures any nonzero Z acts on its support. For a pure Bell input Z is nonzero but C is zero. More generally, retain all purifying records in R. If the encoded pure state has pointer marginal I/3, its other marginal acts on its Schmidt vectors as I/3. Lifting that marginal therefore multiplies the pure vector by 1/3, and the subsequent Q projection gives zero. This control explains why the choice of retained information matters.

## Complete sector calculation

Use p for the Bell projector and q,r for the projectors onto the vectorized antisymmetric and symmetric traceless families. For ρ = d p + e q/3 + f r/5 with nonnegative weights summing to one, both marginals are I/3. Set u = d − f/5 and v = e − 3f/5. Direct multiplication of the nine spectator blocks, checked symbolically in the replay, gives

    Z†Z = g_A q + g_B r
    g_A = 49 (4u² − uv + v²) / 27648
    g_B = 49 (8u² − 3uv + 2v²) / 46080
    C = e g_A + f g_B.

Both quadratic forms are positive definite. They vanish together only at I/9. The only other zero of C in this family is the pure Bell state p. This classification requires the sector form. It does not classify every bipartite state.

## The two inherited alternatives

Use the mixed input already passed to the second writer in the [relay](RELAY.md) with [sector weights](RELAY_COMBINATIONS.md). Write w± = (8, √3 exp(iα), ±i√5)/√72 and P for projection onto (8, √3, √5)/√72 in coefficient space. Tracing out the old token after the inherited range split gives the componentwise weights |Pw|² + |(I−P)w|². Each weight is at least half the squared modulus of its original component. Hence both states have full rank, with d ≥ 4/9 excluding I/9. Both give C > 0 at every phase.

Put h = sin α, c = cos α. The exact plus-minus differences are

    Δ(d,e,f) = h (5/243, −55/5184, −155/15552)
    Δg_A = 245 h (5664 c + 57271) / 61917364224
    Δg_B = 49 h (5080 c + 48313) / 8599633920.

Both brackets are strictly positive. Thus the Gram difference has a strict common sign on the eight directions perpendicular to p whenever h is nonzero. The contrast Z(ρ₊ − ρ₋) also contributes on both supports then. At h = 0 the first stage has erased the distinction from the retained state despite positive individual scores. The archived final joint Bell gap −35h/559872 shares this zero set. This agreement does not establish that the relay uses Z.

A scalar comparison alone can mislead. The score difference equals

    −49 h (166930443 c² + 1582271616 c + 447047732) / 3851755393646592.

The bracket changes sign between c = −1 and 0. At an interior root the two scores agree even though the Gram matrices differ. A positive contribution and a distinguishable contribution are separate questions.

## Scope and replay

The first range split, discarded records, original coefficients and onward wiring are inherited conditions of the relay example. The static bound requires none of the relay steps. No initiation, physical coupling, forced change of support or restoration of the TP-0006 population constraint follows.

Run [occupied_link.py](occupied_link.py) with Python and SymPy in this directory, assertions enabled. It imports native_link.py and writer_strength.py, checks the polarized logical identity and the full symbolic sector matrix, then verifies both phase gaps modulo c²+h²=1. Compare [exact output](OCCUPIED_LINK_REPLAY.txt). The archived relay probabilities are prior results, not rederived by this script.
