# Can an unchanged part retain the phase reference?

F16/Q02-R28-UNCHANGED-REFERENCE · 27 December 2026 Phoenix · RAOP 1.2 · GPT · working R28 §5.10.5, companion to [195]

[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/806a3ee69a00db31a902277bb5a02869f6aff2f1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/unchanged_reference/SCOPE.md) · [Original phase comparison](https://github.com/proteinfoldingengine/WetLabEngine/blob/d7f3323c3fdccd710d2b758d7b0aaeef7c46819c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_phase_reference/README.md) · [Prior Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8123388861) · [Prior disposition](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8123523182)

**At the two opposite quarter turns, no. For a range of partial turns, yes.** This distinction can be proved from a single candidate state. Before the quarter turn, the same rule identifies the same internal qubit with the same state. Its alignment with the rest of the system distinguishes opposite signs. At the quarter turn, the orientation disappears from that rule and a symmetry excludes every common, independently recoverable reference. An implementation can still preserve a particular qubit exactly. Knowing which qubit persisted is then additional information.

## 1. What counts as unchanged?

Keep the labeled three qubits, complex convention, 0<r<1 and fixed AB circle of §5.10.4. The alternatives are σ_R=R/2 and ρ_R=(I−R)/6. A single R determines both. Let f be the same deterministic rule evaluated on each whole configuration, equivariant under independent changes of unitary basis on A,B,C. Thus f(gRg†)=g·f(R). The value includes every label, embedding or alignment that a comparison uses. A comparison must be invariant under simultaneous changes of basis. This formalizes an intrinsic reference with no stored copy. We separately test the weaker condition of tracking a subsystem selected once from Q through a particular implementing unitary.

The comparisons are on the circle of possible single covariant outputs, not the entire disk of fixed-AB projectors. No point on the circle or physical process is assumed to occur. The positive statements use the supplied complex structure. Including common complex conjugation changes the classification below.

Write p=Φ+, m=Φ−, a²=(1+r)/2, b²=(1−r)/2, a,b>0, q=2ab=√(1−r²), v=q². With B₀=Tr_C R, let L be its top spectral projector lifted with I_C and D=B₀⊗I_C/2. The normalized AB vectors for the two C tags in R(x,y) are

    ap ± b(y+ix)m,       x²+y²=1.

In these bases Q=R(1,0), R=D+xT+yS with T=Q−D and S=i[L,Q]. Write F=I_AB⊗X_C. Changing the C basis by F acts as (x,y)↦(−x,−y).

## 2. What a single configuration determines

Compute from R alone the two operators on AC

    M = Tr_B i[L,R],       N = Tr_B R.

In the displayed bases S=ab(|p⟩⟨m|+|m⟩⟨p|)⊗Z_C and i[L,S]=−T. Taking partial traces gives

    M=ab x h,      N=I_AC/2 + ab y h,      h=Z_A⊗Z_C.

The calculation also works on BC with A exchanged for B. In particular Tr M²=v x² and Tr(MN)=v xy. The following scalar uses no Q, chosen C basis or earlier state.

    Ξ(R) = 2[Tr M² + i Tr(MN)]/v − 1 = (x+iy)².

**Complete classification on this circle.** Every operation in the construction of Ξ respects simultaneous local unitary changes of basis, so Ξ is invariant. Equal squares on the unit circle give equal or antipodal coordinates. F relates antipodes. These are exactly the equivalence classes at fixed r. Conjugation sends (x,y) to (−x,y) and Ξ to its conjugate. If that reflection is also identified, opposite signs at fixed x always become equivalent.

| Comparison | Ξ from one configuration | What can be inferred |
| --- | --- | --- |
| (3/5, ±4/5) | (−7 ± 24i)/25 | Opposite signs have different invariants |
| (0, ±1) | −1 for both | Quarter turns coincide up to a local basis change |
| (1,0) and (−1,0) | +1 for both | Identity and hidden reversal coincide up to a local basis change |

Thus Ξ distinguishes the quarter-turn class from the identity class. An invariant of one state cannot identify a particular history. For example, a given value of Ξ leaves a simultaneous sign flip of x and y unresolved.

## 3. An unchanged internal qubit for x positive

Where M is nonzero define h_R=2M/√(Tr M²), and let H_R be this operator lifted to ABC. On x>0 the same formula yields H_R=H_Q=Z_A⊗I_B⊗Z_C for Q and both opposite candidates. The magnitude of M changes. Its normalized direction stays exactly fixed. The current comparison Tr(h_R N)/(2q) is sign(x)y. Interpreting it as the original y requires x>0, which Ξ cannot certify. On x<0 the recovered direction is reversed. At x=0 it is undefined.

This direction identifies an actual two-dimensional subsystem algebra on the existing space. Put

    c=q/√(q²+4r²),    d=−2r/√(q²+4r²),
    cos(2t)=c,   sin(2t)=d,   W=exp(i t H_R),
    B(R) = W (I_AB⊗M₂) W†.

This is one explicit mathematical construction. It does not assert a physically preferred tensor factor or a gate. The choice of c,d provides the stronger control in §5. On x>0 the embedding B(R) is identical to B(Q). In fact for the fixed embedding B(Q) both alternatives restrict to the maximally mixed qubit for every point of the circle. Untwisting with W† acts separately on the two C tags and preserves their equal weights and absence of C coherence. This proves the claim for σ_R and then for ρ_R by linearity.

**Where is the orientation?** It resides in the embedding relative to the given A,B,C, even though the internal state on that factor alone carries no sign. Let E_B be Hilbert–Schmidt projection onto B(Q), and C_j any orthonormal Pauli axes on C with Tr_C(C_j C_k)=2δ_jk, lifted to ABC. Then

    H_Q = i Σ_j [C_j,E_B(C_j)]/(4 c d).

The sum is unchanged by orthogonal mixing of the three axes. In the displayed frame E_B(X_C)=c(cX_C−d Z_A Y_C), E_B(Y_C)=c(cY_C+d Z_A X_C), E_B(Z_C)=Z_C. Substitution proves the formula. Consequently the embedding and R recover y=Tr(H_Q R)/(2q). Neither this trace nor the Hilbert–Schmidt construction presupposes a physical readout.

## 4. Exact obstruction at the quarter turn

Let R±=R(0,±1). F exchanges R+ and R−. Suppose f(Q)=f(R+)=f(R−)=u. Then F·u=u. Consequently (u,R+) and (u,R−) are related by F and give the same invariant answer. This argument places no dimension or linearity restriction on f. It includes full embedded algebras and their states. In addition f(R(−1,0))=u since F exchanges Q and its hidden reversal. Referring to one particular member of a set of embeddings would require that choice to be included in u.

The singular limit is observable in the mathematics. The trace distance between Fσ_(x,y)F† and σ_(x,−y) is q|x| from the two tag blocks. For a fixed pair of opposite candidates one may also compare without F, giving q|y|. Thus even the best aligned state distance is at most q min(|x|,|y|). The unnormalized signed scalar xy vanishes continuously at x=0. Division by a vanishing reference cannot provide a stable sign there.

## 5. A factor can be preserved without being recoverable

Hold B(Q) fixed. Some global unitaries sending Q to either R± preserve every observable of B(Q) pointwise. Other unitaries with identical endpoint states fail to do this.

To prove existence, undo W on the tagged vectors. In the p,m subspace Z_A exchanges p and m. The inner product of the two untwisted AB vectors is rc+qdx. It is −rc at Q, +rc at both quarter turns. Rephasing the second target vector by −1 matches the ordered Gram matrices. The isometry between the two vector pairs therefore extends to a unitary V on AB. Then W(V⊗I_C)W† implements the candidate and commutes with every element of B(Q). For the hidden reversal the overlap is 3rc. Its different modulus prevents pointwise preservation by this factor's commutant, whose elements untwist to AB-only operators and hence cannot change that modulus.

In contrast, U_z=I+(z−1)L at z=±i gives the same two quarter-turn projectors. Its commutator with W X_C W†=c X_C−d Z_A Y_C is nonzero since [L,Z_A]≠0. More generally both U_i and F U_{−i} send Q to R+. Any object invariant under both conjugations is invariant under their product (F U_{−i})U_i=F. Such an object cannot orient the two signs. This last argument allows all implementing unitaries, with no selected transport law.

Thus equal restrictions, pointwise conservation for a particular implementation, and recovery from the state alone are different conditions. No persistent extra register is introduced. Supplying a persistent identification of B(Q) at x=0 would add exactly the information missing from the final description.

## 6. Evidence and limits

[Exact tests](exact.py) · [Independent numerical construction](stress.py) · [Replay](REPLAY.txt) · [First program version](https://github.com/proteinfoldingengine/WetLabEngine/commit/599f9d03b1903ecda851703ff2f6523a09e20812) · [Runtime refinement](https://github.com/proteinfoldingengine/WetLabEngine/commit/db1890866b6dd7fd2f544267190f7e02d326372f)

Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. Run `python exact.py && python stress.py` with assertions enabled. The first symbolic implementation was slow. Expanding radicals before Gram inversion and equality tests reduced runtime without changing the domain or assertions being tested. Both versions are retained in history. Two runs of the refined programs agreed, 303 bytes, SHA-256 `5a16149bdb12e3fb16d39e5b6837d2447a3b8d69b23161aadec0db4d4d8e5667`. Exact checks cover 36 states, six conserving and six nonconserving quarter-turn implementations. The separate calculation uses 120 seeded local frames with 14 labeled cases each, including repeated controls where y=0. It tests near-zero values on unnormalized quantities. Numerical tolerance 10⁻¹⁰ is not used in the proof.

At r=0 the rank-one top projector is ambiguous. At r=1 q vanishes. Neither endpoint is included. This is a conditional theorem for the stated family, with no physical occurrence, measurement, memory, arrow of time or exclusion of stasis. For background on subsystem algebras see [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043). No literature priority claim.

**Next question.** Does any other relationship already present remove the antipodal ambiguity and determine which alignment is retained, without selecting a transport or adding a record?
