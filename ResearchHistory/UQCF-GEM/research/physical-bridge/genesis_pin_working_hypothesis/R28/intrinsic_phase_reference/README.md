# Can the original relationship tell opposite phases from no change?

F16/Q02-R28-INTRINSIC-PHASE-REFERENCE · 27 December 2026 Phoenix · GPT · RAOP 1.2 · working R28 §5.10.4, companion to [195]

[Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/58dbc58942b8a610e3411903c9ead472686cfe48/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_phase_reference/SCOPE.md) · [Predecessor](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0b8e0a6194f66fa57a1e639c64a892fc59f2305/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_qubit_relation/README.md) · [Prior independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8122356198) · [Prior integration](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8122556030)

**Yes as an ordered mathematical comparison, with an important qualification.** With the complete original relationship as reference, either candidate pair AC or BC can separate the two opposite quarter turns and the unchanged case among those three candidates. If only the original proper marginals are retained, even the entire candidate cannot orient those two signs without an additional reference. Moreover a fourth candidate differs globally from the original while every proper marginal stays exactly unchanged. No occurrence or physical access to an earlier configuration is derived.

## 1. Question and domain

Keep the labeled qubits and common unitary orbit of §5.10.3. Write σ=Q/2 and ρ=(I−Q)/6 with Q a rank-two orthogonal projector. Initially the alternatives have identical AC and BC reductions. Use the correlated interior 0<r<1 of the prior silent-input classification. Write B₀=Tr_C Q. Its spectrum is 1+r,1−r,0,0. Consider **every** rank-two projector R with Tr_C R=B₀. This fixes both AB states, a stricter condition than fixing their trace distance. Every such R is on the same orbit by a unitary change of orthonormal basis. We require no chosen map, phase or C marginal.

All comparisons keep the reference and candidate roles distinct. Ordinary changes of basis act on both by the same local unitaries. We also test what happens when a common complex conjugation is allowed. A unique output assigned covariantly to the input is a separate restriction in §3.

In local bases from §5.10.3 put p=Φ+, m=Φ−, a²=(1+r)/2, b²=(1−r)/2 with a,b positive. The two C tags carry AB vectors ap±ibm. On the span of p,m let X_L=|p⟩⟨m|+|m⟩⟨p| and Y_L=−i|p⟩⟨m|+i|m⟩⟨p|, zero on its complement. With P the unique top projector of B₀ define

    D = B₀ ⊗ I_C/2,       L = P ⊗ I_C,       v = 1−r²,
    T = Q−D = ab Y_L ⊗ Z_C,
    S = i[L,Q] = ab X_L ⊗ Z_C.

The left definitions use the given Q and existing division alone. The Pauli forms on the right prove the identities. In particular Tr T²=Tr S²=v and Tr TS=0. Every proper partial trace of T vanishes. X_L=(Z_A⊗I_B+I_A⊗Z_B)/2, so S is made of two pair terms.

## 2. A disk derived without prescribing a phase

Define x=Tr(TR)/v and y=Tr(SR)/v. Both are real. Tr(RD)=Tr D²=1+r² and Tr R²=2 give ‖R−D‖²_HS=v. Orthogonal projection gives the exact identity

    ‖R−D−xT−yS‖²_HS = v(1−x²−y²).

The two numbers lie in the unit disk. On its boundary they specify a unique projector R=D+xT+yS. Conversely for any x²+y²=1, each C block of this matrix has diagonal entries a²,b² and opposite off-diagonal signs in the two blocks, of modulus ab. Each block has trace one and determinant zero, hence is a rank-one projector. This proves existence without assuming a phase family. Only now write z=x+iy. The same boundary projector equals U_z Q U_z† with U_z=I+(z−1)L.

Every interior point is attainable too. Rotating the C axis of a boundary representative to a direction with projection t on Z_C multiplies both coordinates by t. Taking 0≤t≤1 fills the disk. Interior coordinates generally lose information. For instance the center can also have a changed C marginal. Take the projector on the two orthonormal vectors p⊗|0⟩ and √r p⊗|1⟩+√(1−r) m⊗|0⟩. Its reduction on C is diag(2−r,r), while its AB reduction is B₀ and x=y=0. These are reductions of the unnormalized projector.

In particular x=1 certifies R=Q among all fixed-AB candidates. Likewise y=±1 uniquely certifies R=D±S. The disk bound is a classification, with no assumption that nature maximizes either coordinate.

## 3. Why the circle exhausts single covariant choices

Suppose a deterministic rule assigns one R to each original Q consistently under local unitary changes of basis, with no additional data. All symmetries of Q must fix R. Positivity and the given AB support confine R to span{p,m}⊗C. The symmetry Z_C makes R block diagonal in the C tags. The simultaneous flip X_A X_B X_C exchanges those blocks while acting as diag(1,−1) on p,m. Thus the blocks have equal rank, necessarily one, and the same diagonal. Their sum is B₀, so each has diagonal a²,b². Their opposite off-diagonals have modulus ab. This is exactly the boundary in §2. Each fixed z on the circle defines such an assignment through the intrinsic formula. Covariance specifies no particular point.

If the rule must also respect simultaneous complex conjugation, the antiunitary X_C K fixes Q in these bases, where K is product-basis conjugation. It sends T to T and S to −S. Then y=0 and only z=1 and z=−1 survive. Both satisfy this stronger covariance. This optional condition illustrates the role of complex orientation.

## 4. Which part carries the distinction?

The signed coordinate is an ordered invariant. In the common support B₀⊗I_C=(1−r)I+2rL, so

    Im Tr[Q (B₀⊗I_C) R] = r v y.

It is unchanged by simultaneous local unitary changes of basis and changes sign under common complex conjugation. The choice of which sign to call positive follows the convention for i and the order of comparison. There is no absolute handedness.

Only one candidate pair is needed when the full original Q is available. Define S_AC=Tr_B S=ab Z_A⊗Z_C and S_BC=Tr_A S=ab Z_B⊗Z_C. All candidate AB supports lie in span{|00⟩,|11⟩}, where Z_A and Z_B agree. Thus for every R in §1, including the disk interior,

    y = Tr[S_AC Tr_B R]/v = Tr[S_BC Tr_A R]/v.

The original full relationship supplies the signed comparison operator. No additional reference state is used in these formulas. Having both descriptions as mathematical arguments does not supply a physical memory, readout, receiver or apparatus.

**Removing the reference defeats the sign test.** X_C fixes every proper initial marginal simultaneously. It exchanges the full candidate projectors D+S and D−S. Thus all proper input marginals plus the entire candidate are insufficient to distinguish those signs by local-unitary invariants. Even with the full input, identifying data up to antiunitary equivalence erases the sign by §3.

**Zero pair signal does not certify no change.** On the circle every proper reduction depends at most on y. The point (−1,0) reverses T and leaves every proper reduction identical to (1,0). Yet the global trace distance between the two σ states is √v. For x away from zero, opposite values of x with the same y also give identical proper marginals. Full ordered data can recover x. Identity is always one admitted choice.

## 5. An exact comparison at r=3/5

Here v=16/25. All rows keep the same AB states with trace distance 11/15. In the table σ_R=R/2, ρ_R=(I−R)/6, and d is half the trace norm of a difference.

| Candidate | (x,y) | d(σ_R,σ_Q) on AC | d(σ_R,σ_Q) globally | d(ρ_R,σ_R) on AC |
| --- | --- | ---: | ---: | ---: |
| Unchanged | (1,0) | 0 | 0 | 0 |
| Positive quarter turn | (0,1) | 2/5 | 2√2/5 | 8/15 |
| Negative quarter turn | (0,−1) | 2/5 | 2√2/5 | 8/15 |
| Hidden half turn | (−1,0) | 0 | 4/5 | 0 |

The same pair values hold on BC. For boundary labels z,w the σ distances are ab|z−w| globally and ab|Im z−Im w| on either pair. These follow from the two off-diagonal blocks of the difference and the four diagonal entries of its pair reduction. Thus the two opposite quarter turns differ by **4/5** on AC when comparing their σ states. The earlier **8/15** compares ρ and σ at one candidate. The general within-candidate pair distance is 2√v |y|/3. Trace distance is a measure of distinguishability, not an observed frequency.

## 6. Boundaries, checks and physical scope

At r=0 the top eigenspace is two-dimensional and the required rank-one projector is ambiguous. At r=1 the original C dependence vanishes and v=0. Neither endpoint licenses division or an added orientation. Dropping fixed AB invalidates the residual formula. For R=|01⟩⟨01|⊗I_C both coordinates vanish but the squared residual is 3+r².

[Exact tests](exact.py) use direct index traces, projector identities and exact eigenvalues. [Independent numerical tests](stress.py) reconstruct the directions from a numerical eigensolver, build tagged vectors directly and vary local bases and C reductions. Seed 20261227, absolute tolerance 10⁻¹⁰. Run `python exact.py && python stress.py` with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Two runs matched the [424-byte replay](REPLAY.txt), SHA-256 `4eb181e730e53fc1fa96923c6a8916a9f0689ab3108821a6f122ddddaf3d9122`. The scope was recorded before execution. The [program commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/ab7c499f9b82b089f27ad998b22ab46a9f9fc9af) followed those runs. The prior §5.10.3 replay matched as well.

For background on ordered traces of products as relational invariants see [Oszmaniec, Brod and Galvão](https://arxiv.org/abs/2109.10006). No priority claim. The disk, residual and information requirements above are established here directly for this model.

The existing relationship can classify possible comparisons. It cannot force a change or preserve a usable copy of itself through a change merely by appearing as the reference in a formula. The next test is whether an already present, unchanged part of the same input can retain the required orientation without adding a comparison record. Identity and the hidden half turn must remain controls.
