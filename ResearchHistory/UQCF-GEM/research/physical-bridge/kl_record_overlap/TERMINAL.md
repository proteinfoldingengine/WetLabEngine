# An exact constraint on overlap at four shared terminals

## Assumptions

Use the [two-leaf legal support](https://github.com/proteinfoldingengine/WetLabEngine/blob/e4e4fac4256223dc59420d49d4a260863aec7f4f/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/stock/reversible.py#L14-L49). A 3 indicates a leaf shared by both holders. A correction resolves all 3s into 1s or 2s, retaining existing definite digits. The input charts are orthonormal, and the entire output, including any unobserved system, is isometric. Each terminal input stays at its own chart with a normalized blank. The proof also permits terminal-specific blanks. No order of intermediate edits is assumed.

Let $D=33$ and let $s$ run over the four single duplicates 31,32,13,23. Each s has a same-holder terminal (+) and a split terminal (−). Require both to be possible, with probabilities $p_s$ and $1-p_s$. Write $q_t$ for the probability of t from D. Let $r_{ts}$ include the transition amplitude as well as the residual state. Define

$$
z_s=\langle r_{+s}|r_{+D}\rangle
   =-\langle r_{-s}|r_{-D}\rangle ,
$$

where the + and − mean the particular two terminals of s. The second equality follows from the orthogonality of s and D. The two records are evaluated at the same exact terminal in each inner product.

## A local and a global sum rule

At t there are two contributing single duplicates. They have only t in common, so their records there are mutually orthogonal. The unchanged terminal input has only t, so its blank is orthogonal to both records and to the D contribution. This requires at least three dimensions. Let $P_t$ project onto the span of the two single-duplicate records. Let $p_{ts}$ be the probability of t given s. Pythagoras gives

$$
q_t=\sum_{s\to t}\frac{|z_s|^2}{p_{ts}}+\ell_t,
\quad \ell_t=\|(I-P_t)r_{tD}\|^2 .
$$

The sum is over the two singles. Put $L=\sum_t\ell_t$. Summing the four identities gives

$$
\boxed{\sum_s\frac{|z_s|^2}{p_s(1-p_s)}=1-L.}
$$

L measures the part of D in available record directions orthogonal to the single contributions at each terminal. No information is destroyed. At dimension three each $\ell_t$ is zero. At least one pair must then have nonzero overlap. This conclusion needs no symmetry, alignment or numerical probabilities. At any terminal of positive D weight, the squared normalized overlaps with its two singles sum to one in three dimensions. In particular one has magnitude at least $1/\sqrt2$.

**Sufficiency for the nonsymmetric problem.** Given positive single probabilities, complex z and nonnegative remainders consistent with those equations, choose a common blank, two orthogonal unit vectors labeled by the duplicated leaf and, if needed, one additional unit vector. Send each single to its two permitted terminals with positive square-root weights and its leaf vector. At t give D component $\pm z_s/\sqrt{p_{ts}}$ along the corresponding leaf vector, plus $\sqrt{\ell_t}$ along the extra vector. The only nontrivial column inner products now cancel in the two terms for each s. Thus three dimensions suffice when $L=0$, and four always suffice for these data. The isometry has a unitary extension. In the common-blank construction the nonterminal blank inputs and their images are orthogonal families, so one can interchange each pair and fix the complement.

## With both exchanges

Assume simultaneous holder exchange and leaf exchange act as ordinary chart permutations, with unitary actions on the complete records and an invariant input blank. Require covariance of the map. No particular tag basis is needed. The singles form one orbit and D is fixed. Consequently $p_s=p$ and $z_s=z$ for all four singles. Equivalently at every t a stabilizing exchange swaps its two single inputs and fixes D, enforcing equal normalized overlap magnitudes there.

Write $q=\sum_{t\text{ same}}q_t$. At dimension three,

$$
|z|=\frac{\sqrt{p(1-p)}}{2},\qquad
q=\frac{4|z|^2}{p}=1-p,\qquad
\gamma_{t,sD}=\frac{1}{\sqrt2}.
$$

The symmetry splits the two same outcomes equally, and similarly the two split outcomes. Both classes have positive probability. Changing p does not alter the normalized overlap. No positive lower bound on the unnormalized response survives as p tends to zero or one. At the axes the strict support premise fails and normalized overlaps can be undefined.

At balance $p=q=1/2$, even in larger dimensions $|z|=\sqrt{1-L}/4$ and $\gamma=\sqrt{(1-L)/2}$. All values of L between zero and one are attained by the preceding construction with $z=\lambda/4$ and $\ell_t=(1-\lambda^2)/4$, $0\le\lambda\le1$. Let the record action exchange the leaf labels and fix the fourth direction. The holder action is trivial. This preserves both exchanges. Thus the extra direction must be usable by the symmetry, and its mere presence does not force its occupation.

## Cover contrast

The effect for cover one on the five nonterminal input directions has the matrix

$$
F=\begin{pmatrix}\operatorname{diag}(p_s)&\mathbf z\\
\mathbf z^\dagger&q\end{pmatrix}.
$$

The other cover effect is $I-F$. Their Schur complements of the single blocks are respectively the sums of $\ell_t$ over same and split terminals. At dimension three both vanish, so F has eigenvalues 0 and 1 even if exchange symmetry is absent. This implies the existence of inputs with deterministic opposite covers. It does not select or prepare them.

For the two inputs $(|w\rangle\pm e^{i\phi}|D\rangle)/\sqrt2$ with w any unit vector of singles, the cover-one probability difference is $2\operatorname{Re}(e^{i\phi}w^\dagger\mathbf z)$. Optimizing phase gives $2|z_s|$ for one named single and optimizing w too gives $2\|\mathbf z\|$. Exchange symmetry makes the normalized equal sum optimal. At balance the maximal collective gap is $\sqrt{1-L}$. A common phase change of the D column leaves the magnitudes and all basis probabilities fixed while rotating the optimal input. The [test](terminal.py) checks 48 such alignments.

The quantity $1/\sqrt2$ is an inner-product magnitude. Its square is 1/2. Neither number is by itself an event probability or an interaction rate.
