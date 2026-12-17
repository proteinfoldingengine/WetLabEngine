# How far can a forced overlap go?

UQCF-GEM · December 16, 2026 · Exploratory mathematics, pending independent scientific review

[Question and disclosed prior reasoning](OVERLAP_RECURSION_QUESTION.md) · [Parent calculation](RELATIONAL_CONSTRAINT.md) · [Python checks](overlap_recursion.py)

**The reference closes a triangle. A single inferred pair does not force a new connection.** Holding the three individual states fixed, any two of three particular extremal conditions force the third. Retaining only the resulting BC pair allows A to be entirely independent. With more sites, the same equality can be used repeatedly inside any component of already supplied equalities. An independent completion across components always exists under the hypotheses below.

## 1. What is passed on?

Keep the four-level Bell targets on AB and BC and the AC exchange-odd weight $\tau$. Their scores are $p,q,\tau$ as in the parent. No Bell target on AC enters this test. The reference is $(3|000\rangle+2|110\rangle+|011\rangle)/\sqrt{14}$. The single-site densities are diagonal with entries $(10,4,0,0)/14$, $(9,5,0,0)/14$ and $(13,1,0,0)/14$.

Two premises in the parent have different consequences.

- With only the middle support and $p>3/8$, the prior bound gives $q<3/8$. Indeed the upper envelope $(\sqrt p+\sqrt{3(1/2-p)})^2/4$ decreases strictly to the right of $3/8$, where it equals $3/8$. That same sufficient condition cannot be passed on.
- With the three individual states, $p=25/56$ **and** $\tau=1/28$ force $q=2/7$. The AC minimum is an independent premise in this inference. Nonzero coherence alone does not supply it.

Although $2/7<3/8$, it saturates the BC maximum imposed by the individual states. Test that stronger fact by retaining even the full BC density and releasing the two earlier pair conditions.

## 2. An exact stopping example

In the original notation let $e=3|00\rangle+|11\rangle$. The forced BC state is

$$
\rho_{BC}=\big(|e\rangle\langle e|+4|10\rangle\langle10|\big)/14.
$$

The state $\rho_A\otimes\rho_{BC}$ preserves the singles and this entire pair. It gives $p=55/392$ and $\tau=31/196$. Both AB and AC are products. Conversely, every pure state

$$
(3|000\rangle+2e^{i\theta}|110\rangle+|011\rangle)/\sqrt{14}
$$

has the same BC and singles, with $56p=13+12\cos\theta$ and $28\tau=5-4\cos\theta$. Thus each remaining scalar, considered separately, still covers its full single-site range. The ranges follow from the parent bounds. Their **joint** choices are restricted.

To see the restriction, rename B levels 0 and 1 in the mathematics, writing B′. The forced B′C support has logical basis $|00\rangle,(3|10\rangle+|01\rangle)/\sqrt{10}$. Call the corresponding coordinate K. It is a description of occupied support, with no additional physical system. Every compatible state is represented by a density on AK with excitation probabilities $4/14,10/14$. Put $t=14\Pr_{AK}(11)$ and $y=14\operatorname{Re}(\rho_{AK})_{01,10}$. Taking the indicated partial traces gives

$$
56p=13-9t/5+6y/\sqrt{10},\qquad
28\tau=5-t/5-2y/\sqrt{10},\qquad 0\le t\le4.
$$

Therefore $23/70\le p+3\tau/2\le1/2$. Both endpoints occur. Use the reference for the upper end and a diagonal AK density with entries $(4,6,0,4)/14$ for the lower. In particular, reinstating maximal $p$ forces minimal $\tau$.

## 3. Why two extremal edges always force the third

With the B′ notation, the single excitation probabilities $n_i$ are $(4,9,1)/14$. The reference is

$$
|W\rangle=(2|100\rangle+3|010\rangle+|001\rangle)/\sqrt{14}.
$$

Define $F_i=|0\rangle\langle1|_i$ on the occupied binary planes and $u_i=F_i\sqrt\rho/\sqrt{n_i}$. These are unit Hilbert–Schmidt vectors. They compare amplitudes in a fixed density, without an assumed physical lowering event. Write $z_{ij}=\sqrt{n_i n_j}\operatorname{Re}\langle u_i,u_j\rangle$ and $d_{ij}=\Pr(11)$ on the pair. In this notation B means B′. For AB and BC the original Bell score obeys

$$
4p_{ij}=n_i+n_j-2d_{ij}+2z_{ij}.
$$

Consequently its upper bound $(\sqrt{n_i}+\sqrt{n_j})^2/4$ is attained exactly when $u_i=u_j$. Indeed equality requires $d_{ij}=0$ and equal vectors. Conversely equal vectors already give $F_i F_j\sqrt\rho=0$ since $F_i^2=0$. These maxima are $25/56$ and $2/7$. Equality confines the pair to $00$ and the ray proportional to $\sqrt{n_i}|10\rangle+\sqrt{n_j}|01\rangle$. The diagonal singles fix their mixture.

For AC, $2\tau=n_A+n_C-2d_{AC}-2z_{AC}$. Positivity gives $z_{AC}\le\sqrt{(n_A-d_{AC})(n_C-d_{AC})}$. Hence

$$
2\tau\ge(\sqrt{n_A-d_{AC}}-\sqrt{n_C-d_{AC}})^2\ge(\sqrt{n_A}-\sqrt{n_C})^2.
$$

The last inequality is strict for $d_{AC}>0$ because the two occupations differ. Thus $\tau=1/28$ is equivalent to $u_A=u_C$. This equivalence for the odd weight would need modification for equal occupations.

**Each extremal condition is now an equality of two vectors.** Any two imply the third by transitivity. All double occupations vanish. Total mean occupation is one, which excludes the vacuum, and the vector ratios fix the one-excitation ray. The only compatible joint state is the pure reference, even if mixed states were allowed. Its extension to any ordinary additional tensor factor D must be $|W\rangle\langle W|\otimes\sigma_D$ by positivity on the rank-one ABC support. Holding the entire reference fixed leaves no correlation with D.

The block rules are consistent with the same result. A saturated edge from larger occupation $i$ to smaller $j$ gives $\rho_{jk}=L_s(\rho_{ik})$ for the spectator $k$, with $s=\sqrt{n_j/n_i}$. Tracing the two support rays gives

$$
L_s\begin{pmatrix}U&V\\ V^\dagger&W\end{pmatrix}
=\begin{pmatrix}U+(1-s^2)W&sV\\sV^\dagger&s^2 W\end{pmatrix}.
$$

The amplitude ratios obey $(2/3)(1/2)=1/3$. This is consistency between descriptions of one state. Repeatedly applying a channel to a physical system would introduce dynamics.

## 4. How much survives away from equality?

Let $\alpha=\arccos((56p-13)/12)$ and $\beta=\arccos((56q-10)/6)$. By the score identity and $d_{ij}\ge0$, these upper-bound the respective angles between the unit vectors, using the real part of the inner product. The triangle inequality and the AC identity give

$$
\tau\le\frac{5-4\cos(\min\{\pi,\alpha+\beta\})}{28}.
$$

For $\alpha+\beta\le\pi$ this bound is sharp. Give the A and C terms of the relabeled reference phases $\alpha$ and $-\beta$, respectively. At $p=25/56$ this reduces to $\tau\le(5-16q)/12$. Thus a quantitative constraint survives small departures from the maxima. No new cutoff is chosen.

## 5. Can the rule work beyond three levels?

Consider a separate mathematical control with binary sites, positive diagonal occupations summing to one, and a set of given equalities $u_i=u_j$. Equality forces all pairs in each connected component. Conversely for each component G let $|w_G\rangle=\sum_{i\in G}\sqrt{n_i}|1_i\rangle$ with a single occupied site in each basis ket. Use the product over components of

$$
|w_G\rangle\langle w_G|+\left(1-\sum_{i\in G} n_i\right)|0_G\rangle\langle0_G|.
$$

It realizes exactly the given singles and all within-component equalities. Every cross-component pair is a product. This proves that the rule cannot bridge an absent connection under these premises. It makes no universal claim about different constraints.

A synchronous inference pass joins endpoints already linked by two known equalities. After $k$ passes all original path distances through $2^k$ are covered. The pass count measures the proof algorithm, with no physical time or preferred order. On the 33-site path, the 32 input edges imply 496 further pairs across five passes. Deleting the central edge separates 16 and 17 sites, so all 272 cross pairs admit simultaneous independence. These larger paths are supplied tests. They are not extensions preserving the pure three-site reference.

Related work establishes reconstruction of W states from tree marginals in [Wu et al. (2014)](https://doi.org/10.1103/PhysRevA.90.012317) and entanglement transitivity on arbitrary-size trees in [Tabia et al. (2022)](https://arxiv.org/abs/2203.08023). Here the specific question is what information survives when the antecedent conditions are released.

## 6. Optional AC Bell score

For comparison only, call the AC score with the same four-level Bell convention $r$. This is a different quantity from the inherited odd weight. With BC fixed as in section 2, put $s=t/14$ and $x=\operatorname{Re}(\rho_{AK})_{00,11}$. The equal 00 and 11 populations are $s$, so $|x|\le s\le4/14$. Direct contraction gives

$$
4r=9/14+s/5+2x/\sqrt{10},\qquad
\frac{49-4\sqrt{10}}{280}\le r\le\frac{49+4\sqrt{10}}{280}.
$$

At $s=4/14$ choose $x=\pm s$ and all other off-diagonals zero except its adjoint. Both bounds occur. Retaining only the inferred interval and the singles cannot restrict the original scores further. Even $r=9/56$ exactly permits independent phases on the $110$ and $011$ amplitudes of the original reference and hence the complete rectangle of separate $p,q$ ranges.

## 7. Reproduction and limits

Run in this directory with Python 3 and NumPy.

~~~sh
python3 -B coherence_distinguishability.py
python3 -B relational_constraint.py
python3 -B overlap_recursion.py
~~~

The first two scripts reproduced with maximum absolute residuals of 1.78e-15 and 7.11e-15. New checks used Python 3.12.16, NumPy 2.3.5, seed 16122698 and tolerance 1e-10. The first new run stopped at the isolated-pair check because the generic numeric comparator subtracted Boolean arrays. The original failing expression was `check("one tight", np.abs(scores(separate)[:3]-target)<tol, np.arange(3)==h)`. NumPy raised TypeError for Boolean subtraction. The corrected check uses exact array equality with the same expected mask. No scientific input, tolerance or conclusion changed. Two complete replays then agreed byte for byte. After clarifying the printed cross-pair label, two final runs also agreed. Script SHA-256 is 84e4699579e8d81ce11e34b3b875a330ce6fe329d546b7c20f4bea9f11e21843.

~~~text
Reference, 3 support intersections, 3 isolated pairs, 289 phase controls
384 complex mixed support cases, both joint and diagnostic endpoints
561 sharp angle cases, 256 full-rank mixtures, 256 support-only bounds
Path 9, cut None, newly inferred pairs [7, 11, 10], cross pairs not forced 0
Path 9, cut 3, newly inferred pairs [5, 4], cross pairs not forced 20
Path 17, cut None, newly inferred pairs [15, 27, 42, 36], cross pairs not forced 0
Path 17, cut 7, newly inferred pairs [13, 20, 16], cross pairs not forced 72
Path 33, cut None, newly inferred pairs [31, 59, 106, 164, 136], cross pairs not forced 0
Path 33, cut 15, newly inferred pairs [29, 52, 80, 64], cross pairs not forced 272
Pure extension control, all 1024 five-site graphs and 10240 pairs
Maximum absolute residual 1.07e-14
PASS
~~~

The five-site sweep explicitly constructs mixed product completions and checks every pair. Longer paths use the single-excitation constraint kernel as a separate check of reachability. “Not forced” in the output means all cross pairs can be products simultaneously. It does not imply that every arbitrary combination is feasible.

**Implication for the Genesis Pin.** Existing relationships can force other relationships through compatibility. The key unresolved input is why a second independent relationship would have to connect an otherwise separate component. All established constraints can hold in an unchanged state. No experiment, independent certification or necessity for a physical event is claimed.
