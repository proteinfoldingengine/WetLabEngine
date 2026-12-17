# When one coherent relationship constrains another

UQCF-GEM · December 16, 2026 · Exploratory mathematical result · Independent scientific review pending

[Scope and controls](RELATIONAL_CONSTRAINT_QUESTION.md) · [Previous result](COHERENCE_DISTINGUISHABILITY.md) · [Reproducible calculations](relational_constraint.py)

**A static constraint is possible. Whether it is compulsory depends on which information is retained.** With the middle support and one pair score alone, the threshold that forces the earlier coherence also forces a strict inequality on the other pair score. With the three individual states alone, every separate pair state compatible with its two individual states remains possible. The amount of coherence matters. At the smallest allowed value in the original example, the entire AB density determines the entire BC density and conversely, even for mixed states.

We compare simultaneous density matrices. No one transmits a signal, chooses a measurement, applies a map, activates a rule or orders two events. A single unchanged state is sufficient. All results assume the existing three quantum factors, positivity, normalization and Bell convention. This is a test of the [Genesis Pin working hypothesis](https://github.com/proteinfoldingengine/WetLabEngine/blob/review/genesis-pin-revision-25-20261215/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md) inside that framework.

## 1. Data and controls

For four-level A, B, C, let $P,Q$ project onto $|\Phi\rangle=\sum_{i=0}^3|ii\rangle/2$ on AB and BC respectively. Write $p=\operatorname{Tr}(P\rho)$ and $q=\operatorname{Tr}(Q\rho)$. These are dimensionless overlaps with the specified pair states. Use $S$ for A–C exchange, $O=(I-S)/2$, $M$ for the eigenvalue-$3/4$ projector of $P+Q$ and $N=O-M$. The coherence studied in the [previous calculation](COHERENCE_DISTINGUISHABILITY.md) is the block $M\rho N$ between two parts of the exchange-odd subspace. A state without that block is one particular class of incompatible alternative. This definition depends on the inherited decomposition.

The reference is

$$
|\psi\rangle=(3|000\rangle+2|110\rangle+|011\rangle)/\sqrt{14}.
$$

Its individual states A, B, C are diagonal with entries $(10,4,0,0)/14$, $(9,5,0,0)/14$, $(13,1,0,0)/14$. Call this list the three marginals. The reference has $p=25/56$ and $q=2/7$. We remove $q$ as a premise in the deductions below. The reference coherence value was known from this same prior example. Using it is a conditional reconstruction, with no claim of a new independent experimental prediction.

| Premises retained | Consequence for the other relationship |
|---|---|
| B supported on levels 0 and 1, plus $p=25/56$ | $0\le q\le2/7<p$. Both ends occur. |
| Same, with C also confined to the aligned levels | $1/56\le q\le2/7$. |
| Three marginals alone | No additional restriction on any one pair taken separately. |
| Three marginals plus $p=25/56$ | Every $q$ from $1/14$ through $2/7$ remains possible. BC may be a product. |
| Three marginals plus minimum odd weight | AB and BC determine each other. Neither is individually fixed. |
| Three marginals plus $p=25/56$ and minimum odd weight | BC is uniquely determined and entangled, with $q=2/7$. |

The interval claims are compatible. Confining B alone is a much weaker starting point than fixing all three marginal states. Under the latter conditions other constraints already limit $q$.

## 2. The same threshold restricts a second pair

Let $R$ be the middle plane on levels 0 and 1, lifted to the full space. On this plane $X=2RPR$ and $Y=2RQR$ are projections onto the spans of

$$
a_i=(|00i\rangle+|11i\rangle)/\sqrt2,\qquad b_i=S a_i
$$

respectively. Their overlap matrix is diagonal with entries $1/2,1/2,0,0$. For any state supported there the exact upper limit is

$$
q_{\max}(p)=
\begin{cases}
1/2 & 0\le p\le1/8,\\
(\sqrt p+\sqrt{3(1/2-p)})^2/4 & 1/8\le p\le1/2 .
\end{cases}
$$

For a proof, work with the unit Hilbert–Schmidt vector $\sqrt\rho$ and the projectors acting by left multiplication. Its angles to the ranges are $\arccos\sqrt{2p}$ and $\arccos\sqrt{2q}$. Their sum is at least $\arccos(1/2)$ by the triangle inequality and the largest overlap. This yields the upper limit. For $p\ge1/8$ take

$$
\sqrt{2p}\,a_0+\sqrt{1-2p}\,(2b_0-a_0)/\sqrt3 .
$$

For smaller $p$, a superposition of $b_0,b_2$ with respective squared amplitudes $8p,1-8p$ works. A superposition of $a_2,|012\rangle$ with weights $2p,1-2p$ always gives $q=0$.

With C also confined to its aligned plane, every vector in the restricted range of $X$ projects onto the $Y$ range with norm exactly half its own. The angle to the $Y$ range is then at most $\arccos\sqrt{2p}+\arccos(1/2)$, giving

$$
q_{\min}(p)=
\begin{cases}
0 & p\le3/8,\\
(\sqrt p-\sqrt{3(1/2-p)})^2/4 & p>3/8 .
\end{cases}
$$

The minus sign in the preceding $a_0,b_0$ construction attains the positive part. Below threshold mix the ray $(2a_0-b_0)/\sqrt3$ and $|010\rangle$ in appropriate proportions. Convexity fills each interval.

**Coincidence of thresholds.** Precisely when $p>3/8$, every compatible state has $q<p$ and, by the [earlier proof, section 4](COHERENCE_DISTINGUISHABILITY.md), $M\rho N\ne0$. For $p\le3/8$ a mixture of $(a_0+b_0)/\sqrt3$ and $|010\rangle$ allows $q=p$ with zero odd weight. Thus the same input condition that forces the distinction excludes equal pair scores, without supplying the value of $q$. The two conclusions share a cause in the constraints. This does not show that one physically produces the other.

The general problem of whether pair descriptions have a common extension is the quantum marginal problem. Related work includes [Johnson and Viola on compatibility](https://arxiv.org/abs/1305.1342) and [Kay, Kaszlikowski and Ramanathan on singlet monogamy](https://doi.org/10.1103/PhysRevLett.103.050501).

## 3. Why compulsory coherence alone is insufficient

Now retain the three marginals. Their supports imply the aligned binary block. On it the [preceding identity](COHERENCE_DISTINGUISHABILITY.md) gives

$$
\tau=\operatorname{Tr}(O\rho),\qquad
\|M\rho N\|_1=\frac{\sqrt2}{3}\tau,\qquad 1/28\le\tau\le9/28 .
$$

The scalar $\tau$ depends only on the AC marginal. Thus the magnitude of the coherence is equivalent here to one relational constraint on AC. It does not encode a full AB or BC state.

For any candidate pair having the required individual marginals, tensor it with the remaining single state. The result is compatible and necessarily has the required nonzero block. Even $\rho_A\otimes\rho_B\otimes\rho_C$ works, with $\tau=31/196$ and all three pairs independent. This rules out any general inference of pair correlation simply from the existence of this coherence.

The two scores even have independent ranges in this case. For a pair with single-site level-1 populations $a,b$, write $s$ for the $11$ probability. Positivity bounds its Bell score between $(\sqrt{1-a-b+s}\pm\sqrt s)^2/4$ using the minus and plus signs. The widest interval occurs at $s=\min(a,b)$. All combinations of the two intervals are attained by

$$
(3|000\rangle+2e^{i\theta}|110\rangle+e^{i\phi}|011\rangle)/\sqrt{14},\qquad
p=\frac{13+12\cos\theta}{56},\qquad q=\frac{10+6\cos\phi}{56}.
$$

At $\theta=0$, even the entire AB state is independent of $\phi$. Values $\phi=0,\pi$ give the same AB state and singles but $\tau=1/28,9/28$ and $q=2/7,1/14$ respectively. Their BC trace distance is $3/7$. This is the control for the reconstruction below.

## 4. At the reference minimum, the two complete pair states determine one another

The minimum is an added fact about the reference. There is no assumption that the world selects minima. For the three marginals put

$$
\delta=\tau-1/28,\qquad
|v\rangle=(2|10\rangle+|01\rangle)/\sqrt5,\qquad
|v_\perp\rangle=(|10\rangle-2|01\rangle)/\sqrt5
$$

on AC. The following identity follows by expanding the odd projector and using the two endpoint level-1 populations $4/14,1/14$,

$$
\delta=\tfrac54\langle v_\perp|\rho_{AC}|v_\perp\rangle
       +\tfrac14\langle11|\rho_{AC}|11\rangle.
$$

For $\delta=0$ positivity confines AC to the span of $00,v$. The singles then force $\rho_{AC}=(9|00\rangle\langle00|+5|v\rangle\langle v|)/14$. In particular the two diagonal probabilities fix the weights and the zero one-site off-diagonal entries eliminate coherence between the two rays.

The entire state can be written as a two-by-two block matrix with entries on B indexed by $00,v$. Write these blocks as $H,K,K^\dagger,L$. Taking the two partial traces gives

$$
\rho_{AB}=
\begin{pmatrix}
H+L/5 & 2K/\sqrt5\\
2K^\dagger/\sqrt5&4L/5
\end{pmatrix},\qquad
\rho_{CB}=
\begin{pmatrix}
H+4L/5&K/\sqrt5\\
K^\dagger/\sqrt5&L/5
\end{pmatrix}.
$$

The endpoint index is first in each display. Equivalently, on the occupied levels,

$$
\rho_{AB}=\begin{pmatrix}U&V\\ V^\dagger&W\end{pmatrix}
\quad\Longrightarrow\quad
\rho_{CB}=\begin{pmatrix}U+3W/4&V/2\\ V^\dagger/2&W/4\end{pmatrix}.
$$

Every block is fixed. The inverse also exists on this compatible family. There is no assumption of global purity or a privileged direction. For the maximum $\tau=9/28$, replacing $v$ by $(2|10\rangle-|01\rangle)/\sqrt5$ changes the off-diagonal ratio to $-1/2$. This follows by the same expansion, with $9/28-\tau$ equal to $5/4$ times the population of $(|10\rangle+2|01\rangle)/\sqrt5$ plus $9/4$ times the $11$ population.

### What this means for correlation and stability

Let $D$ denote half the trace norm of a difference and $C_{XB}=D(\rho_{XB},\rho_X\otimes\rho_B)$. At either endpoint,

$$
\tfrac14 C_{AB}\le C_{CB}\le\tfrac12 C_{AB}.
$$

To check this, subtract the product state on each side of the block identity. The difference has opposite diagonal blocks. Conjugating by the local sign matrix $Z$ flips the off-diagonal blocks. At the minimum the new difference is $3/8$ times the old one minus $1/8$ times its $Z$ conjugate. The triangle and reverse triangle inequalities prove both bounds. The maximum differs by a sign conjugation. At the minimum, tensor the AC density with $\rho_B$ to obtain zero on both sides. In the two-dimensional AC basis take the product of the diagonal weights with B and add a small traceless diagonal or off-diagonal correlation with B. These give exactly the two ratios. Thus any nonzero AB correlation requires BC correlation here, while the presence of either remains optional.

Call the block formula with coefficient $+1/2$ above $\mathcal L$. For every state with the three marginals,

$$
D(\rho_{CB},\mathcal L(\rho_{AB}))\le\min(1,4\sqrt\delta).
$$

Indeed the probability outside the allowed AC span is at most $4\delta$. The normalized projection onto the span has global distance at most $2\sqrt\delta$ by projecting a purification and using the pure-state overlap, then contracting under partial trace. The projected state satisfies the exact formula regardless of its singles. The formula is a trace-preserving completely positive linear map with two matrices $\operatorname{diag}(1,1/2)$ and $(\sqrt3/2)|0\rangle\langle1|$ on the endpoint. Contractivity and the triangle inequality give the estimate. If the estimate exceeds one use the trivial bound. The power of the square root is sharp. For the phase family at $\theta=0$ the squared prediction error is exactly $9\delta/14$. The coefficient 4 in the upper bound need not be optimal.

The block relation has the familiar mathematics of complementary amplitude-damping channels, as described by [Giovannetti and Fazio, Eq. 27](https://arxiv.org/pdf/quant-ph/0405110). Here it is obtained by tracing a single state in two ways. The algebraic inverse need not be a positive physical operation on arbitrary inputs.

## 5. How far can the distinction move while still requiring BC entanglement?

Now keep the three marginals and $p=25/56$. This assumes the original AB relationship and leaves BC open. Saturating the AB upper limit in section 3 forces the full AB density

$$
\rho_{AB}=(|d\rangle\langle d|+|01\rangle\langle01|)/14,\qquad d=3|00\rangle+2|11\rangle.
$$

The AB level $10$ has zero weight, the $00,11$ minor is rank one, and the remaining off-diagonal entries vanish by the singles. Any extension has a Gram representation with formal vectors $X_i,Y_i$ at C levels $i=0,1$, corresponding to the terms $d$ and $01$, with common prefactor $1/\sqrt{14}$. The Gram vectors are a factorization of a positive matrix. They add no physical participants. The two lists have squared norms summing to one separately. Let $w=\|X_1\|^2$ and $r=\operatorname{Re}\langle X_0,Y_1\rangle$. Then $\|Y_1\|^2=1-13w$ and $\|Y_0\|^2=13w$ by the C marginal. Direct contraction gives the exact joint region

$$
56q=10-18w+6r,\qquad 28\tau=5-8w-4r,\qquad
0\le w\le1/13,\qquad r^2\le(1-w)(1-13w).
$$

Every point occurs by taking real $X_0,Y_1$ with the specified norms and inner product, and $X_1,Y_0$ on two mutually orthogonal directions perpendicular to those vectors. At $\tau=1/28$ the only possibility is $w=0,r=1$. Thus the held-out BC score is $2/7$. The full BC state follows from section 4, and every entry of the joint state is fixed. By contrast $\rho_{AB}\otimes\rho_C$ gives $q=61/392$ and independent BC when only nonzero coherence is demanded.

### Exact interval for a separable completion

The BC diagonal multiplied by 14 is $(9(1-w),9w,4+9w,1-9w)$. The real part of its $00,11$ entry in the same units is $3r$. For a separable BC the partial transpose must be positive by the [Peres criterion](https://arxiv.org/abs/quant-ph/9604005). Its $01,10$ minor requires $r^2\le w(4+9w)$. The two bounds on $r^2$ meet at

$$
w_*=(9-\sqrt{77})/4,\qquad r_*=\sqrt{w_*(4+9w_*)}.
$$

Both extrema of $5-8w-4r$ subject to the two bounds occur at the meeting point. On the increasing branch the derivative of $\sqrt{w(4+9w)}$ exceeds 2, and on the decreasing branch the derivative of $\sqrt{(1-w)(1-13w)}$ is less than $-2$. A separable BC is therefore possible precisely on the interval

$$
\frac{5-8w_*-4r_*}{28}\le\tau\le\frac{5-8w_*+4r_*}{28},
\qquad\text{approximately }[0.0905676165,0.2344272960].
$$

To see sufficiency use the Gram construction above at the two ends. Write the actual BC diagonal as $a,b,c,d$. Only the $00,11$ coherence and its adjoint survive, of value $\pm\sqrt{bc}$. Average the unnormalized product projectors with vectors

$$
(\sqrt a|0\rangle+\zeta\sqrt c|1\rangle)\otimes
(|0\rangle\pm\bar\zeta\sqrt{b/a}|1\rangle)
$$

over the three cube roots of unity and add $(d-bc/a)|11\rangle\langle11|$. This gives the required separable BC. Convex mixtures of the two joint states attain the whole interval. Inside it an entangled BC can also occur, as shown by varying $\phi$ at $\theta=0$ in section 3. The nonzero $00,11$ entry and zero $01$ population give a negative partial transpose minor. Outside it every compatible BC is entangled. The reference $\tau=1/28\approx0.035714$ lies strictly below this interval. Thus an exact extremum is unnecessary to force entanglement when the other stated premises are retained.

## 6. Reproduction and limits

Use the two commands in this directory with Python and NumPy. No network, external input or AI is needed.

~~~sh
python3 -B coherence_distinguishability.py
python3 -B relational_constraint.py
~~~

The parent replay passed with maximum residual $1.78\times10^{-15}$. The new [script](relational_constraint.py) has SHA-256 `ca23edeb90ae6627d6ea5fb8282e263106d9bfbb6c90bc679aef5b336ad163b4`. Python 3.12.16 and NumPy 2.3.5 were used with seed 16122697 and absolute tolerance $10^{-10}$. The first full run passed.

~~~text
Independent score combinations 68, product control and opposite sign
Two edges, complex mixed states 128, operator basis 32, ratios 1/4 and 1/2
Near-boundary comparisons 96, including 48 fixed AB phases
Support-only score grid 104, both limits and unaligned zero controls
Fixed AB region 198, separable BC interval [0.0905676165, 0.2344272960]
Maximum absolute residual 7.11e-15
PASS
~~~

The region and separability analysis in section 5 extend the initial controls. One related script check uses the same two-vector construction on AB. After exchanging B labels 0 and 1, the AB support becomes the span of $00$ and $(2|10\rangle+3|01\rangle)/\sqrt{13}$. The same partial-trace computation then recovers AC from the relabeled BC by the block formula with off-diagonal ratio $2/3$ and population ratio $4/9$, throughout the fixed AB family. No operation on B is presumed.

These are finite-dimensional compatibility results. The proofs establish the scope and the computing checks test their implementation. No experimental observation, general physical law or independent scientific certification is claimed.

**Implication for initiation.** A quantitative constraint can make one relationship informative about another without any time order. It can also preclude a whole class of second relationships. The unchanged joint state still satisfies every condition. Explaining why a particular value must hold, and why an actual participant must use the distinction, remain separate questions.
