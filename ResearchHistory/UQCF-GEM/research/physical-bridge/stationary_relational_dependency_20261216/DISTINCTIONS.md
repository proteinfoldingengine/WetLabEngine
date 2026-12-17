# Do identifiable distinctions exhaust the available directions?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Previous capacity test](CAPACITY.md) · [Dependence bound](SHARING.md) · [Checks](distinction_checks.py) · [Results](distinction_checks.txt)

**No.** An alternative can have a distinct signature that no mixture of the other alternatives reproduces, while two mixtures with disjoint supports give exactly the same signature. In the example below this happens on both sides of a shared constituent. Neither ordinary nor conditional dependence between the outer systems is required. The exact quantum criterion is whether the relationship distinguishes all mutually orthogonal states that satisfy a particular consistency condition.

## 1. What identification can mean

An abstract list of different names has no intrinsic linear structure. We use equality of conditional states in a diagonal model and the linear structure of density operators in the general finite-dimensional quantum test. Both comparisons are invariant under consistent changes of basis. Subsystems and ordinary quantum composition remain supplied. The negative answer needs only one valid counterexample, without a law prescribing a dimension, encoding, purity, occupation, or interaction.

For a diagonal relationship AB let $T_i$ be the probability distribution on A associated with alternative i of B. The response matrix T has these columns.

1. Distinct columns distinguish alternatives at the level of their distributions.
2. A vertex of their convex hull cannot be reproduced by a probability mixture of the others.
3. Full column rank distinguishes **every pair of different probability mixtures** on B.

To prove the third statement, any vector h in the kernel sums to zero because every column sums to one. The positive and negative parts of a nonzero h have equal mass. Normalize them separately to obtain probability distributions with disjoint supports and the same image. Conversely any collision of mixtures supplies a nonzero kernel vector. Thus full column rank, affine independence of the normalized columns and uniqueness of all mixture weights are equivalent. Distinct vertices alone do not give any of these properties.

Perfect discrimination of every alternative in one trial is stronger. A test returning the exact label with certainty supplies a linear left inverse on the response columns, hence independence. Even that does not imply spanning a larger ambient space. The relevant question for the [previous k test](CAPACITY.md#4-distinct-alternatives-versus-independent-variations) is injectivity on the allowed variations of B.

## 2. Exact example with five individually irreducible alternatives

Let $p=(8,9,10,11,12)^\mathsf{T}/50$, $D=\operatorname{diag}(p)$ and let e be a row of five ones. Use

$$
X=\begin{pmatrix}6&2&-5&-5&2\\0&6&4&-4&-6\end{pmatrix},\qquad
Y=\begin{pmatrix}14&-11&4&4&-11\\0&8&-12&12&-8\end{pmatrix},
\qquad U=X-(Xp)e,\qquad V=YD^{-1}/5 .
$$

Then $Up=Vp=0$ and $UDV^\mathsf{T}=0$. Both planar point sets are strictly convex pentagons. The oriented determinants of every triple in cyclic order have minimum 48 for U in order $(1,2,3,4,5)$ and $5090/27$ for V in order $(1,4,2,5,3)$. Thus every point is a vertex. For a matrix Q let $E(Q)$ append one row equal to minus the column sums. Use column vectors $a=(28,24,20,16,12)^\mathsf{T}/100$ and $c=(45,33,22)^\mathsf{T}/100$. Define

$$
T(t)=ae+\frac{1}{1000}E\left(\begin{bmatrix}U\\tV\end{bmatrix}\right),
\quad S=ce+\frac{1}{1000}E(V),\qquad 0\le t\le1 .
$$

These are normalized strictly positive profiles, as follows by checking the two endpoints. Every single-system spectrum is nondegenerate and fixed. B's five alternatives are its own spectral rays. Both T and S distinguish them even by the ordered eigenvalues of the conditional densities. Projection onto their first two coordinates proves the vertex property throughout. The parameter t indexes compatible descriptions, with no physical evolution implied.

At $t=0$, T has rank three. A concrete ambiguity is

$$
\frac{14T_1+4T_3+4T_4}{22}=\frac{T_2+T_5}{2}.
$$

The left and right distributions on B share no alternative. No single column is redundant. S also has rank three with five distinct vertices. Its own disjoint mixture ambiguity follows by section 1.

Use the positive diagonal density specified by $P(a',i,c')=p_i T_{a'i}(t) S_{c'i}$. It is conditionally independent by construction. Its unconditioned outer deviation is

$$
T(t)D S^\mathsf{T}-ac^\mathsf{T}=
\frac{1}{10^6}E\left(\begin{bmatrix}U\\tV\end{bmatrix}\right)D E(V)^\mathsf{T}.
$$

At zero the deviation vanishes. Both AB and BC are genuinely informative and individually distinguish every B alternative. The two variations carried by BC occupy precisely the two directions left free by AB. More generally two centered response row spaces of ranks $r_A-1,r_C-1$ must be orthogonal under the p-weighted inner product for a classical Markov completion to have independent outer systems. This gives $r_A+r_C\le n+1$ for n positive alternatives. With at least three distinct alternatives all vertices on both sides, each rank is at least three. Five is the smallest n allowing this particular classical example of simultaneous independence.

## 3. When is dependence forced?

The exact determinant is

$$
\det T(t)=\frac{1508531}{14850000000000}t^2.
$$

For every $t>0$, T distinguishes every mixture. The [diagonal capacity formula](CAPACITY.md#4-distinct-alternatives-versus-independent-variations) gives $k=0$ instead of two. Since BC is nonproduct, **every** compatible completion, including a quantum one, satisfies $I(A:C)+I(A:C\mid B)>0$. At zero the constructed completion has both terms zero. The individual states, BC relationship and five identifiable vertex labels are unchanged throughout. The full AB relationship varies.

This is a qualitative change in exact linear dependence. The outer deviation in the displayed completion is proportional to t. Its mutual information tends continuously to zero while the conditional term remains zero. Exhaustion alone cannot supply a universal minimum strength, a discontinuous physical event or a reason for BC to exist.

## 4. General quantum criterion without a selected list of alternatives

Use the [recovery criterion](CAPACITY.md#2-what-capacity-means-in-this-test) derived from [Hayden, Jozsa, Petz and Winter, equation 11](https://arxiv.org/pdf/quant-ph/0304007). For the given AB state $\sigma$ let $s=\operatorname{Tr}_A\sigma$ and work on its B support. Define

$$
R(X)=\sqrt{\sigma}\,[I_A\otimes s^{-1/2}Xs^{-1/2}]\,\sqrt{\sigma},
\qquad F=\operatorname{Tr}_A R,\quad G=\operatorname{Tr}_B R.
$$

These maps are positive and trace preserving on the support. They depend on AB only. We use them as algebraic tests. A B density P is called fixed here if $F(P)=P$. This is an identity, without a persistence or maintenance requirement. Let $\mathcal K$ consist of Hermitian X with $F(X)=X$ and $G(X)=0$, and $k=\dim_{\mathbb R}\mathcal K$.

**Criterion.** The following statements are equivalent.

- $k>0$.
- Two distinct fixed B densities have identical G images.
- Two fixed B densities with orthogonal supports have identical G images.

**Proof.** Differences of distinct fixed densities with equal images lie in the kernel above. Conversely let $0\ne X\in\mathcal K$. It is traceless because G preserves trace. Write its positive and negative parts as $X=P-Q$, with $PQ=0$ and equal nonzero trace. Positivity and trace preservation give $X=F(P)-F(Q)$ with unchanged total trace of the two positive terms. Test this equation against the projector onto the positive support of X. The left side is $\operatorname{Tr}P$, the largest value the right side could attain. Hence $F(P)$ is supported entirely there and $F(Q)$ entirely outside. The two blocks of the equation give $F(P)=P$, $F(Q)=Q$. Normalize by the common trace. The G images agree since $G(X)=0$.

This is an exact test on the first relationship. It does not assume an encoding or a numerical capacity. The orthogonal alternatives are mathematical witnesses in the support. They need not be the actual marginal s or constitute a record accessible to a physical participant. Their shared G image need not be the actual A marginal. The [small perturbation construction](CAPACITY.md#3-sharp-consequences) uses their difference to preserve both given single states.

## 5. Reproduction

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/ce4c25dba63951b20e949a542decede0dec66b3e) · [Script](distinction_checks.py) · [Output](distinction_checks.txt)

Run `OPENBLAS_NUM_THREADS=1 python -B distinction_checks.py` in this directory with NumPy, SymPy and [capacity_checks.py](capacity_checks.py). The parent replay matched. Exact arithmetic checks all triple orientations, positivity, fixed marginals, ranks, the polynomial determinant and the disjoint mixture identity. Numerical checks take 72 fixed differences in three rotated quantum examples, split them into orthogonal densities, and verify both fixed conditions and equality of the images. The exact proof determines the rank near zero. A finite-precision tolerance cannot distinguish every small positive t from zero.
