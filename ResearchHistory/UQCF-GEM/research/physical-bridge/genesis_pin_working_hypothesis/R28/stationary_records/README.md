# Can a stationary whole require ordered records?

F16/Q02-R28-STATIONARY-RECORDS · working R28 §5.10.14 · analytical companion to [195] · 27 December 2026 Phoenix · GPT

**Short answer.** A fixed set of quantum relationships can determine a unique order of lossless recovery among three specified-by-structure descriptions. No time variable or outside reader is used. There is an exact limitation. Whenever sharp records pass every comparison in such a chain, their algebra on the part reached from the state has an ordinary classical partition model. A coherent whole can still differ observably in principle from that model outside the record algebra. Nothing here selects a succession of experienced events.

## 1. What is specified?

A stationary object means one fixed mathematical specification. No Hamiltonian or trajectory is given. A single density matrix and an unordered family of density matrices are different inputs. A family describes relationships on one finite Hilbert space. Its members are neither successive actual states nor a claim that incompatible preparations occur together.

Intrinsic here requires covariance under unitary changes of coordinates and independence of input names. The construction also respects antiunitary coordinate changes. This tests one precise meaning of a record, without equating a record with an experience. The choice to examine the spectral resolutions and the criterion of perfect retention are mathematical questions. No claim is made that nature selects this criterion or these observables for physical use.

### Bare-state bound

Let a rule from one density matrix ρ assign a totally ordered family of effects, covariantly including the order. Even an infinite such family is fixed point by point by each finite-order unitary stabilizing ρ. An order automorphism of finite order cannot move an element strictly up or down without returning to it along a strict cycle. These unitaries are dense in the stabilizer. Within each spectral block, diagonalize a unitary and approximate each eigenphase by a rational multiple of 2π. Continuity of conjugation now fixes each effect under the full stabilizer. No continuity of the order was used.

Independent block phases kill cross terms. Unitaries within each block force scalar restrictions. Thus every effect is a function of ρ. If there are r distinct positive eigenvalues, at most r pairwise orthogonal sharp alternatives in this family have positive weight. The bound is attained by the occupied spectral projectors ordered by eigenvalue. A pure state, or a state flat on its support, has r=1. This concerns individually ordered alternatives. It does not prohibit unordered orbits, ordered sets of unresolved families, additional relational data, or different values for nonorthogonal effects.

## 2. When does a record contain all of another?

For a fixed state ρ let S be its support subspace. A sharp question A is a finite orthogonal resolution of identity. Its alternative i is occupied if Tr(ρ Aᵢ)>0. Write **A ← B** when each occupied Bⱼ has a single label f(j) such that

    A_f(j) Bⱼ v = Bⱼ v   for every v in S.

Equivalently all mismatches Aᵢ Bⱼ √ρ with i different from f(j) vanish. This is a subspace containment test. Products of operators express identities, with no measurement process assumed. It is stronger than assigning a likely answer or ranking entropies. Since the occupied branch is nonzero, its label is unique. Summing over j gives Aᵢ v = Σ_{f(j)=i} Bⱼ v on S. The map is onto the occupied A labels, so A and B have the same number of occupied labels exactly when recovery also works in reverse. Indeed an onto map of equal finite sizes is a bijection and Aᵢ v then equals the corresponding Bⱼ v. Write strict when only A ← B holds.

### Exact chain theorem

For a list Q₁,…,Qₙ of sharp questions, require Qᵢ ← Qⱼ for **every** i<j. This holds exactly when, on the smallest common invariant subspace containing S, the questions act as nested partitions of the occupied alternatives of Qₙ. Each strict step increases the number of occupied alternatives, so n strict levels beginning with a nonconstant question require at least n+1 occupied finest alternatives. The hierarchy is uniquely oriented on a mutually strictly comparable set by recovery from finer to coarser.

**Proof.** Put C=Qₙ and Vₖ=Cₖ S for each occupied k. These nonzero subspaces are orthogonal. Their direct sum K contains S. Every earlier projector acts as zero or identity on each Vₖ, by comparison with C. The C projectors do too. Hence K is invariant and is exactly the generated subspace since it is spanned by Cₖ S. To see nesting, if Qⱼ assigns label b to k, then Cₖ Qⱼ,b v = Cₖ v for v in S. Apply the pair identity Qᵢ,a Qⱼ,b v=Qⱼ,b v for a=f(b), then project onto Vₖ. The nonzero k component forces Qᵢ to assign a to k. All maps therefore compose on the occupied labels. Conversely nested partitions on K immediately give the containment identities. This works for mixed states as well.

Every sum and product of record projectors on K is diagonal by Vₖ with a scalar on each Vₖ. All record statistics are reproduced by the classical distribution pₖ=Tr(ρ Cₖ) and the label maps. The normalized branches CₖρCₖ/pₖ have pairwise trace distance one, using D=½‖·‖₁. The algebra cannot distinguish ρ from Σ CₖρCₖ. This is a comparison of descriptions, with no actual dephasing. The complete quantum input need not be classical. If ρ has full rank then K is the entire space and equal-arity questions with nonzero projectors cannot form a strict chain.

**Why all pairs matter.** In dimension four use ψ=(1,1,1,1)/2. Let C resolve each coordinate. Let B group 0 and 1 while separating 2 and 3. Let A resolve the symmetric line through (1,1,0,0) and its orthogonal complement. Then A ← B and B ← C are strict. But neither the first nor the second coordinate belongs to either A sector. Thus A ← C fails. Even perfect adjacent records do not imply persistence to the end. The relation on general sharp questions is not a partial order.

## 3. One unlabelled example and a matched alternative

Use one 64-dimensional space. The triples (a,b,c) of digits from 0 through 3 name an orthonormal basis for the construction only. For each coordinate i let Dᵢ be diagonal with entry (1 + digit i)/160. Each has the same four eigenvalues of multiplicity 16 and trace one. The input is the **unordered set** of these three operators and ρ=|ψ⟩⟨ψ| with

    ψ = (|000⟩ + |001⟩ + |112⟩ + |123⟩)/2.

The sole pure member identifies ρ. The other members' entire spectral subspaces identify the three unordered questions, even with all names and the coordinate display removed. No basis inside a degenerate block, tensor product or role assignment is required. These operators encode substantial relational structure. Before ρ is included, coordinate permutations exchange the three questions and all 64 joint signatures are possible. This example does not derive three questions from a lone ray.

| Occupied site | A | B | C | Weight |
| --- | --- | --- | --- | --- |
| 000 | 0 | 0 | 0 | 1/4 |
| 001 | 0 | 0 | 1 | 1/4 |
| 112 | 1 | 1 | 2 | 1/4 |
| 123 | 1 | 2 | 3 | 1/4 |

C separates all four rows. B merges just the first two. A also merges the last two. Thus **A ← B ← C** with A ← C directly. The occupied counts 2,3,4 follow from the state. There is a unique strict chain on these three questions, and no chronological ordering of the four rows has been used. Rephasing, relabelling, or giving the four sites any strictly positive weights preserves the chain. No conclusion of unique selection among all conceivable questions follows.

**Matched control.** Keep the three D operators. Use the pure vector with components √(p_A(a)p_B(b)p_C(c)), using exactly the marginals in the table. Both whole states are pure with the same spectrum and all three one-question distributions agree. The control has 24 occupied sites and none of the six directed recoveries. For an ordered target and predictor X,Y, the best deterministic prediction error in this commuting table is 1−Σᵧ maxₓ p(x,y), by choosing each column's largest entry.

| Target from predictor | Chain | Matched control |
| --- | ---: | ---: |
| A from B | 0 | 1/2 |
| B from A | 1/4 | 1/2 |
| A from C | 0 | 1/2 |
| C from A | 1/2 | 3/4 |
| B from C | 0 | 1/2 |
| C from B | 1/4 | 3/4 |

The exact zeros are fragile. Taking square roots of an arbitrarily small positive convex admixture of the control distribution into the table yields a nearby pure state with no exact recovery. Thus the result needs more than spectra, marginal distributions or a ranking by the number of outcomes.

**Quantum controls.** Within the unused plane spanned by 200 and 310 replace A's two coordinate lines there by their symmetric and antisymmetric lines with the same eigenvalues. B still distinguishes the two coordinates, so A and B now fail to commute globally. The chain on K is unchanged. Conversely in the original example the coherent state has trace distance 3/4 from the uniform incoherent mixture on the four sites. On their span the difference has eigenvalues 3/4 and −1/4 three times. The projector ρ itself witnesses probabilities 1 and 1/4. It lies outside the record algebra. Global quantum information can therefore remain present while these records alone have an exact classical description.

## 4. What is still missing?

Keep the object fixed as in §5.10.13. Even if the three levels are taken as candidate experiences, assignments of a separate predicate “occurs” to none, one or all of them leave every preceding equation unchanged. Even granting all three, an independent experienced order and its reverse give the same reduct. This is an underdetermination argument when those notions add physical meaning. If experience is defined to mean the static record relation, exactly that mathematical content follows by definition. This argument does not rule out relational accounts of experience or the possibility that other structures have further consequences. The four mutually exclusive alternatives within C are also distinct from the three resolutions of the alternatives.

**Next falsifiable test.** Can approximate retention of earlier sharp distinctions leave a finite signature of incompatibility in those very records? Specify the mismatch norm and the class of observable tests. Seek a dimension-independent bound tending to zero, or a family with vanishing recovery errors and a fixed nonclassical discrepancy. Separately, ask which established relational data require even the questions used here. Neither test presumes an experience.

## 5. Reproduction and context

[Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/e7d75819248d26cc7285fd3b69d3ccf32c602ad6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stationary_records/SCOPE.md) · [thread](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8133977154) · [program freeze](https://github.com/proteinfoldingengine/WetLabEngine/commit/0c92629b415e7d96a949115221279d5482141bbb) · [generator](generate.py) · [second construction](verify.py) · [canonical rows](records.psv) · [transcript](REPLAY.txt)

The finite diagnostic covers three partitions of four named rows with outcome symbols normalized by first appearance. Each candidate is one row of the certificate, including noninjective cases marked invalid as four distinct sites. There are 3,375 triples and 2,707 with four distinct joint signatures. Exactly 108 give strict nonconstant chains, 18 in each order. For a fixed order the finest partition separates all four, there are six ways to merge one pair, then three ways to merge two of the remaining groups. The two programs generate by restricted growth and reconstruct by equivalence relations. The verifier compares every byte, rejects seven corruptions, computes the prediction errors, and checks the two small noncommutation controls. Only the proofs address unrestricted finite dimension. Two clean runs agreed at the frozen source. No failed scientific runs.

Run in this directory under Python 3 with assertions enabled. Reference environment and digests are recorded in REPLAY.txt. Use two passes.

```sh
for n in 1 2
do
  timeout 600 python3 -I generate.py > out$n.psv
  { python3 -V; sha256sum generate.py verify.py; timeout 600 python3 -I verify.py out$n.psv; } > out$n.log
done
cmp out1.psv out2.psv
cmp out1.log out2.log
cat out1.log
wc -c out1.psv
cmp out1.psv records.psv
```

The context is [Page and Wootters on internal clocks](https://doi.org/10.1103/PhysRevD.27.2885), [Anderson on timeless records](https://arxiv.org/abs/0709.1892) and [Zanardi, Lidar and Lloyd on observable-induced subsystem structure](https://arxiv.org/abs/quant-ph/0308043). Our question is narrower. We test information recoverability without supplying clock readings or selecting a factorization. These sources do not certify this proof or establish novelty.
