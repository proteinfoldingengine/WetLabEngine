# Can orthogonal states have identical relational signatures?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Earlier mixture criterion](DISTINCTIONS.md) · [33-site constraints](CONSISTENCY.md) · [Checks](signature_checks.py) · [Results](signature_checks.txt)

**Yes, even for the collection of every proper reduced density.** There are orthogonal states with the same global spectrum and identical states on every proper subsystem that remain inequivalent under independent local basis changes and permutations. A property of the whole distinguishes them. The conclusion changes under the specific constraints of the 33-site model.

| Information held equal | Can the states be orthogonal? |
|---|---|
| Every proper reduced density, general finite quantum systems | Yes |
| Every proper reduced density of a qubit system with even one biased site | No |
| Original 33 single-site states alone | Yes |
| Both full group states under the original 31 internal equalities | No |
| A complete description that uniquely specifies the physical state | No, by injectivity |

Here a signature is a defined function of a state. Proper reductions mean the actual reduced matrices on identified tensor factors, including overlapping subsets, rather than just eigenvalues. Trace distance $D(\rho,\sigma)=\|\rho-\sigma\|_1/2$ is one exactly for orthogonal supports. All comparisons refer to states in the same algebra. A simultaneous change of description preserves this distance. No observer, physical encoding procedure, measurement, interaction or time evolution is postulated. Subsystems must be specified to speak of proper reductions. A static comparison cannot establish a conservation law over time.

## 1. A global distinction invisible to every proper subsystem

For a familiar pure example take $(|0\rangle^{\otimes n}\pm |1\rangle^{\otimes n})/\sqrt2$ for $n\ge2$. The inner product vanishes. Tracing out even one site removes the sign from the density. [Walck and Lyons](https://arxiv.org/abs/0707.4428) characterize the pure-qubit ambiguity. The two signs are related by one local change of phase. The next example avoids relying on that ambiguity.

Use three four-level factors. For each ordered pair $i,j=0,1,2,3$ place probability $1/16$ on $(i,j,f(i,j))$ and zero elsewhere in a diagonal density. Compare

$$
f(i,j)=(i+j)\bmod 4,\qquad h(i,j)=i\mathbin{\mathrm{XOR}} j\mathbin{\mathrm{XOR}}1 .
$$

XOR acts on the two-bit representations. The last bits of the two answers always differ, so the supports are disjoint. Each row and column of each rule is a permutation. Every two-site density is $I_{16}/16$, and every one-site density is $I_4/4$. Both global densities have sixteen nonzero eigenvalues equal to $1/16$. Neither coherence nor purity is needed.

**The states differ intrinsically even after local basis choices are removed.** Expand each density in any local Hilbert–Schmidt orthonormal Hermitian operator bases, with real coefficients $T_{ijk}$. Form

$$
K=\sum_{i,j,k,l,m,n}T_{ijk}T_{ilm}T_{njm}T_{nlk}.
$$

Each index appears twice, so orthogonal changes of any local operator basis cancel. Permuting the three factors permutes the three pairings of the four tensors, leaving the sum unchanged. No physical copies are assumed. In diagonal matrix-unit coordinates only the diagonal basis elements contribute. Then $16^4 K$ counts quadruples $(a,b,c,d)$ with $f(a,b)=f(c,d)$ and $f(a,d)=f(c,b)$, or the same equations with h. For addition modulo four the difference $d-b$ is 0 or 2, giving 32 choices in all. For XOR every difference works, giving 64. Thus K is different. The labels display the example but do not account for the distinction.

The signature on proper subsets omits a relation among all three factors. Equalities of reduced states do not imply equality of every relation. If only an abstract spectrum is retained and all global unitary reassignments of the subsystem structure are declared equivalent, these two states lie in one orbit. That is a different equivalence criterion.

## 2. General criterion for linear signatures

Let a linear map L collect the desired data on Hermitian matrices, including trace. A nonzero Hermitian X in its kernel is traceless. Its positive and negative parts have disjoint supports and equal nonzero trace. Normalizing them gives orthogonal densities with identical signatures. Conversely any such pair gives a nonzero kernel element by subtraction. If the domain is a restricted physical set, the normalized parts must also satisfy its requirements. A kernel alone does not ensure a collision at any *particular* prescribed value.

For all proper reductions the kernel consists of products of traceless local operators and their linear combinations. Expand in local bases containing the identity. Tracing out each factor eliminates all terms except those having the identity on that factor, so simultaneous zero partial traces exclude every such term. A nonzero difference invisible on every proper subset must therefore involve all factors. The [previous fixed-state argument](DISTINCTIONS.md#4-general-quantum-criterion-without-a-selected-list-of-alternatives) treats a different restriction where the positive and negative parts automatically remain fixed.

## 3. A bound for arbitrary mixed qubit states

Suppose two n-qubit densities agree on all proper subsets, with $n\ge2$. Set $P=(\rho+\sigma)/2$, $H=(\rho-\sigma)/2$. Let $J(M)=Y^{\otimes n}\bar M Y^{\otimes n}$ with Pauli Y. This algebraic spin reversal changes the sign of each traceless one-qubit Pauli matrix. See [Tran et al.](https://arxiv.org/abs/1704.03385) for the odd-correlation background. No physical spin reversal is performed.

Since H contains only full-weight terms, $J(H)=(-1)^nH$, hence $J(|H|)=|H|$. For any Hermitian contraction Z odd under J, $\operatorname{Tr}Z|H|=0$. Put $S=\operatorname{sign}H$ with zero on the kernel and $r=\operatorname{Tr}ZP$. For real u and v, the average expectation of $uS+vZ$ in $\rho$ and $-uS+vZ$ in $\sigma$ is $uD+vr$. Its square is at most the average of the two second moments. The cross term is $uv\operatorname{Tr}H(SZ+ZS)=2uv\operatorname{Tr}Z|H|=0$. The remaining terms are bounded by $u^2+v^2$. Thus

$$
D(\rho,\sigma)^2+r^2\le1 .
$$

Taking Z along any one-site Bloch vector gives, for the smaller eigenvalue $p_i$ of that site's common density,

$$
D(\rho,\sigma)\le 2\sqrt{p_i(1-p_i)}.
$$

For each p the bound is attained when all site spectra are $(1-p,p)$ by the two rays $\sqrt{1-p}|0\ldots0\rangle\pm\sqrt{p}|1\ldots1\rangle$. No claim of attainment is made for arbitrary unequal site populations. At orthogonality every single qubit must be maximally mixed. In fact every odd-order Pauli expectation of the average must vanish.

## 4. Consequences for the 33-site study

**Original constraints.** The [group reduction](CONSISTENCY.md#1-inputs-and-result) leaves two logical qubits with fixed full group marginals of spectra $(59/67,8/67)$. These are all proper nonempty reductions of the *logical* pair. Section 3 gives

$$
D_{\max}=2\sqrt{8\cdot59}/67\approx0.648524 .
$$

It is attained by $\sqrt{59/67}|01\rangle\pm\sqrt{8/67}|10\rangle$ in the inherited ordering. These are mathematical witnesses. Fixing purity or total excitation number is unnecessary for the bound. The earlier orthogonal witnesses on the shared constituent were not two admissible global 33-site states with these fixed marginals.

**Only the single-site data retained.** Let $n_i=i^2/12529$. The two vectors $\sum_i\sqrt{n_i}|1_i\rangle$ and $\sum_i e^{i\theta_i}\sqrt{n_i}|1_i\rangle$ have those same diagonal site densities. Partition the weights into consecutive blocks 1–22, 23–28 and 29–33 with sums a,b,c. Each sum is below $1/2$. They can be sides of a triangle, so one phase per block makes the weighted phase sum zero. This gives an orthogonal pair with identical singles. The relative phases in this particular example are related by site rephasings. Section 1 separately shows that local-unitary equivalence is not required for the general phenomenon.

If one additionally demands identical **all** proper reductions, the first site's smaller eigenvalue $1/12529$ gives $D\le 2\sqrt{12528}/12529\approx0.017867$. The next bound locates a smaller subset on which any orthogonal pair with the given singles must differ.

## 5. A restriction to eleven sites must retain a difference

For any orthogonal states on discarded factors E and retained factors R, take a rank-one projector on E tensored with the identity on R, denoted by P. Write $Q=I-P$, $p=\operatorname{Tr}Q\rho$, $q=\operatorname{Tr}Q\sigma$. Then

$$
D(\rho_R,\sigma_R)\ge 1-p-q-\sqrt{pq}.
$$

**Proof.** Identify $P\rho P,P\sigma P$ with positive matrices A,B on R. Their root fidelity is $\|\sqrt\rho P\sqrt\sigma\|_1$ by polar decomposition of the two rectangular factors. Orthogonality gives $\sqrt\rho\sqrt\sigma=0$, so this is $\|\sqrt\rho Q\sqrt\sigma\|_1\le\sqrt{pq}$ by Hilbert–Schmidt Cauchy–Schwarz. The [Powers–Størmer bound](https://arxiv.org/abs/2302.07818) gives $\|A-B\|_1\ge\operatorname{Tr}(A+B)-2\|\sqrt A\sqrt B\|_1$ by the square-root case and continuity. The remaining two reduced positive terms from Q have traces p and q. Cross terms vanish under the partial trace. The reverse triangle inequality proves the result.

For the 33 given single-site states take P as the product of the respective more probable eigenprojectors on E. The union bound for commuting site projectors gives $p,q\le\sum_{i\in E} n_i$. No independence, single-excitation support or phase choice is needed for either candidate. Consequently the following limits apply to **every orthogonal pair with these singles** after dropping the 31 internal equalities.

| Retained sites | Guaranteed trace distance at least |
|---|---:|
| 2–33 | $1-3/12529\approx0.999761$ |
| 17–33 | $1-3(1496)/12529\approx0.641791$ |
| 23–33 | $1-3(3795)/12529\approx0.091308$ |

These are lower bounds, with no assertion that eleven is minimal. Trace distance quantifies a property of a density. It supplies neither a physical readout nor evidence of an event.

## 6. Reproduction

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/ac000529956196ef4d0d15b5665507286545dc89) · [NumPy script](signature_checks.py) · [Results](signature_checks.txt)

Run `OPENBLAS_NUM_THREADS=1 python -B signature_checks.py`. The parent script reproduced its record. The checks include all six permutations after random complex local rotations, 48 mixed qubit pairs, 12 sharpness examples, 360 orthogonal controls and the 33-site weighted construction in its single-excitation subspace. The inequalities apply beyond that construction. The finite tests check the derivations and are not experimental validation.
