# Can several ambiguous records single out one common source?

Working R28 §5.10.14.6 · F16/Q02-R28-COMMON-ORIGIN · analytical companion [195] · 28 December 2026 Phoenix

**A conditional yes for a common group and a limit on what that means.** In one family we can recover a distinguished pair of records and a group that suffices and is contained in every sufficient group for that pair. Counting the fewest participants leaves many ties. An actual writer, an event and physical time remain undetermined.

We take a finite quantum state and its elementary carriers as given. We compare relationships already in that state. No physical optimization, selected coupling or history is imposed. The questions we ask of the state are explicit. The first uses available dimension. The second demands answers the group can still read. These are different tests. Neither test identifies an unrestricted physical cause.

## 1. What is necessary in every explanation?

For a nonempty set J of candidate records and any disjoint group S, including the empty group, put U = S ∪ J. Let b(S,J) be the sum of the largest dim(S) eigenvalues of the current marginal on U. This number comes from present relationships alone. For qubits b = 1 says the occupied subspace uses at most a fraction 2^(−|J|) of the available dimension on U.

The [preceding result](../origin_relations/README.md) gives a conditional interpretation. Suppose J began pure and independent of everything else, the rest of the earlier state is unrestricted, and one unitary on U with no auxiliary systems acted while spectators stayed untouched. Then b = 1 exactly when such a common explanation fits. Indeed the initial local support has dimension at most dim(S). Conversely a single inverse can rotate the full occupied support into S times one fixed blank vector of J. Positivity places the whole state in the local support tensored with the spectators. This inversion therefore includes their correlations. The same inverse must reset all records in J at once.

The best squared fidelity to the model is b. A support test bounds the squared fidelity by the weight in the proposed support, and projecting a purification and normalizing attains the weight. Maximizing over rank-dim(S) projectors sums the leading eigenvalues. The score measures fit. It assigns no odds to histories. A separate test of one record can use a different inverse and a different earlier state. An earlier state fixed independently would impose a stronger condition.

Let F(J) contain every S with b = 1. It is upward closed because extra carriers may be ignored. For nonempty F, intersect every member. If the intersection is feasible, it is the **least** source. It works alone and no feasible source can leave out any of its members. A group of **minimum size** only wins a count. Another group with more members may avoid part of it. This difference is decisive. We scan every target pair, with neither the targets nor the source group named in advance. The choice to ask about two records and to compare all feasible sources is explicit.

## 2. A family with one such pair

For even n ≥ 2, use N = 2n + 2 qubits. The construction labels two n-qubit blocks A,B and two single qubits R,T to state the proof. Let X_A and Z_A denote products of the corresponding Pauli over every qubit of A. Define Z_B likewise. Use

    g₁ = X_A Z_R,     g₂ = Z_A Z_T,     g₃ = Z_B,
    τ = (I + g₁)(I + g₂)(I + g₃) / 2^N.

The three products are independent and commute since n is even. Their normalized common positive eigenspace has maximally mixed marginals on every set of fewer than n qubits. In particular, when n = 4 even the full set of one-, two- and three-qubit states gives no preference.

For any U let k(U) count how many of the following sets it contains in full.

- A ∪ {R}
- A ∪ {T}
- B

The product of the first two operators acts by a Pauli Y up to phase at every A site. No occupied site cancels in any product of distinct generators. A partial trace kills precisely the terms extending outside U. The surviving terms form the expansion of a normalized projector with k(U) independent constraints. Therefore

    rank(τ_U) = 2^(|U| − k(U)),
    b(S,J) = min(1, 2^(k(U) − |J|)).

This calculation also shows that the pattern can be found from marginal ranks alone, with no input Pauli directions.

**Separately.** For J equal to R alone or T alone, the two disjoint groups A and B each fit exactly. The empty group fails. B is independent of the two answers. Its one parity constraint frees room for one blank. Either single record could use that room. The two hypothetical inverses cannot spend the same room twice. A holds both answers in the commuting observables X_A and Z_A. The R,T marginal is I/4.

**Together.** A pair requires k ≥ 2. All feasible S are precisely the supersets in the complement of J of at least one of these three sets with J removed.

    D = A ∪ {R,T},    E = A ∪ B ∪ {R},    F = A ∪ B ∪ {T}.

Their intersection after removing J is A minus J. That intersection works exactly when A ∪ J contains two complete constraints. A two-element J can cover R and T. It cannot cover all n members of B and either R or T. Even for n = 2, taking J = B covers only one constraint. Thus **only J = {R,T} has a least feasible group, A**. All other pairs still have explanations. For this distinguished pair, any source missing a single A site scores at most 1/2, attained by B. This is a joint necessity that neither individual blank test has.

**Counting alone.** The smallest feasible union has n + 2 carriers. It is D, since E and F each have 2n + 1. Every choice of two targets in D admits a source of size n. Thus C(n+2,2) assignments tie for fewest carriers. At n = 2 even reversing A and RT fits exactly. For any n one may reassign two positions in D as targets without losing fit. One least source for a distinguished pair does not make the pair the only possible recipients.

**Rejecting control.** Remove the B constraint, replacing B by independent uniform noise. Now every feasible union must contain D. Every pair J has the least source D minus J. The distinguishing property disappears even though the state on A,R,T is unchanged. Removing that one spare degree of freedom changes which rivals can be ruled out. This control changes the state, not the data used in the primary test.

## 3. How robust is the distinction?

This comparison was recorded in the [supplement](SUPPLEMENT.md). For every target pair J and every nonempty S disjoint from J, compare its b with the best b of any rival V disjoint from J omitting at least one member of S. Define

    m(S,J) = b(S,J) − max{b(V,J) : S is not a subset of V},
    Δ(J)   = max over nonempty S of m(S,J).

The rival may be empty. These are descriptive scores. No system is assumed to seek an optimum. For an exact candidate b = 1, positive m says exactly that this candidate is least. Positive m for an inexact candidate alone does not imply exact feasibility.

For J = RT, S = A has m = 1/2. For every J, a candidate containing any member outside A has m ≤ 0, since the intersection is A minus J and a feasible rival omits that member. If S is a nonempty subset of A minus J, omitting any member of S while using every other available carrier leaves only the B constraint, giving 1/2. At RT a proper subset of A scores only 1/4. At every other J even the whole intersection scores at most 1/2. A feasible group for those pairs attains m = 0. Hence the unique best assignment is (A,RT) at 1/2 and every other pair has Δ = 0.

For uniform mixing τ(t) = tτ + (1−t)I/2^N with 0 ≤ t ≤ 1,

    b_t(S,J) = t b(S,J) + (1−t) / 2^|J|.

Every margin scales by t. The ranking persists for t > 0. Full rank destroys all exact blank fits for t < 1. For any further perturbation at trace distance ε from τ(t), each b changes by at most ε because it is the largest probability over a fixed set of projections. Each margin and Δ changes by at most 2ε. Thus **ε < t/8** suffices to preserve the unique winning assignment, since the gap t/2 can shrink by at most 4ε. This is a sufficient bound on a ranking. It is neither a sharp radius nor a tolerance for declaring that a write happened.

## 4. What if a source must retain each answer?

Fix two separate qubit records with sharp binary questions and keep the same pool of potential readers excluding both records throughout. Perfect retention means exact agreement on the state with a sharp observable in the proposed group. If one group retains each answer, it retains both jointly. To see this, purify the state for the proof and let the source observables P,Q agree respectively with record observables L,M on that vector. Then PQ and QP act there as ML and LM. These actions coincide. The commutator vanishes on the support of the source marginal by the Schmidt expansion. Each source observable preserves that support because its action can be implemented on the complement on this vector. Restrict to the support to obtain commuting questions, extend trivially off it and read both. The same argument applies to the union of two overlapping readers.

Thus the family of joint readers is the intersection of the two families. When a joint reader exists, a participant required for joint retention was already required for at least one answer. Otherwise the full pool excluding that participant would read both. A unique least joint reader can still emerge when neither individual task has one. In the primary family B fails even the individual retention tests. The broad blank example alone cannot establish this stronger result.

### Separate exploratory example with genuine retained answers

This example came from a collaborator’s post-design search, independent of the frozen family. It is a selected existence witness. No claim of typicality, smallest dimension or prospective discovery. The collaborator first tested a six-bit selector that left more than one candidate target pair. The seven-bit search used Python seed 6, up to 30,000 pairs of 16-bit truth tables, screening for uniform RT, separate ambiguity and only one pair with one minimal joint reader. The selected tables 25167 and 22782 occur at draw 8898. [retained.py](retained.py) checks the following equivalent rule on all 16 rows and exhausts the selected example only.

Use a diagonal seven-qubit state with A,B,D,E independent fair bits. The letters here are local to this example. Set C = B when D = 0 and C = A otherwise.

| D | Condition | (R,T) |
| --- | --- | --- |
| 0 | B = 0 | (1−E,E) |
| 0 | B = 1 | (A,0) |
| 1 | A = 0 | (1,1) |
| 1 | A = 1 | (0,B XOR E) |

Every single bit is fair. RT is uniform. For these diagonal product rows, a disjoint reader can agree perfectly only if rows with identical reader values never disagree on the target answers. Conversely that condition supplies the reader by lookup. Allowing arbitrary individual binary projective axes on the qubit targets cannot improve this. Perfect agreement must hold on each positive-weight product row, so each computational target value must be an eigenvector of its question. This fixes Z up to exchanging labels.

With R,T both excluded from the reader pool the minimal readers for R are ABDE and ACDE. For T they are ABDE and BCDE. The only minimal joint reader is **ABDE**. For example, when D = 0 the value of C can replace B to infer R, and when D = 1 it can replace A to infer T. C cannot replace both in one reader. Enumerating all 21 choices of two targets and all 32 disjoint groups for each gives the complete list of pairs with any joint reader.

| Pair | Inclusion-minimal joint readers |
| --- | --- |
| CR | ABDE, ABDT |
| CT | ABDE, BDER |
| RT | ABDE |

The other 18 pairs have none. [Exact output](RETAINED.txt). Under the broad blank test every disjoint four-member group fits any pair here because a marginal of this diagonal state has at most 16 occupied rows. The retained-answer condition matters. This is a classical correlation pattern inside quantum theory. Its least common reader is a structural feature. A stationary mixture has it with no copying event. It gives no evidence that quantum coherence is required for this phenomenon.

## 5. Scope and reproduction

Neither construction derives the elementary factorization from an abstract density matrix. In the first, a change to collective coordinates on A can identify the four equally sized joint eigenspaces of X_A,Z_A with two logical bits and an unused multiplicity. In those coordinates each logical bit and its matching record can exchange roles. The least physical set depends on which elementary carriers count as available. Both examples admit a stationary reading. The conditional source, a record capable of reading the answers now, and a historical cause are different inferences.

[Original scope](SCOPE.md) · [Supplement](SUPPLEMENT.md) · [Main check](verify.py) · [Output](REPLAY.txt) · [Exploratory check](retained.py) · [Output](RETAINED.txt). Run python3 -B verify.py and python3 -B retained.py with SymPy 1.14.0. Both ran twice with identical output. The main test covers 17,072 target/group assignments for n = 2,4 and the same number after removing the B constraint. It compares binary Pauli products, a separate support count and feasible union rule, and at n = 2 exact partial traces of a Bell-basis construction. Noise was checked at t = 0, 1/2, 1. Arbitrary n, continuous noise and perturbation claims use the proofs above.

Related work covers [stabilizer methods](https://arxiv.org/abs/quant-ph/0406168), [flat entanglement spectra](https://arxiv.org/abs/1901.10486), [choice of subsystem structure](https://arxiv.org/abs/quant-ph/0308043) and [the assumptions in causal inference](https://www.nature.com/articles/nphys3266). These are context for the methods and limits. No priority or experimental claim.
