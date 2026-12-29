# What survives when the records need never have been blank?

Working R28 §5.10.14.7 · F16/Q02-R28-WITHOUT-BLANK · analytical companion [195] · 28 December 2026 Phoenix

**The present state identifies the same group in two ways. It does not require that group to have originated the answers.** In the exact family of [§5.10.14.6](../common_origin/README.md), remove any one member of A and the remaining outside carriers together have zero information about the two answers. Yet any one A site, chosen arbitrarily, can account for the correlations from the same fully specified input with two independent fair records. A different account can put the answers in B. If no earlier condition is imposed, the unchanged state itself suffices.

The first part is entirely static. The remaining parts test competing interpretations by constructing alternatives. No proposed operation is declared to have happened. The conclusions concern finite-dimensional states with a supplied list of elementary qubits. Neither the physical carrier split nor a history is derived.

## 1. Recover the group without an origin model

Keep the exact earlier family. For even n ≥ 2 let A and B be disjoint sets of n qubits and R,T two further qubits, so N = 2n + 2. Subscripts on Pauli matrices denote products over the labelled sites. In the following formulas concatenated set labels mean union.

    τ = (I + X_A Z_R)(I + Z_A Z_T)(I + Z_B) / 2^N.

The names describe the construction. The following two tests need only the state and the elementary sites. Neither takes the two targets, a source group, axes, time, an initial state or an interaction as input.

### First test · Which other sites preserve all the information?

Let H be von Neumann entropy in bits and I(J:S) = H(J) + H(S) − H(JS). For each site J, ask which groups S in the complement have as much mutual information with it as the full complement. For a group of targets the question is the same. The least such S, when it exists, is sufficient and is contained in every sufficient group.

Write G = {AR, AT, B}. Let k(U) count members of G contained in U. The three generators commute for even n. Their nontrivial products have support exactly the union of their factors' supports since the X and Z on A multiply to a Pauli Y up to phase. Only products supported entirely in U survive partial trace. Thus the marginal is flat on rank 2^(|U|−k(U)) and H(U) = |U|−k(U).

For the remaining sites L outside JS, substitution into the entropy definition gives

    I(J:SL) − I(J:S) = I(J:L | S)
                      = 3 − k(JS) − k(SL) + k(S)
                      = number of members of G meeting both J and L.

Each support contributes zero or one. Equality to zero requires including every other site from every support touching J. The least sufficient set M(J) is their union with J removed. For all singletons this gives

| Site | Least set preserving all its mutual information |
| --- | --- |
| R | A |
| T | A |
| i in A | all of A except i, together with R,T |
| i in B | all of B except i |

**R and T alone have exactly the same set.** This comparison ranges over every unordered pair of singletons, using each singleton’s entire complement in its own test. M(RT) = A as well. Every target pair here has some least information-preserving set. What selects RT is equality of two singleton sets, a different criterion from the earlier blank test. Neither single target is ambiguous under this present-information criterion.

The two records are independent of one another with joint marginal I/4. For any S outside RT,

    I(RT:S) = 2 bits if A is contained in S, and 0 otherwise.

Indeed, missing one A site kills both terms involving R or T and their product. The joint marginal then factors as τ_S times I_RT/4, even if S includes every B site. The whole A contains two commuting parities X_A and Z_A that exactly match Z_R and Z_T. The best joint guessing probability is therefore 1 with A and 1/4 without any one member of A. For a single answer the corresponding probabilities are 1 and 1/2 when using its full pool. This is a statement about available information. No readout is required to occur.

### Second test · Which marginals first depart from complete randomness?

Scan every nonempty set U for a nonuniform state with all its proper marginals maximally mixed. The exact list is AR, AT and B. Only the first two overlap. Their intersection recovers A and their two one-site differences identify R,T without choosing an orientation. This test uses spectra alone. It makes no mention of blanks or inversion.

For a stability check use τ(t) = tτ + (1−t)I/2^N, 0 ≤ t ≤ 1. The same minimal sets persist for every t > 0. A ranking can also tolerate changes that make every marginal slightly nonuniform. With trace distance defined as half trace norm put

    β(U) = distance from τ(t)_U to I/2^|U| = t (1 − 2^(−k(U))),
    g(U) = β(U) − max over i in U of β(U minus i),    β(empty) = 0.

A site outside the union of contained supports can be dropped without cost. In any nonempty union of complete supports there is a site belonging to just one of them. Removing that site costs the least. Thus the gains are t/2 for the three individual supports, t/4 for unions of two, t/8 for the whole, and zero otherwise. The largest adjacent gap in the sorted gains is t/4, separating the three single supports. Every other gap is at most t/8. At zero signal there is no distinction.

A further change of global trace distance ε changes each β by at most ε by contraction, each gain by at most 2ε and any adjacent ordered gap by at most 4ε. For **ε < t/64** the largest gap remains unique and the same three sets stay above it. This is a sufficient stability radius for a descriptive ranking. It does not say exact conditional independence survives perturbations or that nature performs a maximization. We use the mutual-information equality at the original state only.

## 2. How much work was the blank doing?

Now compare candidate accounts. Fix target set J, allowed additional participants S disjoint from J, and U = SJ. Suppose one reversible unitary confined to U relates a proposed earlier description to τ with all other sites untouched. We first allow correlations in the earlier description. These are conditional tests of the previous model.

The minimum possible earlier entropy of the target block in any such inverse is exactly

    h_min(S,J) = max(0, |J| − k(U)) bits.

For necessity the U entropy is invariant and at most H(S) + H(J), with H(S) at most |S|. For attainability, if rank(τ_U) ≤ 2^|S|, rotate its support into S times a pure target vector. Otherwise rotate that support to the whole S space times a target subspace of dimension 2^(|J|−k(U)). Flatness on the support gives the claimed entropy. Correlations with spectators need not disappear in that construction.

For J = RT this yields the following exact costs.

| Additional sites available | Minimum earlier joint record entropy |
| --- | ---: |
| All A sites, possibly others | 0 bits |
| Missing at least one A site, with all B sites available | 1 bit |
| Missing at least one A site and at least one B site | 2 bits |

Consequently, **strictly less than one bit** of permitted joint record entropy would still force every A participant in this reversible model. One bit already permits an alternative avoiding all A. The endpoint supplies no such bound on earlier entropy. This boundary applies to the pair together. It is a model constraint, without a time scale or physical activation threshold.

For every pair J, a budget below one bit is the original k ≥ 2 test. The intersection of its feasible groups is A minus J, sufficient only for J = RT. At a budget of one bit, k ≥ 1 suffices in the unrestricted-correlation model. The disjoint choices D minus J and B minus J, with D = ART, both work. No site is required. For n = 2 and J = B the empty group already works. At two bits the empty group works for every pair.

### Independence does not rescue the earlier result

Impose that the proposed prior J be independent of its whole complement. The prior U marginal then factors. Since the final marginal is flat on a power-of-two rank, both initial factors must be flat on their supports and their ranks must be powers of two. Thus strictly below one bit now implies a pure target. Arbitrarily specifying a nonflat mixed spectrum would be a different and generally inconsistent requirement.

At **exactly one bit**, even this independent model has disjoint alternatives for every pair. The whole state factors between D and B. In D the normalized projector has rank 2^n on n+2 qubits. A unitary within D can expose n fair independent bits and two fixed zeros. B has rank 2^(n−1) on n qubits and can expose n−1 fair independent bits and one zero. From either block alone route one fair and one fixed bit onto the two sites of J by a permutation of wires within the chosen block together with J. This works also when J straddles the two blocks. The result is the same fixed independent two-site marginal I₂/2 times a pure zero in either account. Other prior sites may differ. The candidate participant groups outside J are disjoint.

For RT there is a concrete B-only explanation. Reversibly replace the last B bit by the parity of all B bits. It is now zero and the other B bits are independent fair bits. In this inverse swap R and T with one fair bit and that zero. In the proposed earlier description two B sites now hold the two answers, matched by the parities on the untouched A. Reversing the construction puts both answers into RT and leaves B independent of them. For n ≥ 4 one can swap with two fair bits instead. This is a different input from the one below.

## 3. Same whole input, many possible participants, no blank

A stronger challenge keeps even the complete earlier density matrix fixed. Consider

    ω = (I + X_A)(I + Z_A)(I + Z_B) / 2^N.

Here R and T are independent fair qubits, uncorrelated with everything else. For **any** i in A define the unitary controlled by their computational values r,t,

    U_i = sum over r,t of |r,t⟩⟨r,t|_RT times Z_i^r X_i^t.

Conjugation sends X_A to X_A Z_R, Z_A to Z_A Z_T and leaves Z_B fixed. Therefore U_i ω U_i† = τ for every i. Any single A site suffices in addition to the two records. No one site is needed. The same statement holds after adding the same fraction of uniform noise to the two states. The input and output are full density matrices on the listed carriers. We do not require equal action on a separately specified purification or on all possible inputs.

The operations preserve the values of R and T. The alternatives explain how the correlations could arise by making A agree with already present answers. They do not claim that any one A site sent two bits. The marginal on iRT is maximally mixed before and after, and the untouched complement also has the same marginal. The difference lies across that division. The B construction above additionally exhibits a possible earlier holder of the answers, under a different input.

**All candidate pairs, no protected outsider.** For any pair J and any proposed indispensable site i outside it, a reversal avoiding i can expose two independent fair qubits.

- If i belongs to A or B, undo U_k on any A site k different from i. This frees R,T.
- If i is R, undo only the controlled X from T onto an A site. This removes Z_T from the second generator while preserving the first. T is now independent and fair. Decode B parity to expose another independent fair site.
- If i is T, use the controlled Z from R instead, and use the same B decoder.

Permute the two exposed wires onto J without touching i. This works also for n = 2, and remains exact under uniform mixing, since the identity is invariant. Thus **no pair requires even one particular outsider** in the model with a fixed I/4 independent record marginal and an otherwise free earlier state. The full prior can vary in this all-pair argument. The common whole input demonstration above applies specifically to RT.

## 4. Limit on claims of origin

If the only evidence is the present state, an account that takes that state as given and assumes no event has all of its relationships. A universal claim of a necessary physical source would have to exclude that account by independently justified premises. Even if an establishment of correlations is granted, the examples above remove every obligatory additional participant. They preserve global quantum information through reversible operations. This does not forbid causal inference with richer evidence or independently supported restrictions.

The strongest inference here without a blank is that the same present group is recovered by two static criteria. The identification survives a range of changes to the state when using the spectral ranking. The inference to an actual physical origin fails. No assertion of a universal impossibility for theories with added laws, of empirical occurrence, of priority or of adoption.

**Reproduction.** [Prospective scope](SCOPE.md) · [Exact check](verify.py) · [Replay](REPLAY.txt). Run python3 -B verify.py with SymPy 1.14.0. Two fresh runs reproduced the same bytes. For n = 2,4 the script checks 1,086 nonempty subsets, 17,072 single or paired target/group assignments, all six single-site alternatives from a fixed prior at the respective sizes, the B inverses, and 420 pair/omitted-site constructions. It compares a generator expansion with a direct sparse state and, at n = 2, dense matrices and all partial traces. The spectral diagnostic uses signal fractions 0, 1/2 and 1. The sharp entropy cost, general n and perturbation statements are analytical.

**Context.** The present information test uses the equality case of [strong subadditivity](https://arxiv.org/abs/quant-ph/0304007). The rank calculation uses [stabilizer methods](https://arxiv.org/abs/quant-ph/0406168). [Purification under unitary control](https://arxiv.org/abs/1403.8143) gives background on available subspaces. [Observable-induced tensor structure](https://arxiv.org/abs/quant-ph/0308043) describes why a supplied carrier split matters. The application here is a comparison on a single fixed family.
