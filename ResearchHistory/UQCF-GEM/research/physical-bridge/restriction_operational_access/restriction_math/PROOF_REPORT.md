# Independent mathematical check of restriction and operational opportunity

This report provides direct finite-dimensional proofs and exact symbolic checks. The nine-dimensional writer calculations are reconstructed from the matrices supplied in the parent task. They are not execution of an original repository caller. The two-qubit example is an explicit diagnostic control, not an inherited Genesis operation. No result establishes an autonomous caller or derives a physical interaction law.

## 1. Exact support criterion for a fixed future experiment

Let rho and sigma be positive operators on one finite-dimensional input space. Let Phi be any completely positive map with Kraus operators K_a. Phi may be trace preserving, trace nonincreasing, or an individual selected branch of a larger complete instrument. For any positive output effect F,

p_F(Phi(rho)) = Tr[F Phi(rho)] = sum_a ||sqrt(F) K_a sqrt(rho)||_HS^2.

Consequently, the probability is positive exactly when at least one K_a sends some vector in supp(rho) outside ker(F). Equivalently, p=0 exactly when sqrt(F) K_a annihilates supp(rho) for every a.

The following equivalence holds in finite dimension.

supp(sigma) subset supp(rho) if and only if there is a finite c >= 0 with sigma <= c rho.

For the forward implication, restrict to S=supp(rho), invert rho on S, and take c equal to the operator norm of rho^(-1/2) sigma rho^(-1/2). For the reverse implication, any vector in ker(rho) has zero quadratic form for sigma, and positivity implies that sigma annihilates it.

Complete positivity is stronger than needed for the next step. Positivity and linearity imply

Phi(sigma) <= c Phi(rho).

Thus for every fixed positive effect,

0 <= Tr[F Phi(sigma)] <= c Tr[F Phi(rho)].

A genuine restriction of support cannot turn an exactly zero outcome into a positive outcome under a fixed downstream experiment. The statement also gives an approximate bound. An initial probability at most epsilon can increase to at most c epsilon under that support restriction.

### Selected outcomes and adaptive fixed instruments

The proof applies separately to each selected CP branch Phi_y of a complete future instrument. If its unnormalized flag probability was zero, it remains zero. Normalizing a nonzero selected branch cannot turn a zero numerator into a positive one. The probability of that branch must still be reported.

Every fixed finite adaptive instrument, including supplied conditional feedback, has a CP map for each complete transcript. Apply the same theorem to those transcript maps. An adaptive protocol does not evade the theorem merely through postselection. Changing the apparatus or selecting a different protocol changes the experiment being compared.

The script includes an exact three-branch complete CP instrument and verifies branchwise order dominance and exact darkness for a strictly restricted input state.

## 2. Local restriction cannot open a dark receiver effect

Let rho_AB be any state and let {M_x} be a complete local quantum instrument on A. Define the unnormalized receiver states

sigma_B^x = Tr_A[(M_x tensor id_B)(rho_AB)].

Their sum is rho_B. This follows directly by trace preservation of the summed map on A, or by the completeness identity for its Kraus operators. Since every sigma_B^x is positive,

0 <= sigma_B^x <= rho_B.

Therefore supp(sigma_B^x) is contained in supp(rho_B). For every fixed receiver effect F_B >= 0,

0 <= Tr(F_B sigma_B^x) <= Tr(F_B rho_B).

If the original receiver probability is exactly zero, every remote conditional branch is also zero. Remote conditioning can reweight an existing receiver possibility but cannot activate an exactly absent one. For a branch of probability p_x>0, the normalized conditional probability is at most the original probability divided by p_x.

The same conclusion holds after any fixed receiver-only CP map, branchwise, by Section 1. The unconditional receiver state is exactly unchanged by the remote instrument.

This is an algebraic statement about a supplied tensor factorization and a map acting only on A. It does not assume spacetime, spatial separation, a light cone, or an independently supplied physical time.

A later joint interaction can alter the conclusion because it is not a receiver-only CP map on rho_B. The relevant initial input is then rho_AB, including its correlations.

## 3. Rank decrease is not support inclusion

The archive qutrit projectors give a small explicit warning. Let rho=|0><0|, P0=I-|0><0|, and P1=I-|+><+| for |+>=(|0>+|1>)/sqrt(2).

The selected state P1 rho P1 still has rank one, but its ray is proportional to |0>-|1>. It is not a subspace of the original support. The P0 flag probability changes from zero to 1/2 after normalization. The selected branch has probability 1/2. Both binary P1 outcomes contribute unnormalized P0 weight 1/4, so the unread result is also 1/2.

A noncommuting physical projection can rotate the support even if its rank decreases or stays constant. The support theorem does not prohibit this physical disturbance. Describing it solely as removing possibilities conceals the change that permits activation.

## 4. Exact archive writer reconstruction

Use R first and C second. The writer has columns

V|j> = (sum_{i != j}|i>)/sqrt(2) tensor |j>.

Let S=VV^dagger and let T project onto the antisymmetric partner rays in the same exclusion space Q=S+T. Let

H = [[79,0,0],[0,13,-8],[0,-8,16]]/108,
z = V H V^dagger.

The coherent z has rank 3 and support S. Its T flag probability is zero.

For the sharp pointer projectors R_i=|i><i| tensor I, each selected R_i z R_i has rank 2. Each selection leaves the original S support and has conditional T weight 1/2. Summing all three branches yields tau=Delta_R(z), of rank 6 on Q, with T weight 1/2. These are all-outcome calculations.

The actual stock coordinate-plane instrument uses K_i=(I-R_i)/sqrt(2). Its three selected outputs each have rank 3. Their probabilities are

187/432, 121/432, 31/108.

Their conditional T weights are

29/374, 95/242, 23/62.

Their sum is (z+tau)/2, has rank 6 on Q, and has total T weight 1/4. For arbitrary faithful H the branch formulas are

p_i=(1+H_ii)/4,
Tr[T K_i z K_i^dagger]=(1-H_ii)/8.

These aggregate results were already known in the inherited record. The additional classification is precise. A source operation can restrict a local state while rotating the joint branch support and expanding the joint unread support. That is the opening used by the joint T effect.

Once a full-support-on-Q state is the baseline, every later state whose support remains within Q is dominated by a finite multiple of that baseline. No fixed future CP experiment can gain a previously zero positive flag solely by replacing that baseline with another Q-supported state. This conclusion applies to exact zeros and fixed operations. It does not rule out changed probabilities or a new state outside Q.

## 5. No local exact quiet flag on the archived faithful state

The coherent quiet state's reduced matrices are

z_R = [[29,16,13],[16,95,79],[13,79,92]]/216,
z_C = [[79,0,0],[0,13,-4],[0,-4,16]]/108.

Both have rank 3. Exact Sylvester certificates are

z_R leading principal minors = 29/216, 833/15552, 1027/157464.
z_C leading principal minors = 79/108, 1027/11664, 79/6561.

For a positive local flag F_R, Tr[(F_R tensor I)z]=Tr(F_R z_R). Since z_R is strictly positive, this is zero only if F_R=0. The same argument applies to C. Thus no nonzero positive effect on only one existing factor can be completely quiet on this state. Requiring silence on every S-supported quiet preparation only strengthens that obstruction.

The joint effect T is nonzero and is completely dark on every S-supported state. It reads a relational distinction unavailable to a perfectly silent one-factor flag. The carrier marginal is also exactly unchanged by both Delta_R(z) and the stock unread record instrument.

A mathematical joint effect is not yet a native physical measurement or a live receiver caller. It presupposes joint access if used as an actual readout.

## 6. Positive diagnostic with a supplied joint decoder

This two-qubit example illustrates the allowed boundary and is not a new archive result.

Start with rho=|Phi+><Phi+|, where |Phi+>=(|00>+|11>)/sqrt(2). An unread Z measurement on A gives sigma=(|00><00|+|11><11|)/2. Both states have receiver marginal I/2.

Fix the explicitly supplied unitary U=(I tensor H) CNOT_(B controls A). The final B flag |1><1| has probability zero on U rho U^dagger and 1/2 on U sigma U^dagger. Both measurement branches contribute 1/4 unnormalized, so the opening is not a postselection artifact.

The local restriction changes joint correlations and joint support. The existing joint unitary consumes that distinction. It does not explain why the unitary exists, why this pair interacts, or why it is executed.

More generally, if E>=0 satisfies E rho=0 and P is a projector, then the unread binary projection gives

Tr[E(P rho P+(I-P)rho(I-P))] = 2 Tr(E P rho P).

The two branch contributions are equal. For a fixed joint receiver decoder, set E=U^dagger(I tensor F_B)U. This formula exposes the pre-existing relational coupling on which activation depends.

## 7. Correction about the earlier compressed POVM

For G_j=P E_j P with sum_j G_j=P, the G_j are the effects of a single POVM on the support P. Even when they do not commute and generate all M2 algebraically, the binary measurements {G_i,P-G_i} are jointly measurable through that same parent POVM.

For two distinct indices i,j the joint four-outcome POVM can be written

J_11=0, J_10=G_i, J_01=G_j, J_00=P-G_i-G_j.

The final effect is positive because it is the sum of the remaining G_k. Noncommutativity here does not establish measurement incompatibility. Algebraically generating M2 also does not install all its products, gates, instruments, or independently selectable measurements as physical operations.

## Sources and provenance

The algebra above is proved directly in this report. Primary literature was consulted to confirm terminology and the standard causal-operation context.

- Beckman, Gottesman, Nielsen, Preskill, Causal and localizable quantum operations, Phys. Rev. A 64, 052309 (2001). https://arxiv.org/abs/quant-ph/0102043
- Eggeling, Schlingemann, Werner, Semicausal operations are semilocalizable (2001/2002). https://arxiv.org/abs/quant-ph/0104027
- Heinosaari, Reitzner, Stano, Notes on Joint Measurability of Quantum Observables (2008). https://arxiv.org/abs/0811.0783

All exact assertions in exact.py passed in the local run recorded in results.log. This is an in-session independent mathematical reconstruction, not an external bot review, original source execution, CI run, merge, or native caller discovery.
