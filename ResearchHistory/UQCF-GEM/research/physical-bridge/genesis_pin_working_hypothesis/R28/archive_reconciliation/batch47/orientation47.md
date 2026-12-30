# Why the original receiver misses the sign at every depth

**Retrospective deduction from rows 3137 and 3175.** The original program tested four successive first-hit probabilities. For the specified token reversal, every finite word of the calibrated repeat has exactly the same probability in both arms. The difference survives in the pointer and the next weak read can detect it. A second consequence concerns what that detection certifies. Its size depends only on the initial pointer marginal, even though the preceding signed-law test used a correlation between the pointer and carrier.

## The exchange preserves the relevant diagonal blocks

Use the [stock exchange](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py) and the two arms of the [token comparison](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/token_orientation_delivery/README.md). For each resolved ray q, both arms carry the same post-event pointer and carrier state M(q). The token is t(q) in one arm and t(conjugate q) in the other. The exchange acts on token and pointer. The token is then discarded.

Write the token in the orthonormal basis of matrix units Eᵢⱼ corresponding to |i⟩⟨j|. In these coordinates its matrix is

    (2/√3)(|q⟩⟨q| − I/3) + I/(3√3).

Changing q to its conjugate preserves every coordinate modulus. Write A = Eᵤₓ and B = E_zx. The archived reflection about the difference of (A,z) and (B,u) swaps precisely those two orthogonal product basis vectors. It fixes the other 25. Thus each outgoing token–pointer diagonal block is a permuted incoming block of the form |tᵢⱼ|² Mₖₖ, with the whole carrier operator intact. These blocks agree **for each event**, even before averaging. Tracing out the token leaves three identical diagonal pointer blocks.

The [calibrated mixer and receiver legs](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/repeated_quiet_receiver/two_rounds.py) are block diagonal in that pointer basis. Every product along a fixed resolved word retains this property. The weight of the word depends only on the three diagonal blocks. Summing words gives identical first-hit probabilities at every finite depth. No assumption of a long-time numerical cutoff enters the proof. A step mixing pointer sectors would fall outside it.

## The exact component that does change

Let S denote any input, with carrier operators Sᵢⱼ as pointer blocks in order z,x,u. Use normalized complex Haar measure on q and the original weak operator

    Q = |q⟩⟨q|,   V = aI + bQ,   a = √(1−η),   b = √(1+2η) − a,
    M = (V ⊗ I) S (V ⊗ I).

Write Δ for the aligned minus reversed joint output after exchange, token disposal and averaging. Then Δ has zero diagonal blocks and the following upper blocks, with adjoints below.

    f = b(3a+b)/135
    Δ_zx = f S_zx
    Δ_xu = f S_xu
    Δ_zu = 2f (S_zu − S_uz)

To see this, put w = (4/3)|qₓ|²(q_z conjugate(qᵤ) − qᵤ conjugate(q_z)). The sign follows from the aligned token amplitude on B times the conjugate amplitude on A, minus its reverse. Tracking the two swapped slots gives the three differences before integration as w M_ux, w M_xz and w (M_zz + M_uu), respectively. The unswapped slots cancel.

Expand M = a² S + ab(QS + SQ) + b² QSQ. Independent phase averaging eliminates terms with unequal counts of qᵢ and its conjugate. With matched counts n_z,nₓ,nᵤ the moment equals 2 n_z! nₓ! nᵤ! / (2+n_z+nₓ+nᵤ)!. The a² term vanishes. For the ab term the common coefficient is (4/3) E[|qₓ q_z qᵤ|²] = 1/45. For b² it is (4/3) E[|qₓ q_z qᵤ|² |qₓ|²] = 1/135, unchanged on replacing the final factor by |q_z|² or |qᵤ|². In the last block both diagonal terms contribute to the same antisymmetric difference, accounting for the factor two. The [exact verifier](orientation47.py) computes all 81 input and output block pairs at each of the three orders directly from the swap.

## What the next weak read measures

At η = 1/2, f = 2/135. The [reached state](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/weak_event_phase_transfer/README.md) has no z sector. Directly reconstructing the preparation and two pooled miss calls gives

    Tr S = 1037/1044
    Tr S_xu = −11/348 + √3/522
    h = Tr Δ_xu = −11/23490 + √3/35235.

The diagonal pointer blocks agree, but the reduced pointer differs by h in each x,u off-diagonal position. At the next weak read of strength 1/2 the probability density difference is 3h Re(conjugate(qₓ) qᵤ). Its sign is constant within each of the two bins cut at zero. The mean absolute value of the real coordinate is 1/6, so total variation is |h|/4 per initial input. Given survival it is 11/93330 − √3/139995, approximately 0.000105489118843. This agrees with the archived numerical quadrature.

**Control on the interpretation.** Replacing S by its pointer marginal tensored with an arbitrary normalized carrier state leaves this later pointer-only contrast unchanged. In particular, taking the product of the two original marginals divided by the survival mass preserves both marginals exactly and sets the carrier skew S_xu[x,u] − S_xu[u,x] to zero because the carrier marginal is real symmetric. Conversely, the original signed-law contrast in row 3175 uses that skew, which equals √3/1044 for the reached S. The two experiments can therefore respond to different features of the same preparation. This control concerns the input before the weak event. Replacing the token and its post-event pair by independent marginals after the event is a different intervention.

The comparison assumes the resolved instrument, a common basis, the specified exchange and scheduled subsequent calls. It does not explain the occurrence or delivery of any operation. Run `python -B orientation47.py` with SymPy to reproduce the [exact output](orientation47.json).
