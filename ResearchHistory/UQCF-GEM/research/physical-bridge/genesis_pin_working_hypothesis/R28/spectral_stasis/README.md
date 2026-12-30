# Equal spectral profiles can hide a compulsory difference in an unchanged system

F16/Q02-R28-SPECTRAL-STASIS · 27 December 2026 Phoenix · working §5.10.12, unnumbered companion to [195]

**Stasis remains possible.** With exactly two profiles on this five-ray table, some two rays with the same profile must differ in squared overlap with a third by **at least 2/9**. This is sharp. A profile alone misses at least **1/9** in worst absolute prediction error even with the identity of the third ray supplied. The identity channel preserves the entire configuration, including the discrepancy.

## 1. Objects, supplied facts and quantifiers

Take any finite complex realization of [350–352] with unit representatives ψ_i, pure projectors P_i, and W_ij=Tr(P_i P_j). W has diagonal one and the following upper triangle.

| Pair | ha | hy | ay | bz | hb, hz, ab, az, yb, yz |
| --- | --- | --- | --- | --- | --- |
| Squared overlap | 4/5 | 1/2 | 2/5 | 1/9 | 1/3 |

Use any one common weighting w_i>0, Σw_i=1 and F=Σw_i P_i on the occupied span. Write E_λ for the whole spectral projector at a distinct eigenvalue λ. Two labels i∼j have the same complete profile when Tr(P_i E_λ)=Tr(P_j E_λ) for every λ. This does not entail equality of the states. The result on stasis applies whenever a tie and a differing relationship coexist. The quantitative minima below are specifically over realizations and positive weights with **exactly two** distinct profiles.

The [reviewed example](https://github.com/proteinfoldingengine/WetLabEngine/blob/1e2fcdf6fd8afb86505a6d6d970359fcebabe8ce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#51011-can-two-profiles-occur-with-every-triple-independent) with classes {h,a} and {y,b,z} has every triple independent. Its [existence proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/1e2fcdf6fd8afb86505a6d6d970359fcebabe8ce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/two_profiles_independent_triples/README.md) and [signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8131969845) supply a simultaneous witness. We use no assumption of physically realized measurement, transformation, clock, environment or choice of receiver.

## 2. A direct countermodel to compulsory initiation

For tied i,j write Δ=P_i−P_j. Then Tr(Δ f(F))=0 for every real function on the spectrum, by summing the block probabilities. If W_ik≠W_jk then Tr(Δ P_k)≠0, so P_k cannot be a function of F. The collective profile and the third-ray relation answer different questions about the same configuration. Nothing requires a relationship to be reconstructed from this particular summary.

In the witness W_hy−W_ay=1/10. More strongly, W_yz−W_bz=1/3−1/9=2/9 even though y∼b. Leave all rays, weights and relationships unchanged. The identity map X↦X preserves every operator and, tensored with identity on any preexisting reference, every joint state and correlation. In particular F, every E_λ, every profile, all phases of inner-product cycles and every W_ik are unchanged. The unequal overlaps persist. The change of every comparison between copies of the configuration is exactly zero. This works without introducing a second physical state or a time parameter. If comparison labels are used, the constant assignment satisfies the same facts at each label.

More generally, any consistent collection of single-configuration constraints remains satisfied by that same configuration. Adding only preservation of global information cannot eliminate the diagonal pair (X,X) if preservation admits identity. A new fact that actually fails on the diagonal would have to follow independently. Postulating a transition, mandatory readout, or identification of physically distinct alternatives would go beyond the present inputs.

## 3. Sharp relational difference and reconstruction error

For each pair set d_ij=max over k distinct from i,j of |W_ik−W_jk|. For a partition Π into profile classes let G(Π) be the largest d_ij over distinct tied labels. Maximizing over third labels is a way to state a finite inequality. It prescribes no optimization by the system.

| Pair | ha | hy | hb | hz | ay | ab | az | yb | yz | bz |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 90 d_ij | 9 | 36 | 42 | 42 | 27 | 42 | 42 | 20 | 20 | 0 |

Among h,y,b at least two share a profile. Their three possible costs are 36,42,20 in units of 1/90, so G≥20/90=2/9. Every edge between {h,a} and {y,b,z} costs strictly more than 20/90. To reach the floor each must cross the partition. This forces exactly that split, up to swapping names of the two classes. Within it the four costs are 9,20,20,0 in the same units. The reviewed example realizes this split, so the bound is attained even with no dependent triple. Other splits cost at least 27/90=3/10. This argument considers all abstract partitions for a lower bound and needs realizability only for equality.

Fix the realization. Let a rule g receive just the profile μ_i and the specified third label k, and allow arbitrary calibration for this instance. Ask for the smallest possible maximum of |g(μ_i,k)−W_ik| over ordered i≠k. For a fixed class and k, the allowed targets are the entries W_ik for labels i in that class other than k. Ignore empty lists. One value must serve the entire list. Its worst error is at least half the range, with equality at the midpoint. Maximizing these ranges gives exactly G. Hence the best worst error is G/2, with sharp minimum 1/9 across two-profile realizations. For k=z and class {y,b,z} the two eligible targets are 1/3 and 1/9, with midpoint 2/9. The h,a comparison at k=y alone has smaller error 1/20. If the source label or the full state is also given, this prediction restriction no longer applies.

## 4. What would be forced if a tied pair were actually identified?

A tie i∼j is equivalent to the existence of some unitary U commuting with F and taking P_i to P_j. In each block E_λ the projections of ψ_i and ψ_j have equal norms. A unitary within that block carries one vector to the other, with a free choice on zero components. Take the direct sum. Conversely a commuting unitary preserves every whole-block probability. This is a possible mapping, with no requirement that it occur.

For a tied pair with a third witness k set p=W_ik and q=W_jk. If a common unitary U carries P_i to P_j, overlap preservation forces Tr(P_j U P_k U*)=p. Leaving P_k fixed would instead give q. The pure-state trace distance D(P,Q)=√(1−Tr(PQ)) therefore obeys

**D(P_k,U P_k U*) ≥ |√(p(1−q))−√(q(1−p))| ≥ |p−q|.**

Indeed, decompose the original and moved k vectors along ψ_j and its orthogonal complement. Their inner product has modulus at most √(pq)+√((1−p)(1−q)) by Cauchy–Schwarz. Squaring gives the first inequality. Multiplying the middle expression by √(p(1−q))+√(q(1−p))≤1 gives |p−q|.

For the minimizing split take i=y,j=b,k=z. Then p=1/3, q=1/9 and the squared lower bound is 2/27. Every other split has a tied pair and third witness with |p−q|≥3/10>√(2/27). Thus for **every** two-profile realization there **exist** distinct i∼j and a third k such that **every** unitary taking that i to that j moves k by trace distance at least √(2/27), about 0.272. Such unitaries exist even with the restriction [U,F]=0. We claim no sharp minimum for actual displacement. This is a comparison in the original Hilbert space. Under common motion all internal overlaps are still preserved. It supplies neither a physically fixed reference nor a detectable internal record of motion. Identity does not send i to j and has zero displacement.

## 5. Controls and reproducibility

A repeated-block control uses the three unit Bloch vectors (1,0,0), (3/5,√15/5,−1/5), (0,0,1) and their antipodes with equal weights. The average is I/2. All profiles agree and every operator commutes with F, yet the first three squared overlaps are 4/5, 1/2, 2/5. This separate example prevents an erroneous inference that a distinguishing projector must fail to commute with F. It is not an additional realization of the five-ray table. Neither choosing an eigenbasis within a repeated block nor assigning F the role of Hamiltonian is warranted.

The [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/abd18835cfc17d02dde81f9233204fb7362c18de/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/spectral_stasis/SCOPE.md) and [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8132787733) preceded the new scientific checks. [Frozen sources](https://github.com/proteinfoldingengine/WetLabEngine/commit/11ea445b1798a3626678a67dae6af78981e091ce) use standard-library Python with assertions enabled. [Generation](generate.py) uses exact fractions and class midpoints. [Separate verification](dual.py) reconstructs the comparison universe from incident integer weights in ninetieths and checks which edges must cross a two-coloring. It checks the angular lower bound by signed integer comparisons before squaring. Each of ten pairs can tie in seven of the fifteen nonempty unlabeled bipartitions and has three third labels, giving 210 records. [Records](records.psv) are pipe-delimited mask, i, j, k, numerator, denominator. Mask order h,a,y,b,z with h fixed to 0. Zero gaps are included. Negative controls cover missing, duplicate, substituted, wrong or malformed comparisons, transposition versus the identity and an impossible fixed-z identification.

Run from this directory with Python 3.12.16 or compatible Python 3.

```sh
python -I generate.py --emit > reproduced.psv
cmp records.psv reproduced.psv
python -I generate.py
python -I dual.py
```

Both runs matched the 3,430-byte records (SHA-256 73d5e32375308cc695e4e33d24a3912f5c8a74286c14575be3f8d6a26db64cb2) and the [464-byte transcript](REPLAY.txt) (SHA-256 a95f946c8ba83e6966dfcca69f1bce3ec16ac79e83841632308cc6d7aa470128). No failed run of the new verifiers. The identity theorem and unitary argument are analytical. The finite tests check the table and controls. At parent 1e2fcdf6fd8afb86505a6d6d970359fcebabe8ce we also matched the prior proof files and reproduced the [§5.10.11 replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/1e2fcdf6fd8afb86505a6d6d970359fcebabe8ce/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/two_profiles_independent_triples/REPLAY.txt) twice with Python 3.12.16 and SymPy 1.14.0, SHA-256 2f8616cbab278dfe472ceec754604447dba0df39ec728992a8cdbc538ea8d9cd. The rejected pilot from that prior study is not used. No new numbered reference, stage closure or adoption.
