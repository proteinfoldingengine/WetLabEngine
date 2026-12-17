# When do existing relationships force coherence between sectors?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Overview](SECTORS.md)

**Identifying sectors alone cannot force coherence between them.** In finite dimensions the decisive question is whether a state with zero coherence between sectors can satisfy all the given relationships at once. For finitely many specified expectations there is an exact test.

## 1. What can a state identify on its own?

A sector decomposition is a family of nonzero orthogonal projections $P_j$ with $\sum_jP_j=I$. This is a direct sum. A tensor factorization by itself specifies subsystems and leaves the choice of sectors open. Define

$$
\Pi(\rho)=\sum_jP_j\rho P_j,\qquad C(\rho)=\rho-\Pi(\rho).
$$

Here C collects the blocks joining different sectors. It vanishes exactly when $\rho$ commutes with every $P_j$. For two sectors the single block $P_1\rho P_2$ determines C together with its adjoint.

Suppose a rule derives the sectors from $\rho$ alone and respects every unitary change of basis. Each unitary fixing $\rho$ must preserve the resulting family. Even for an unordered finite family, any continuous path of such unitaries starting at the identity fixes each projector, since a continuous permutation cannot change along the path. The stabilizer of $\rho$ is a product of unitary groups on its eigenspaces and is connected. Thus every derived projector commutes with all independent unitaries on those eigenspaces. Independent phases remove entries between eigenspaces and arbitrary rotations force a scalar on each. Each projector is therefore a sum of spectral projections of $\rho$, giving $C(\rho)=0$.

A tensor structure, symmetry representation or other specified relationship can reduce this freedom and identify different projectors. The state-only argument then no longer applies. The next tests use the same identified sectors for every proposed completion.

## 2. Which relationships survive removing coherence?

The block-diagonal state $\Pi(\rho)$ is positive and normalized. For any Hermitian A,

$$
\operatorname{Tr}[\Pi(\rho) A]=\operatorname{Tr}[\rho\Pi(A)] .
$$

Consequently every expectation internal to the sectors survives unchanged. Products of block-diagonal operators remain block diagonal even when the operators do not commute. Complete internal information in every sector therefore admits a common block-diagonal completion. Pinching here constructs a mathematical witness. It requires no physical act.

More generally, let a nonempty convex set of compatible states be invariant under independent sector phases. With m sectors numbered from zero, put $U=\sum_j e^{2\pi i j/m}P_j$. Averaging $U^\ell\rho U^{-\ell}$ over $\ell=0,\ldots,m-1$ gives $\Pi(\rho)$, which belongs to the set by convexity. Invariance under this finite group already suffices. Symmetry of the sector labels alone does not imply invariance of all the supplied constraints. For a nonconvex set the average may fall outside it.

## 3. An exact test using all supplied relationships

Let $A_1,\ldots,A_n$ be Hermitian matrices with jointly feasible values $v_i=\operatorname{Tr}(\rho A_i)$. This is a description of the state and presumes no readout. For real coefficients t write

$$
H_t=\sum_i t_i A_i,\qquad
b(t)=\max_j\lambda_{\max}\!\left(P_jH_tP_j\big|_{\operatorname{ran}P_j}\right).
$$

**Criterion.** Every compatible state has $C(\rho)\ne0$ if and only if some t satisfies

$$
t\cdot v>b(t).
$$

**Proof.** The data vectors of block-diagonal states form the compact convex hull of the data vectors attainable in individual sectors. Indeed each block of positive trace can be normalized separately, and the block traces give the convex weights. Conversely every such mixture is a block-diagonal completion. The maximum of the linear functional t on this hull is exactly $b(t)$ by the largest-eigenvalue formula. A point outside a compact convex set is strictly separated from it by a linear functional. This proves both directions.

A positive gap also bounds the required magnitude. Since the data of $\Pi(\rho)$ lie in the hull, trace norm duality gives

$$
\|C(\rho)\|_1\ge
\frac{t\cdot v-b(t)}{\|H_t-\Pi(H_t)\|_{\rm op}}.
$$

The denominator is nonzero for a positive gap. Failure of one particular pinched state to satisfy the data would be inconclusive. Another block-diagonal state might fit. The criterion tests them all.

**Example.** Use sectors spanned by $|0\rangle$ and by $\{|1\rangle,|2\rangle\}$. Let A and B project onto $(|0\rangle\pm|1\rangle)/\sqrt2$, respectively. Each of the requirements $\langle A\rangle=3/8$ and $\langle B\rangle=1/8$ separately admits a diagonal state. Together they imply $\operatorname{Re}\rho_{01}=1/8$, since $A-B$ has zero diagonal blocks. The full-rank state $3A/8+B/8+|2\rangle\langle2|/2$ realizes both. A and B commute with each other. Their connection across sectors is already present in the supplied relationships.

## 4. The entire algebra and the entire family

If the data specify an expectation functional $\omega$ on a finite-dimensional unital operator algebra closed under adjoints and containing the projectors, the test simplifies. A block-diagonal completion exists exactly when

$$
\omega([P_j,X])=0\quad\text{for every } j\text{ and every } X \text{ in the algebra}.
$$

Necessity follows by cyclicity of trace. For sufficiency insert $XP_k$ in place of X for $j\ne k$. Then $\omega(P_jXP_k)=0$, so pinching any completion preserves the whole functional. In particular, projections in the center of that algebra always pass this test.

A different question asks whether one nontrivial sector split works for every state in a family. Such a split exists exactly when a nonscalar Hermitian operator commutes with every member. Its spectral projections give the split, and conversely one sector projector supplies such an operator. Failure of this test means that each proposed split has **some** coherent member. For a specified split, forcing coherence in **every** member requires excluding all block-diagonal completions.

These are static statements about consistency. They supply no requirement for interaction, transformation or time.
