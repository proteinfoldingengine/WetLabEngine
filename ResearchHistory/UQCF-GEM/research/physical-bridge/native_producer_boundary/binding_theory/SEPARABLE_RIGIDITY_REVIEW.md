# Independent review: separable-channel rigidity of the actual coherent writer

Date: 2026-12-10, America/Phoenix. Reviewer: separate GPT proof-review agent.

## Verdict

**The theorem is correct under its stated exact, full-domain premises.** I independently checked the scalar-on-code lemma, the determinant calculation, the trace-budget saturation, the nonorthogonality step, and the extension from finite to arbitrary separable channels in finite dimension. I found no counterexample to that theorem. I found and executed controls showing why several tempting stronger statements would be false.

This is a source-specific independent mathematical review. It is not a new exhaustive numerical campaign, an external Gemini verdict, or a derivation of the physical connection. The source is unchanged. The result should be described as an obstruction for separable operations on the fixed record/carrier split, with exact preservation of the full coherent quiet family.

## Source and exact object

The inspected primary file is `record_dilation.py` at science commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, Git blob `2b722dc944b0c36361265fcdc6e37bc2d841067b`, under `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`.

[Immutable source](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py)

The actual implementation uses `np.vstack(kraus)`. In record-first ordering, its isometry is

\[
V|j\rangle=r_j\otimes |j\rangle,\qquad
r_j=\frac1{\sqrt2}\sum_{i\ne j}|i\rangle,
\quad j=0,1,2.
\]

The docstring writes the tensor factors in the opposite verbal order; the array layout above is the one used in this review. Exchanging both factor names would not change separability, but the formula should follow the actual indexing.

Let \(\mathcal S=\operatorname{im}V\subset\mathbb C^3_R\otimes\mathbb C^3_C\). With the vectors \(r_j\) as columns,

\[
R=(J-I)/\sqrt2,\qquad
R^\dagger R=\begin{pmatrix}1&1/2&1/2\\1/2&1&1/2\\1/2&1/2&1\end{pmatrix},
\qquad \det R=1/\sqrt2\ne0.
\]

Thus the three records form a basis, and every pair has nonzero inner product. Both properties are substantive.

## Precise theorem

Let \(\Phi\) be a completely positive, trace-preserving map on the **entire same nine-dimensional joint system**. Assume it is separable on the fixed \(R|C\) split, meaning it admits a product-Kraus representation

\[
\Phi(X)=\sum_\alpha K_\alpha X K_\alpha^\dagger,
\qquad K_\alpha=A_\alpha\otimes B_\alpha,
\qquad \sum_\alpha K_\alpha^\dagger K_\alpha=I_9.
\]

Assume further that every encoded density matrix is fixed exactly:

\[
\Phi(V\rho V^\dagger)=V\rho V^\dagger\qquad\text{for every density matrix }\rho\text{ on }\mathbb C^3.
\]

Then \(\Phi=\operatorname{id}_{M_9}\). In a product-Kraus representation, every nonzero Kraus operator is \(K_\alpha=c_\alpha I_9\), and \(\sum_\alpha |c_\alpha|^2=1\).

The premise is stronger than invariance of the quiet subspace, preservation of its population, preservation of only the three basis preparations, or preservation of one reduced marginal. It means every coherent code state remains the same full joint state.

## Independent proof

### 1. Each Kraus operator is scalar on the code

For any unit vector \(\psi\in\mathcal S\), the output of \(|\psi\rangle\langle\psi|\) is the same rank-one projector. Each positive summand \(K_\alpha|\psi\rangle\langle\psi|K_\alpha^\dagger\) must have support in that one-dimensional range. Hence \(K_\alpha\psi\) is proportional to \(\psi\).

Applying linearity to two independent code vectors and their sum shows the proportionality factor cannot depend on the code vector. Consequently

\[
K_\alpha V=c_\alpha V.
\]

The same argument covers a Kraus operator that annihilates one code basis vector: unless it annihilates the whole code, the superposition with a nonannihilated basis vector contradicts collinearity. Trace preservation on a code input gives

\[
\sum_\alpha |c_\alpha|^2=1.
\]

### 2. A nonzero code scalar fixes the product determinant

Fix one \(\alpha\) with \(c=c_\alpha\ne0\). For each \(j\),

\[
(Ar_j)\otimes(B|j\rangle)=c\,r_j\otimes|j\rangle.
\]

Both factors on the left are nonzero. Equality of nonzero simple tensors implies

\[
Ar_j=a_jr_j,\qquad B|j\rangle=b_j|j\rangle,
\qquad a_jb_j=c.
\]

The \(r_j\) are a basis, so \(\det A=\prod_j a_j\), while \(\det B=\prod_jb_j\). Therefore

\[
\det(A\otimes B)=(\det A)^3(\det B)^3
=\left(\prod_j a_jb_j\right)^3=c^9.
\]

In particular, this Kraus operator is invertible. No determinant assertion is needed for \(c=0\).

### 3. Global trace preservation saturates a sharp lower bound

Let \(\sigma_1,\ldots,\sigma_9\) be the singular values of a Kraus operator with \(c\ne0\). The arithmetic-geometric mean inequality gives

\[
\operatorname{Tr}(K^\dagger K)=\sum_{i=1}^9\sigma_i^2
\ge9\left(\prod_{i=1}^9\sigma_i^2\right)^{1/9}
=9|c|^2.
\]

For \(c=0\), the inequality \(\operatorname{Tr}(K^\dagger K)\ge0\) suffices. Summing,

\[
9=\sum_\alpha\operatorname{Tr}(K_\alpha^\dagger K_\alpha)
\ge9\sum_\alpha |c_\alpha|^2=9.
\]

Every term's slack is nonnegative, so every slack vanishes. For \(c=0\), zero Hilbert-Schmidt norm forces \(K=0\). For \(c\ne0\), equality in AM-GM forces

\[
K^\dagger K=|c|^2 I_9.
\]

This is where completeness and trace preservation on the full actual domain are used. A single branch can satisfy \(KV=V\) without being scalar; a nonzero branch can also annihilate the entire code. Neither fact contradicts this complete-channel argument.

### 4. Nonorthogonal record eigenvectors remove the remaining unitary freedom

Because \(K=A\otimes B\) is a nonzero scalar times a unitary, \(A^\dagger A\otimes B^\dagger B=|c|^2I\). Comparing tensor-product eigenvalues shows \(A^\dagger A=aI\) and \(B^\dagger B=bI\), with \(a,b>0\). Thus both factors are scalar multiples of unitaries; in particular, \(A\) is normal.

The three \(r_j\) are eigenvectors of \(A\). Eigenvectors of a normal matrix with different eigenvalues are orthogonal. Their pairwise nonzero overlaps therefore force \(a_0=a_1=a_2\). Since they span \(\mathbb C^3\), \(A\) is scalar. The identities \(a_jb_j=c\) then force \(B\) to be scalar too. Hence \(K=cI_9\).

Summing the scalar Kraus maps yields the identity channel, proving the claim.

## Finite, infinite, and operational cases

A finite product-Kraus representation is sufficient for the proof and is no restriction for a separable channel in finite dimension: its separable Choi operator has a finite product-vector decomposition. A countable representation also satisfies the same nonnegative-slack argument directly. Channels in the closure of local operations with classical communication remain separable, so the theorem covers them as induced channels on this fixed nine-dimensional system.

Local ancillas, shared classical randomness, and classical communication are covered when their induced channel on the joint input is separable and trace-preserving. An initially shared entangled resource, an input-correlated side system, changing the actual domain, postselecting on only a favorable branch, or allowing a genuinely joint nonseparable operation is outside those premises.

If an instrument has this identity channel as its summed operation, its classical outcome probabilities are input-independent. One proof is that each outcome's positive Choi operator is dominated by the rank-one Choi operator of the identity, and hence is proportional to it. Thus a measurement flag cannot evade the result while the complete operation satisfies the stated premises.

The conclusion is **dynamical nonseparability is required for a nonidentity exact quiet-preserving response on this cut**. It is not a claim that every successful channel must create entanglement on the tested input, nor that the physical system has access to the required joint operation.

## Exact adverse controls executed

`check_separable_review.py` independently checks the source blob identity and the following symbolic controls. Results are retained in `separable_review_results.json`.

1. **A nonscalar product code fixer exists.** Set \(A=R\operatorname{diag}(2,1,1)R^{-1}\) and \(B=\operatorname{diag}(1/2,1,1)\). Then \((A\otimes B)V=V\), but \(A\otimes B\ne I\), and \(\operatorname{Tr}(K^\dagger K)=117/8>9\). This refutes a product-operator-only rigidity claim while illustrating the trace-budget obstruction to its TP completion.
2. **A nonzero product code annihilator exists.** \(|00\rangle\langle00|\) is product, nonzero, and annihilates \(\mathcal S\). It is a legitimate trace-decreasing branch. The theorem excludes its use in a complete separable channel that also fixes all coherent quiet states.
3. **Support-only or basis-only quietness is insufficient.** Carrier dephasing \(I_R\otimes\mathcal D_C\) is separable and TP. It fixes each \(r_j\otimes|j\rangle\) basis-state projector and preserves code support, but changes coherent superpositions in the code.
4. **Orthogonal records invalidate the proposed extension.** For the alternative code \(|j\rangle\mapsto|jj\rangle\), the nonidentity product unitary \(U\otimes U\), \(U=\operatorname{diag}(1,-1,1)\), fixes the code pointwise. The actual nonorthogonal record geometry is essential.
5. **Joint channels are permitted.** Pinching by \(S=VV^\dagger\) and \(I-S\) fixes every code operator but is a nonidentity channel. This is consistent with the theorem because it does not assume a product-Kraus realization.

These controls passed exactly with SymPy. They are proof-boundary checks, not a finite surrogate for the universal proof.

## Scientific disposition

The theorem closes the proposal to obtain a nontrivial, exactly coherent-quiet-preserving response using only separable operations on the actual archived record/carrier split. It strengthens the requirement that a successful binding must provide an actual suitable joint operation, or explicitly change a premise such as the quiet family, exactness, domain, or available resources.

It does not supply that binding, choose an event, derive its occurrence, derive the record/carrier split, or identify the structural consumer with the quantum model. No archive-wide or physical impossibility conclusion follows.

Independent review verdict: **ACCEPT under the precise theorem above, with the scope qualifications retained.**
