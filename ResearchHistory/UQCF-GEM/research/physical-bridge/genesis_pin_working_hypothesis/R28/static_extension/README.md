# Can any consistent static quantum structure force change?

F16/Q02-R28-STATIC-EXTENSION · 27 December 2026 Phoenix · working §5.10.13 · unnumbered companion to [195]

**No for change of the whole under preservation alone. Yes for differences between records inside one fixed whole.** A third, separate question is whether a structure supplies a continuous family of candidate transformations. For finite ordered lists of density operators with the covariance and orbit requirements below, that question has an exact answer in terms of noncommutation.

## 1. Precise scope of the obstruction

Let S be a nonempty class of complete configurations satisfying a static theory T. A configuration can contain states, observables, correlations, constraints, a geometry, an order, actual records, and even a whole internally indexed history. The static vocabulary describes one such object. It has no condition connecting different **actual instances of that whole** to a prescribed transformation or selecting a traversal of its internal labels. Compare like carriers. Identity is a globally information-preserving map.

**Constant extension.** Every X in S extends to a model in which nothing about X changes. Take any nonempty diagram of comparison labels, put the same X at every label, and use identity on every comparison arrow. Restrictions to subsystems, if present, agree. Composition, inverses when required, and tensor products of identities are identities. The assignment is covariant under a common coordinate change and continuous for any topology on the labels. On quantum operators the channel A↦A fixes every state and every correlation, including under tensoring with identity on any existing reference. This proof needs no time variable, finite dimension, preferred receiver, operation actually applied, or auxiliary physical system. A one-label model suffices if no comparisons are made.

Forgetting this extra comparison bookkeeping recovers the original X exactly. The set of underlying models is therefore unchanged. Any additional fact in the static vocabulary that leaves at least one model also leaves at least one constant extension. No consistent refinement of a single configuration alone can force globally nonconstant realization under these conditions. This generalizes the [§5.10.12 example](https://github.com/proteinfoldingengine/WetLabEngine/blob/da3ae6efb70cb1aa28b10bfc8e91bc7dc30b25b2/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#51012-can-equal-spectral-profiles-and-unequal-relations-exclude-stasis) and [its reviewed identity argument](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8132967919). It is a logical scope result, independent of a particular quantum example.

**What would defeat the extension?** Let H be the allowed assignments after all further constraints are interpreted, including any permitted auxiliary choices. Fix what physical sameness means, denoted by ≈. Stasis is excluded exactly if H is nonempty and there is no h in H with h(u)≈h(v) for all comparison labels u,v. For a pair of endpoints this asks whether the admissible relation avoids every pair of physically equivalent endpoints. For a whole history check constancy at all labels, since a return can have equal endpoints. Quantify over every admissible choice of arrows and auxiliary data. Ruling out the identity operator alone is insufficient. A nontrivial phase or a unitary in the stabilizer can leave the configuration fixed. Nonconstant endpoints in a chosen coordinate system can also describe the same physical situation.

A rule can be written as a static equation on a history space and already forbid constant **internal** histories. The object held fixed in the preceding proof would then be the entire history. Treating a particular internal history as the actual comparison, or supplying physical law or boundary data that demand its realization, changes the premises of the whole-object question. Even a valid exclusion of all constant histories need not select a first event, direction or time.

## 2. Stronger diagnostic theorem for finite quantum data

For this separate theorem let X=(A₁,…,Aₘ) be an ordered finite list of density matrices on one finite-dimensional complex space. Use fixed coordinates to compare the entries. Let O be its simultaneous unitary orbit. Consider deterministic maps f_t from O into O for t in a real interval containing zero, with f₀ the identity, each output continuous in t and

**f_t(V X V*) = V f_t(X) V*** for every unitary V, with conjugation applied entrywise.

Here t indexes mathematical possibilities. No such family or clock is assumed physically available. Ordered slots are supplied, so this is not a classification for arbitrary unlabeled sets.

**Claim.** A family with f_t(X) different from X for some parameter exists if and only if some pair of entries fails to commute. In the positive case a one-parameter group can be chosen, even respecting complex conjugation. In both cases the constant identity family remains admissible.

**Commuting case.** Choose a common diagonal basis. Every diagonal phase unitary fixes X, so covariance requires it to fix every output. All output entries are therefore diagonal in that basis. Each diagonal position of the i-th entry takes values in the finite spectrum of A_i, since the whole tuple is conjugated by a common unitary. Continuity on a connected interval fixes that position to its original value. This proof includes repeated eigenvalues. In particular a single density matrix cannot move by such a rule. Disconnected choices evade the argument. On a qubit, ρ↦I−ρ is covariant and isospectral and moves a nonmaximally mixed state, but no continuous family of the specified kind connects it to identity on that orbit.

**Noncommuting case.** Fix two slots A,B with K=AB−BA≠0. The candidate rule computes K from each input and conjugates the whole tuple by U_t=exp(tK). K is anti-Hermitian. As commutators and the real exponential series commute with simultaneous unitary and antiunitary changes of coordinates, this rule is covariant. The commutator recomputed after a step is U_t K U_t*=K, so f_s∘f_t=f_(s+t). The derivative of the A entry at zero is [K,A]. Cyclicity gives

**Tr(B[K,A]) = Tr((AB−BA)K) = Tr(K²) = −Tr(K* K) < 0.**

Thus the path really moves A in the original coordinates. B in this derivative is held at its initial value. When both entries move together, Tr(A_t B_t)=Tr(AB). Likewise all simultaneous unitary invariants are constant. If common conjugations are treated as mere changes of basis, this entire path represents one physical equivalence class. There is no inference that t is physical time, the slots must be selected, a particular parameter is required, or the candidate is an actual law. The identity family passes every requirement, including composition. For each fixed input the constructed common conjugation is reversible. We do not assert that a single state-independent physical channel implements this input-dependent rule across different preparations.

## 3. Apparent counterexamples

**Existing five rays.** In [350–352] the multisets of squared overlaps with the other rays identify h and y individually. Their squared overlap is 1/2. The reflection R=I−2P_h uses a ray picked out by those data. It is unitary, fixes P_h and has ⟨y,Ry⟩=1−2W_hy=0. Thus an intrinsically describable candidate takes y to an orthogonal direction, the largest possible fixed-frame pure-state trace distance. Simultaneous conjugation preserves every internal overlap. The reflection is a possible construction. Nothing in the data requires its execution.

**Internal records.** Supply a two-register division for this control only. In the pure state √(2/3)|00⟩+√(1/3)|11⟩ the distinct eigenvalues of the first marginal identify two projectors. The normalized conditional states on the other register are orthogonal. They cannot be equal, although the whole is unchanged under identity and under the nonidentity unitary Z⊗Z. There is no inference of a transition from one record to the other. This is a correlation example, not a clock mechanism. An interpretation based on internal clock correlations is a legitimate different target.

**Context.** [Page and Wootters (1983)](https://doi.org/10.1103/PhysRevD.27.2885) discuss evolution relative to clock readings within a stationary description. [Connes and Rovelli (1994)](https://arxiv.org/abs/gr-qc/9406019) propose identifying a state-related algebraic flow with physical time. A flow on observables need not move the state. Neither source is used to prove the claims here. We make no priority claim and infer no need for an external clock or for a specific new force.

## 4. Exact checks and limits

[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/0113aa62ca1135887f41a546c83fa265c3b6a38c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/static_extension/SCOPE.md) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8133185925) · [first freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/89c378b83bbd24ab773f6aca11bb48e9742dd0e8) · [second freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/f00ad43f84c73a3075f88b877e9f3832241ab947). Hand expectations were disclosed before the runs. The mathematical arguments above establish the general results. The finite checks test examples and their boundaries.

[The Bloch construction](bloch.py) uses integer vectors. [A separate verifier](matrices.py) rebuilds the projectors and conjugations with exact complex matrices. The [records](records.psv) cover all 36 ordered pairs of the six signed Pauli axes at parameter π/2. Each row lists both initial labels, the movement flag and both final labels, separated by pipes. The chosen rule fixes the 12 commuting pairs and moves the other 24. Identity fixes all 36. Checks include composition with a recomputed commutator, conjugation and basis covariance, a repeated-spectrum stabilizer in dimension three, phase and conditional-record controls and seven rejecting record mutations. No observed frequency estimates a physical probability.

Run with assertions enabled from this directory. We used Python 3.12.16 and SymPy 1.14.0.

```sh
python -I bloch.py --emit > reproduced.psv
cmp records.psv reproduced.psv
python -I bloch.py
python -I matrices.py
```

Two isolated runs matched the 504-byte records (SHA-256 bdd79d2e492fe847822a59cdd9ef7878d49d0419e5bda674698acdbbcb4bd733) and [501-byte replay](REPLAY.txt) (SHA-256 86e23bdbfd7230ef130059ed92a93fb121bd90c2798cb3ee5a961bd671f213b3). No failed verification. No adoption, physical initiation or numbered-stage closure is claimed.
