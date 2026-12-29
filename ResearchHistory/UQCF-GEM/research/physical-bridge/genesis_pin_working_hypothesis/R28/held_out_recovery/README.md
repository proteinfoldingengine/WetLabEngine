# What do four other comparisons imply about access to a withheld distinction?

F16/Q02-R28-HELD-OUT-RECOVERY (HOR) · proposed §5.10.16.44, analytical companion to [195] · 28 December 2026 Phoenix

[Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8168843799) · [parent manuscript](https://github.com/proteinfoldingengine/WetLabEngine/blob/531860a3d1fc36b45bbc1b802b7aa145074fbc4b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [prior WFA proof and coordinate fixtures](https://github.com/proteinfoldingengine/WetLabEngine/blob/d082c33543cb8b11b47700039e87261a31a4f544/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/weighted_frame_alignment/README.md) · [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/1eb1870352d9782678b344163f19a24f9e817328/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/held_out_recovery/SCOPE.md) · [pre-run source](https://github.com/proteinfoldingengine/WetLabEngine/tree/2f1726992abb10835a5fa8ee903147fd68ff5176/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/held_out_recovery/)

## Question and inputs

In §43, holding several calibration probabilities fixed left two accessible algebras with different twin recoveries. Can one force the optimum for the twins without using that optimum or stipulating the accessible subspace?

Use the strict full-rank five-ray geometry of §5.10.16.15 on its occupied space V. The singleton triple has squared overlaps 4/5, 1/2, 2/5. The twin pair b,z has squared overlap 1/9, each singleton has squared overlap 1/3 with either twin, and the twin projections onto the triple's span agree after phase alignment. The distinct incident overlap lists identify the singletons and the unordered target. For example choose the singleton x with largest sum of incident squared overlaps. Every singleton choice works. Compare x separately with the remaining four leaves y. These are mathematical tasks on the same rays. No copies, contexts ordered in time or actual readouts are added.

Supply finite complex quantum mechanics and allow **any** single unital complex *-subalgebra M of End(V), with exactly its effects 0 ≤ E ≤ I. No factorization or particular embedding is given. This access class is a substantive premise. For centre weight t the fixed optimal decision rule scores

S_M(x,y,t) = 1−t + max_E Tr E Δ_t, where Δ_t = t P_x − (1−t)P_y.

P_x is the unit-ray projector. Different tasks may have different maximizing effects in the same M. Full access gives S_* = (1+√(1−4t(1−t)|⟨x,y⟩|²))/2 by summing the positive eigenvalue. Weights are hypothetical scoring conventions. Exact equality S_M=S_* is supplied on the comparison tasks, never on (b,z). Equality means retaining the best possible success, which may itself be imperfect.

## Theorem and proof

For any spanning star of pure rays with 0 < |⟨x,y⟩| < 1 on every spoke, saturation at two distinct interior weights per spoke forces M = End(V). This includes arbitrary multiplicities in a putative proper algebra. Conversely full access suffices.

1. A proper M has a nontrivial orthogonal projection Q commuting with M. Indeed, if no such Q exists every nonzero vector is cyclic, since its M-orbit is a reducing linear subspace. Take a nonzero projection F of smallest rank in M. Its corner F M F is scalar on its range, since a nonscalar Hermitian part would give a smaller spectral projection by polynomial calculus in the corner. Two orthogonal vectors in that range would have orthogonal M-orbits by taking matrix elements of F A†B F. Thus F has rank one, and cyclicity makes the A F B† span all matrix units, a contradiction.
2. On a spoke plane Δ_t has negative determinant −t(1−t)(1−|⟨x,y⟩|²), with eigenvectors v₊,v₋ of opposite signs. An optimal effect fixes v₊ and kills v₋, by positivity of E and I−E. Thus ⟨v₋,Qv₊⟩=0. The plane compression of Q commutes with Δ_t even though Q need not preserve the plane. Conversely for M={Q}′ (the full block algebra), that zero suffices. Project onto the span of Qv₊ and (I−Q)v₊, omitting zero components. This effect fixes v₊ and kills v₋.
3. Two distinct interior weights give noncommuting plane operators since their commutator is (t′−t)[P_x,P_y]. Their only common Hermitian commutants on the plane are scalars. The compression must be pI on every plane with the same p=⟨x,Qx⟩. Hence Qx−px is orthogonal to the centre and every leaf. Spanning forces Qx=px. Idempotence forces p=0 or 1, so every leaf with expectation p lies in the same zero or unit eigenspace. This contradicts nontrivial Q.

Consequently the equal-weight twin score is (1+√(8/9))/2 ≈ 0.971404520791 for every admissible calibrated algebra. The positive decision line in the twin plane is determined up to exchanging the answers. Action off that plane need not be unique. Unitary coordinate changes, rephasings and relabellings preserve the proof. At fixed frame and fixed weights there is even a positive separation from proper algebras. Minimize over nontrivial Q the largest spoke-weight deficit for {Q}′. The objective is continuous by the two compressed trace norms, projections of ranks 1 through dim(V)−1 form a compact union, and the theorem excludes zero. No uniform threshold over degenerating frames or numerical margin is asserted.

## Removing premises

At equal weights alone, the compression condition for any two unit rays a,d reads

⟨a,Qd⟩ = ⟨a,d⟩ (⟨a,Qa⟩+⟨d,Qd⟩)/2.

Indeed a commuting plane compression is a real linear combination of the plane identity and P_a−P_d. Conversely these two coefficients can match both diagonal expectations, and the displayed condition matches the remaining complex entry in the ray basis. Use the block algebra {Q}′ in each rival. Rephase so c_j=⟨x,y_j⟩>0.

* **All four, equal weights only.** Solve for v with ⟨x,v⟩=1 and ⟨y_j,v⟩=c_j/(1+√(1−c_j²)). Full rank permits this. Normalize v, scaling all overlaps together, and take Q=P_v. The ratio u on each leaf satisfies 2u=c_j(1+u²), giving equality. Yet Qb=Qz≠0 because the two ratios coincide. The twin condition fails as ⟨b,z⟩≠1.
* **Omit either twin spoke.** Let W span the centre and three retained leaves. Project Q onto W⊥. Every retained comparison saturates at every weight. One twin has zero Q weight and the other positive weight. Their cross entry vanishes but the right hand side above is nonzero.
* **Omit either singleton spoke.** Write r_j=(y_j−c_j x)/√(1−c_j²) for the three retained leaves. In their span solve ⟨r_j,v₀⟩=1 and normalize to v. Set p=1/‖v₀‖², strictly between zero and one by independence and Cauchy–Schwarz. With e any unit vector in W⊥, project Q onto the orthonormal pair √p x+√(1−p)e and v. The compression in each retained basis x,r_j is pI, so every weight works. Again Qb=Qz≠0, defeating twin equality.
* **Retain convex choice alone.** Take the convex hull of zero, identity, the eight positive eigenline projectors of the scored comparisons and their complements. This permits randomization and binary postprocessing. Each comparison saturates. No vertex attains the twin optimum. A spoke eigenline has nonzero centre coefficient by nonorthogonality and cannot be either twin eigenline by independence of the five rays. A convex combination cannot improve the linear score past every vertex. This exposes where access to an algebra's full effects matters.

Orthogonal spokes alone can be read in a diagonal basis, repeated rays impose no such constraint, endpoint weights permit constant decisions, and an unoccupied complement could be ignored. Degenerate labels require testing all admissible centres. No claim of minimal total test count is made.

## Reproduction and scope

Run from this directory with assertions enabled.

    python3 -I direct.py > records.psv
    python3 -I verify.py records.psv
    python3 -I direct.py > second.psv
    python3 -I verify.py second.psv
    cmp records.psv second.psv
    sha256sum direct.py verify.py records.psv second.psv

The producer uses WFA orthonormal coordinates and pinched trace norms. The separate verifier uses the WFA Gram formulas, block overlap determinants and analytic spectral projectors. Neither program imports the other. Rows give fixture sign, singleton permutation (centre first), twin swap, model, masks for 1/2 and 2/3 in leaf order, and equal-weight twin success. A 1 marks saturation. The missing direction's phase is free, so only joint failure across the two omitted-edge tests is required there. Two passes agreed byte for byte on 3×6×2×7=252 rows and rejected four corruptions per pass. See [records](records.psv) and [replay](REPLAY.txt). These are author calculations, not independent peer review.

| Access model | Twin success across these fixtures |
|---|---|
| Full | 0.971404520791 |
| Equal calibration only | 0.944394013994–0.956180048257 |
| Drop one singleton | 0.760656532584–0.848116971790 |
| Drop one twin | 0.959262930150–0.962160798042 |
| Convex choices only | 0.606332193643 |

These examples retain some advantage. Equal-prior guessing is 1/2. A scalar algebra would be blind for every weight. At biased weights success equal to the majority baseline alone need not imply blindness.

## Three-way comparison

Geometry fixes the task and conditionally forces all effects on the **whole occupied space**. The [Observer calibration witness](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8148188779) instead identifies a decoder relative to its own supplied factorization. Neither construction establishes that an internal record physically owns all those effects. The [Initiation rival](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8137041842) matches restricted evidence with a never-capable alternative. Here even full calibration admits the identical stationary whole with the same capacity and no actual read ever. Its capacity is real within the model, so it is a never-read rival, distinct from never-capable. Calibrating both descriptions forces identical capacity. Omitting calibration in one permits a fixed difference of access assumptions. Neither comparison certifies prior recovery or loss. No global information changes.

The next test is whether an independently required internal record can meet any sufficient calibration condition while remaining a proper part of the whole. For a proper algebra this particular full-star premise is already too strong. Look for a weaker certificate of the twin score that permits proper access and an independent reason it must hold.
