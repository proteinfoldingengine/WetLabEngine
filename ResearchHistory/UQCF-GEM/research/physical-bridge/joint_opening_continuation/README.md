# Can the changed record start the next interaction?

December 13, 2026 · Unnumbered exploratory continuation of [revision 18](https://github.com/proteinfoldingengine/WetLabEngine/pull/357) and [PR #356](https://github.com/proteinfoldingengine/WetLabEngine/pull/356). Native bridge NOT_DERIVED.

## Result

For one qutrit target, the event pointer together with the changed carrier can test whether a direction opened **without being given the old plane or the event ray**. A fixed unitary on that pair can respond to every opening and leave every nonopening unchanged. It requires no conditional instruction or secondary measurement. The same premises allow the identity. The new unitary is a comparison supplied here. The two established projections cannot implement an active response with this exact quiet requirement. A separate argument covers finite classical decision trees built from those measurements and arbitrary sharp carrier projections, including the noncommuting archived closure.

There are three different statements here. The state can determine where a fixed coupling has an effect. The inspected operations fail to provide that coupling under the conditions below. The mathematics does not say an additional interaction has to run.

## 1. Inputs and the delivery challenge

Take a first occurrence as given. Its identification with this particular weak instrument is supplied. Use H = C³, a fixed unit vector x, target Y = x⊥ and L = projection onto Y. The old support is any plane S = span(x,u), where u is a unit vector in Y. Let v complete (u,v) in Y. In this report x is a target normal, unrelated to the P1 pruning variable. The prior ρ is positive definite on S and zero off it. Keep the strength 0 < η < 1 fixed within a test.

Use the [#338 pointer](https://github.com/proteinfoldingengine/WetLabEngine/blob/80a2a6ea579a990256c93c355962ecb9451696de/ResearchHistory/UQCF-GEM/research/physical-bridge/minimal_weak_event_pointer/README.md), the [#344 operator representation](https://github.com/proteinfoldingengine/WetLabEngine/blob/8cabfada12f920799ef4959b223e03e746882d74/ResearchHistory/UQCF-GEM/research/physical-bridge/relational_support_guard/README.md) and the [fixed rank predicate](https://github.com/proteinfoldingengine/WetLabEngine/blob/0cec2efc567246b7d8b9d0bf575713e4757f7473/ResearchHistory/UQCF-GEM/research/physical-bridge/pointer_rank_guard/README.md). For a unit ray q write

    Q = |q><q|,  b = √(1−η),  c = √(1+2η)−b,  K = bI+cQ,
    d_q = Tr(KρK),  σ = KρK/d_q,
    φ(q) = vec[(6Q−I)/(3√3)],   J_q = |φ(q)><φ(q)| ⊗ σ.

Here vec(|a><b|) = a ⊗ conjugate(b). The code converts between this representation and the Hermitian Kraus basis. J_q is the normalized output of the specified rank-one environmental measurement on the coherent writer V, with the measured pointer retained. The audit forms it by acting on VρV† and checks the product formula. The unmeasured writer, a discarded environmental outcome, and this retained pointer are different resources.

**Quiet contract.** Require a fixed second operation to preserve the entire carrier marginal for every valid nonopening at every such old plane and density. This is a strong, testable additional requirement. A nonopening has x†q = 0 or v†q = 0, by #356 or by taking the two-by-two determinant of LK on S. These rays have zero Haar measure. We require exact pointwise behavior on them. They are valid interventions with positive weak density, not a positive-probability idle interval. No claim follows for a merely statistical quiet test.

**Delivery first.** Compare W_R, giving φ(q) to the accessible pointer and φ(x) to an inaccessible sibling, with W_E, which exchanges those two records. Both have the same initial receiver blank, selected branch probabilities, changed carrier and total record up to the swap. Every test below sees just one pointer and the carrier. Under W_E the contrast of the proposed operation vanishes. If the receiver already owns the measured register, W_E violates that extra ownership condition. The carrier law alone does not impose it. This is the quantum analogue of the receiver-location test. No identification with the extensive-grade P1 pushforward or its actual owner is obtained.

## 2. What the live pair determines

Use the normalized vector and projection

    g = (vec(|u><x|) ⊗ v − vec(|v><x|) ⊗ u)/√2,   G = |g><g|.

A change of basis of Y multiplies g by a determinant of modulus one. G therefore depends on x alone. Neither the old support nor the orientations u and v are operational inputs. The effect is one line in the antisymmetric sector of #344. That earlier work tested alignment with the event ray. Here the condition is opening of a fixed target across unknown old planes.

For arbitrary y the overlap with φ(q) ⊗ Ky is proportional to the determinant of the Y components of q and Ky, multiplied by the conjugate of x†q. The cQ term cancels from that determinant. Squaring and averaging over the prior on S gives

    p = Tr(G J_q) = (2/3) b² |x†q|² |v†q|² <u|ρ|u> / d_q.

This is positive exactly on openings. A click certifies opening and silence is inconclusive. Full support matters. The pure x boundary has p = 0 even if the declared two-plane would have opened. The more informed #356 test uses the old plane and can succeed more often.

**Uniqueness.** Quiet joint vectors span exactly g⊥. To prove it, take a linear functional vanishing on all of them. For q in Y, varying the old plane makes every carrier vector available because K is invertible and preserves Y. For arbitrary q choose a plane containing q and x. Its output includes x and q. The functional thus kills all pointer vectors tensored with x, since the tokens span the whole nine-dimensional pointer space. For the remaining argument use the invertible token map M ↦ (6M−Tr(M)I)/(3√3) on the pointer. In these untransformed coordinates the other zero conditions are

    C(q ⊗ conjugate(q) ⊗ q) = 0 for all q,
    C(q ⊗ conjugate(q) ⊗ y) = 0 for q in Y and all y.

The first condition forces antisymmetry in the first and last slots by polynomial coefficient comparison over complex q and its conjugate. The last slot annihilates x, hence so does the first. The second condition leaves just the conjugate x column in the middle slot. The resulting one-dimensional annihilator is traceless on the pointer slots, so the token map merely rescales it. This proves the span claim. Positivity then forces every zero-false-positive effect to be tG, 0 ≤ t ≤ 1. Pointer alone fails since every q can be quiet for some S. Carrier alone fails since the quiet family covers H.

**Removing even the target.** For the different question of detecting motion of an arbitrary unknown old plane, every q is quiet on every plane containing it. Varying those planes covers the whole carrier for that q. Quiet joint vectors span all 27 dimensions. No universal positive exact flag exists on this interface. The same argument by linearity on densities forces a carrier-preserving quiet channel to preserve the carrier for every such pair. This does not rule out an independently justified target, a different relational predicate or a restricted preparation family.

## 3. Classifying all carrier responses under exact quiet preservation

Let a fixed trace-preserving channel from the pair to the carrier have isometry T with the discarded factor first. This includes any deterministic update with unread secondary outcomes. For fixed quiet q and old plane, full-rank priors give all full-rank states on KS by inverse filtering. Continuity includes each pure vector y there. Preserving a pure carrier requires

    T(φ(q) ⊗ y) = a_q ⊗ y.

Linearity on superpositions makes the environment vector common to that plane. All relevant quiet planes for a given q share x. For q in Y the line x is fixed by K. For q in S the whole plane is preserved. Thus the vector is well defined. On the span of φ(q) ⊗ x this defines an isometry F of the pointer and a_q = F φ(q). Section 2 implies T = F ⊗ I on g⊥.

Write T₀ = F ⊗ I. Orthogonality of the images gives

    Tg = λ T₀g + √(1−|λ|²) w,   |λ| ≤ 1,

where the optional unit vector w is orthogonal to the entire range of T₀. This puts its environment in the orthogonal complement of the range of F. Cross terms with that part vanish in the carrier trace. With Dλ = I+(λ−1)G and τ the carrier state of w, the full response is

    Tr_pointer(Dλ J_q Dλ†) + (1−|λ|²) p τ.

Conversely these channels exist if the indicated auxiliary space is supplied. For a unitary on the same 27 dimensions only a phase λ remains up to a pointer-only unitary. On an opening let h be the normalized Y component of q. It is an analysis direction only. Contracting g with φ(q) gives a carrier vector orthogonal to h, so the linear cross terms vanish in its population. The gain is exactly

    p [ |1−λ|²/2 + (1−|λ|²) <h|τ|h> ].

Thus every nontrivial member changes the carrier on every opening. The identical input law also permits λ = 1. This is a conditional classification, not a derivation of a nonzero coupling. The reflection λ = −1 is the only nonidentity phase if a real sign is additionally required. It simply exchanges two orthogonal product vectors on the relevant slots. No measurement, separate yes/no decision or ray-controlled instruction is in this unitary. Applying it in the first place remains supplied. Its square is identity, so it does not prove one-way renewal.

## 4. Do the existing operations supply the response?

**Generator test.** Let A be the scalar pointer projection tensored with carrier identity and B = VV† the writer range as in [#342](https://github.com/proteinfoldingengine/WetLabEngine/pull/342) and [#343](https://github.com/proteinfoldingengine/WetLabEngine/pull/343). Put a = vec(|u><x|) ⊗ v and f = vec(|v><x|) ⊗ u. Both are traceless on the pointer and V† contracts their matrix adjoints against orthogonal vectors. Thus A and B annihilate both. In particular G cannot act on the intact writer before its pointer measurement.

Every operator in the unital algebra generated by A and B acts as a common scalar on a and f. Even adjoining coordinate projections on the three separate slots in this basis leaves each of the two lines invariant. Consider a trace-preserving joint channel whose individual joint Kraus matrices M belong to that algebra or its indicated extension. Apply section 3 with the output pointer included in the discarded factor and take each Kraus component. Then M equals F_M ⊗ I on g⊥. Evaluate on (a+f)/√2. The two carrier factors are orthogonal, so F_M must take each of the two pointer vectors to the same multiple as M does on its corresponding product. It follows that M agrees with F_M ⊗ I on a and f separately, hence on g as well. Every such channel leaves the carrier unchanged. This is stronger than failure of one detector. The actual weak routine accepts an explicit outcomes iterable, and the sharp helper accepts a projector and strength. Neither constructs this new exchange.

**Supplement after the planned checks.** Even adding noncommuting carrier projectors in a finite classical measurement tree does not fix the obstruction. Allow the two projectors A,B, their complements and arbitrary nontrivial carrier projections. Use the original minimal_face_path with strength s in [0,1] and either branch, with arbitrary classical choice from previous results. Require the complete secondary channel to be trace preserving. Outcomes are resolved or decohered, with no coherent recombination of histories. No extra unitaries or new registers carrying the original plane are allowed.

1. For fixed q perpendicular to x, section 3 forces the distribution of every recorded prefix to be independent of the carrier input. All pure inputs are available in the quiet family at this q, and the discarded output including all branch labels is the same. A prefix effect on this carrier must be scalar.
2. Before any nontrivial B or carrier test, products of scalar-sector branches have form a₀A+b₀(I−A) with nonnegative coefficients. Ignore unreachable prefixes and zero strength. A nontrivial carrier projection gives a nonscalar effect on any reachable such path. This includes each original closure projection in predictive_consumer.active_event_projectors.
3. For a B test put κ = c²/12. Compress V† after this pointer prefix on φ(q) ⊗ H. The resulting operator is C I + D(Q−I/3), where C = a₀√(1−3κ+κ/3)/3 and D = b₀√(4κ/3). Squaring gives eigenvalue difference D(2C+D/3) between q and an orthogonal vector. The first face branch scales the difference by 2s−s², with the opposite sign for the complementary outcome. Whenever b₀ > 0, this violates step 1. Each q used in this argument is a legitimate quiet ray.
4. If b₀ = 0, the prefix has already erased the event-specific part of the token. Its probability is constant and the normalized pointer is fixed. For one quiet q perpendicular to x, all pure carrier inputs occur. A convex mixture equal to each pure carrier requires this positive-weight subtree to preserve each of them. It therefore preserves the carrier on active inputs too. Paths involving only A operations are carrier neutral.

Thus neither introducing an ordering of these stock tests nor adapting it to their classical results forces a second interaction. This argument excludes neither other physically justified primitives nor coherent control outside the stated algebra. A general coherent algebra obtained by adding noncommuting carrier matrices is not covered by the finite-tree proof.

## 5. Matched checks and quantitative consequences

Use [#355](https://github.com/proteinfoldingengine/WetLabEngine/pull/355) with x = e₁, u = e₂, v = e₀, η = 1/2 and the complete old P₀-projected loss-plane state. Its u population is 5/14. For q = (x+v)/√2 the primary density is 55/56. With the **same** fixed diagnostic population |v><v| before and after the secondary response:

| Secondary operation on the actual selected pair | Population gain |
|---|---:|
| Identity | 0 |
| Reflection with the record delivered to the inaccessible sibling | 0 |
| Reflection with the other initial target normal u | 0 |
| Sharp test of G with both secondary outcomes kept | 1/33 |
| Joint reflection with the paired token | 2/33 |

The G outcome itself has weight 1/33. The unread sharp test is the equal mixture of identity and reflection. For this focus h = v. The program uses no postselection of the secondary outcome. Choosing h on a general ray would be a supplied diagnostic. The following calculation uses a constant v even as q varies.

**Averaging over the primary law.** With the pointer still present after the specified primary measurement, integrate against d_q times normalized complex Haar measure. Write M = <φ|G|φ> on the carrier. Then M = (2/3)|x†q|² (||Lq||² L − |Lq><Lq|), MK = bM and Tr_pointer G = L/2. The change from reflection times d_q is

    2 d_q p L − 2 {M,KρK},

where braces denote the anticommutator. Put y = <u|ρ|u>. The mean click weight is b²y/18 by E[|x†q|² |v†q|²] = 1/12. As ρv = 0, the mean of <v|MKρK|v> is −bc y/90 by E[|x†q|² |u†q|² |v†q|²] = 1/60 and cancellation of unmatched phases. Hence the fixed v gain is y(b²/9 + 2bc/45). These moments follow by integrating the uniform distribution of the three squared moduli over their simplex. At the focus the mean flag is 5/504, the reflection gain is **1/36** and the unread sharp gain is **1/72**. No fine ray is chosen to get those averages. Omitting the primary pointer measurement and applying the reflection immediately to V gives zero gain.

## 6. Reproduction, limits and next question

The [prospective computational scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/07589253f350c9b68b17dcf2d9189cba62c87d9c/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/SCOPE.md) discloses the prior analytic predictions. The finite-tree argument, modular minor calculation and prefix checks are exploratory additions after the initial run. They were not preregistered.

Run from this directory with Python and NumPy. Exact tested source copies are included. Each script checks original Git blob identities before importing.

    OPENBLAS_NUM_THREADS=1 python paired.py
    OPENBLAS_NUM_THREADS=1 python verify.py

The first script uses [#356 sources](https://github.com/proteinfoldingengine/WetLabEngine/tree/0cec2efc567246b7d8b9d0bf575713e4757f7473/ResearchHistory/UQCF-GEM/research/physical-bridge/pointer_rank_guard). The second also uses [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/predictive_consumer.py). Original operations executed include the weak branch, Kraus stack, sharp face and carrier projections. The paired test, routing, new G and reflection are harness constructions. The selected pointer instrument is the mathematical realization in #338. No archived caller for the new coupling is claimed.

- Main audit, NumPy 2.3.5. The repeated run reproduced result.json exactly on this host. 117 configurations, 1,170 opening rays, 936 deliberately quiet rays including repeated controls, 3,510 nontrivial phase responses, 117 quiet-span comparisons, 117 restricted algebra nullities, 256 simplex/phase quadrature nodes. Maximum residual 7.11 × 10⁻¹⁵. Numerical tolerances are diagnostic. The counts are tests, not physical frequencies.
- The supplemental verifier uses Gaussian integers reduced modulo 101 with i mapped to 10. For unnormalized q it uses 6qq†−||q||²I. The quiet columns have a nonzero order-26 minor. The equations y × M(φ ⊗ y) = 0 for a single 3-by-27 carrier Kraus matrix have a nonzero order-69 minor, leaving at most 12 complex coefficients. The nine pointer functionals acting identically on the carrier and three arbitrary image coordinates on g attain that bound. Free-target quiet vectors give rank 27. This verifies the lower bounds through finite witnesses independently of numerical rank tolerance. The prefix diagnostics found 45 nonscalar writer effects, nine scalar cases and 162 nonscalar carrier effects. Maximum gap error 2.64 × 10⁻¹⁶.
- No external scientific review, GitHub workflow certification, merge, numbered-stage closure or physical prediction is claimed. No change to the authoritative research branch.

**Next falsifiable question.** Is there a previously specified coherent operation on the same record and carrier that mixes the exchanged products a and f, or otherwise realizes a nonidentity contraction on g, while excluding the idle realization? A positive candidate must justify the target and the physical delivery of the measured register. It must survive both the blind placement and the intact-writer controls. Absent that evidence the freely chosen coupling is exactly where this construction imports the next interaction.
