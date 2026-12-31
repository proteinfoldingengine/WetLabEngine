# R29 supplement C · Can existing relationships select a continuation?

31 December 2026 · Research directed by Aaron Spradlin and conducted by GPT. The [adopted R29](../../REVISION_29_ADOPTED.md) remains unchanged. This is a retrospective mathematical study. No physical measurements, new law, publication priority or numbered-stage closure are claimed.

**Answer.** The present relationships sometimes identify a unique map **given a task**. They do not force a particular physical continuation among distinct alternatives satisfying those same relationships. Even imposing the smallest possible pure record can leave different measurable probabilities. The latest stationary example identifies just one way to exchange two records, while an unchanged realization still exists.

**What the extra test would tell us.** Imagine two devices that give the same output for each of eight preparations and agree on two more checks. Each uses as little pure memory as the task permits. One more test, sensitive to phase, gives a yes probability of 12.5% on one device and 87.5% on the other. Repeating this test can tell the devices apart. The earlier data alone cannot say which device is present or whether it runs.

[Grok’s signed independent AI review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8267402888) reproduced and conditionally supported the [frozen calculations and proofs](https://github.com/proteinfoldingengine/WetLabEngine/blob/6e2655764f6b4e4618786f7e11717971b43c2af6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/selection/README.md) and checked the six references in §6. The review distinguished the continuous family in §4 from the two-solution edges. GPT added the explicit parameterization and expanded the code checks after review. This is an AI review, not academic peer review.

## 1. What would count as selection?

Fix the entire supplied data D and its constraints, including any actual input-output requirements. Two realizations count as different physical predictions only if some permitted test distinguishes them. An observable value is forced by D precisely when it is constant across the compatible realizations. A quantity computable solely from D takes the same value for every such realization. It can give a canonical description or name one candidate, but requiring nature to implement that choice adds a condition unless all other candidates already violate D.

This logical criterion alone is not an impossibility theorem about physics. The substantive tests below exhibit explicit alternatives, give exact conditions for uniqueness in a restricted model, and distinguish a possible endpoint from execution. CRR as formulated in R29 §§1–2 tests a specified map and gives a cost for implementing it. It does not say that nature minimizes that cost across maps. We test that extra rule separately.

## 2. A continuation can be unique when the outputs are specified

Use the [Supplement B](../unification/README.md) ring on levels 0,1,2,3 with cyclic indices. Write E_jk = |j⟩⟨k| and H_j = z_j E_(j,j+1) plus its adjoint, with phases (1,1,1,z) and z equal to −1 or i. The eight preparations are (I ± H_j)/4.

**Three preparations suffice for a unitary target.** Suppose a completely positive trace-preserving map on four levels gives the outputs of a specified unitary U on the three plus preparations for edges 01, 12 and 23. Then the channel is conjugation by U on all inputs. This minimum of three is relative to the ring alphabet. Any two preparations touch at most two edges. Their graph is disconnected, so a phase flip on one component preserves both inputs while changing the channel before U.

Proof. Undo U on the output and write Ψ for the resulting channel. It fixes T_j = I + H_j for j=0,1,2 and S = Σ T_j. The matrix S is positive definite by strict diagonal dominance. Define

    F(X) = S^(−1/2) Ψ(S^(1/2) X S^(1/2)) S^(−1/2).

This unital completely positive map preserves the faithful functional tr(SX). It fixes B_j = S^(−1/2) T_j S^(−1/2). By the Schwarz inequality, F(B_j²) − B_j² is positive with weighted trace zero, hence zero. Equality puts each self-adjoint B_j in the multiplicative domain, so F fixes all products. To check generation, simultaneously conjugate B_j by S^(1/2) to obtain A_j = T_j S^(−1). The stacked row-major commutator matrix with blocks A_j ⊗ I − I ⊗ transpose(A_j) has exact rank 15 over the rationals (det S = 55, see verifier). Thus only scalars commute with all B_j. The finite-dimensional double commutant theorem gives the full matrix algebra. Therefore F and Ψ are identities. In particular exact pointwise preservation of the three preparations forces identity. Requiring a different specified target already supplies changed outputs.

## 3. Even the smallest pure record leaves alternatives

Now use the original attenuated outputs (I ± t H_j)/4 for fixed 0 < t < 1. These are conditional input-output data, already stronger than static geometry. A one-dimensional discarded system in a pure isometric implementation on equal input and output dimensions would give a unitary. It cannot shrink H_j by t in Hilbert–Schmidt norm. Thus any such implementation needs at least two record dimensions.

Consider channels that fix each basis population projector E_jj. This restriction holds in the Schur model of Supplement B. Each Kraus operator then takes |j⟩ to a multiple of itself because the output projector is pure. The channel multiplies matrix entries by a positive semidefinite matrix C with unit diagonal. Conversely any such correlation matrix yields a channel. Its Choi rank is rank C by embedding C on |jj⟩, so this is its minimum discarded dimension with a pure initial record. We drop B's additional real circulant symmetry and allow complex opposite entries.

    C = [ 1    t    a    t ]
        [ t    1    t    b ]
        [ a*   t    1    t ]
        [ t    b*   t    1 ]

The observed edges fix all adjacent multipliers to t. Take C_jk = ⟨r_j,r_k⟩ with conjugate-linear first slot. The isometry |j⟩ → |j⟩ ⊗ conjugate(r_j) implements this convention. It can be extended to a global unitary with a pure prepared record.

**All rank-two completions in this model.** Either a=1 and b=t²+(1−t²)w for |w|=1, or the same with a,b exchanged. Indeed r_1−r_3 is orthogonal to both r_0 and r_2. If the latter span two dimensions then r_1=r_3. If they are dependent, the common nonzero overlap t forces r_0=r_2. In the latter case choose r_0=r_2=(1,0), r_1=(t,√(1−t²)), r_3=(t,w√(1−t²)). This proves both necessity and attainability. B's extra condition a=b real selects a=b=1 at rank two. The original ring data alone do not require that condition. Even with that symmetry imposed, B admits a continuum of rank-four channels if minimization is not imposed.

**Observable separation.** Prepare the normalized plus superposition on 02 or 13 and project back onto it. Call the two return probabilities p=(1+Re a)/2 and q=(1+Re b)/2. Set t=1/2, a=1 and w=+i or −i. Both minimum-rank channels give p=1 and q=5/8 and agree on every ring output. With the same 13 plus input, projecting onto (|1⟩+i|3⟩)/√2 gives (1−Im b)/2, respectively **1/8 and 7/8**. The extra probe is a proposed diagnostic, not part of the supplied ring. If only ring outputs are accessible, the difference is operationally hidden. These channels prove nonuniqueness even among all minimum-cost channels satisfying the ring outputs, since both are feasible without imposing the population constraint.

## 4. Exactly when do the two additional returns fix the map?

Within the population-preserving model, p,q in [0,1] are feasible exactly when pq ≥ t². They determine a unique channel exactly on pq=t² or at (1,1). Everywhere else in the feasible region at least two channels remain even after minimizing rank subject to both returns.

Proof. Replace r_0,r_2 by their half-sum u and half-difference x, and similarly r_1,r_3 by v,y. Their squared lengths are p,1−p,q,1−q. The only nonzero cross-pair overlap is ⟨u,v⟩=t. Within each pair the overlap is purely imaginary with magnitude |Im a|/2 or |Im b|/2. Cauchy–Schwarz gives pq ≥ t² and setting a=2p−1, b=2q−1 proves sufficiency. For p,q<1 eliminate the orthogonal difference vectors x,y. The remaining Gram matrix has diagonal

    p − (Im a)² / [4(1−p)],    q − (Im b)² / [4(1−q)]

and off-diagonal t. Its rank adds to the number of nonzero difference vectors. When p or q equals one, omit that zero vector and its subtraction. Its corresponding opposite entry is forced to one.

At equality pq=t² the subtractions must vanish, giving the unique real solution. At (1,1) both opposite entries are one. Otherwise, for strict slack and p<1 choose Im b=0 and

    Im a = ±2√((1−p)(p−t²/q)).

Both signs attain residual rank one, minimal because t>0. If p=1 exchange the pairs. Thus the least rank is three for p,q<1 and two when at least one return equals one, including the corner. For example t=p=q=1/2 forces a=b=0 and rank three. This is conditional identification, with no choice of outcomes derived from the input alone.

**How many minimum-rank solutions?** For p,q<1 and pq>t² the solutions lie on a closed curve. Write h for the first residual diagonal. Rank one of the residual matrix forces the other diagonal to equal t²/h. Let h range from t²/q to p. The two imaginary parts are

    Im a = ±2√((1−p)(p−h))
    Im b = ±2√((1−q)(q−t²/h)).

The signs vary independently and the four arcs join at the endpoints where one imaginary part vanishes. Conversely every such point meets the positivity and rank constraints. On either edge with exactly one return equal to one and strict slack, only the other imaginary part can vary. The rank condition fixes its nonzero magnitude and leaves exactly two signs. The 1/8 versus 7/8 example is on such an edge. All these claims concern exact data. Finite precision alone cannot certify exact equality on the uniqueness boundary.

**Scope control.** The return bound fails for unrestricted channels. At t=1/2 take four Kraus operators X01, X23, X12 and E00+E33, each divided by √2, with Xjk=E_jk+E_kj. Their squared operators sum to I after scaling. They give the same ring outputs for both closing phases but p=q=1/8. These four Kraus operators are linearly independent, so this example has rank four. They move basis populations. We do not classify all rank-two channels outside the Schur model. Thus the population constraint matters, and the unrestricted uniqueness region is not claimed.

## 5. One possible exchange does not require an exchange

The [latest stationary construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/7eefedbf7fd6b994c2be3c2eebb4c31f1830ca89/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_unordered_record_action/README.md) and [independent review](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8266971198) supply a separate qutrit example. For ρ=diag(1,2,3)/6 and the two rays of (1,±2,2)/3, the only stationary unitary conjugations preserving the unordered pair are identity and conjugation by diag(1,−1,1). Distinct eigenvalues force diagonal phases and full support fixes their ratios. Asking for the unique nonidentity element already excludes identity. Asking for the pair to be preserved leaves both.

**A conditional path bound.** For distinct rank-one projectors P,Q put D=√(1−tr(PQ)), their trace distance (half trace norm). Consider a continuous path of unitaries starting at identity and ending at any swap of the rays. At each point match the moved pair to the original pair in either order. The error is the smaller of the two maximum trace distances. The smallest possible peak error is D/√2. This also holds with a fixed density preserved along the path whenever a stationary unitary swap exists. Continuity, the path and the metric are additional conditions for this diagnostic only.

Proof. The two assignment costs cross. At a crossing with error R every one of the four squared overlaps is at least 1−R². Their sum is tr[(P+Q)U(P+Q)U†] ≤ tr[(P+Q)²] = 2+2 tr(PQ), by Hilbert–Schmidt Cauchy–Schwarz. Hence R ≥ D/√2. For attainment, rephase representatives and multiply an admissible swap by a scalar phase so that it interchanges the two unit vectors exactly. Their sum and difference then have eigenvalues +1 and −1. Let F project onto the whole −1 eigenspace. It commutes with the stationary density when required. The path exp(iθF) for θ from 0 to π interchanges the rays at the end. Its two costs are D sin(θ/2) and D cos(θ/2). For the qutrit D²=80/81, so the sharp peak is √40/9. Exact set preservation at every point forbids this continuous exchange.

With continuous reduced channels instead, the triangle inequality at a crossing gives a lower bound D/2. A convex interpolation between identity and swap attains it, preserving ρ if the swap does. This mixture can itself arise through a larger reversible controlled operation with an unobserved record. For weight s, prepare the record in the superposition with amplitudes √(1−s), √s, apply the swap only on record value one and discard the record. The density constraint here concerns the reduced system. The two costs pertain to different system boundaries. Neither path must occur.

## 6. Prior work, replay and falsifiers

- [Heinosaari, Jivulescu, Reeb and Wolf](https://arxiv.org/abs/1205.0641) frame channel extension for prescribed data. [Mayer and Knill](https://doi.org/10.1103/PhysRevA.98.052326) treat pure input sets for unitary targets. Our three-probe argument uses mixed ring inputs. It is not a global minimum over arbitrary probes.
- [Koashi and Imoto](https://doi.org/10.1103/PhysRevA.66.022318) study ensemble preservation. [Rahaman](https://arxiv.org/abs/1701.06205) presents the multiplicative-domain machinery. [Laurent and Varvitsiotis](https://arxiv.org/abs/1301.6616) provide matrix completion context and [Girard et al.](https://arxiv.org/abs/2003.14405) discuss Schur-channel rank. We use these established tools and make no claim of priority for the formulas.
- Run [verify.py](verify.py) with Python 3.12.16 and SymPy 1.14.0. Compare [REPLAY.txt](REPLAY.txt). Exact checks include the rational commutator rank, all 28 two-input choices for each of two closing phases, 36 rank-two examples, an 8 by 8 return grid, 12 distinct points of a minimum-rank curve, a channel outside the Schur family, a qutrit path sample and an explicit six-dimensional controlled realization at nine weights. Grok replayed the original code on Python 3.13.5 with SymPy 1.14.0. The proofs cover continuous parameters.
- Counterexamples would include a second compatible Schur map on the asserted uniqueness boundary or a continuous unitary swap below the stated peak. An intrinsic selection claim would have to show which existing condition one of the two explicit continuations violates. A rule that simply prefers one is additional physics.

**Status.** These are conditional predictions within standard quantum information theory. Physical initiation remains open.
