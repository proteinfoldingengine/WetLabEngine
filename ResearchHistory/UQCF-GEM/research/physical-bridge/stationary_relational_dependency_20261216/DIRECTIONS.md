# Do the existing relationships require a third global eigenspace with a local direction?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Count theorem](COUNT_THEOREM.md) · [Earlier sector test](SECTORS.md) · [Gap bounds](DIRECTION_BOUNDS.md) · [Checks](matched_checks.py) · [Results](matched_checks.txt)

**No. Two global eigenspaces can account for all the local directional information the present constraints require.** In the 33-site model, three would force a mismatch with at least one constituent. The existing relationships allow two, three or four. Even the complete global spectrum, both group states and the full distribution of site occupations can agree across all three cases. Each case can have nonzero dependence between the groups.

A simple way for the two-level explanation to fail is for one global eigenray to leave a weak but nonzero local preference. Below a precise strength, two contributions cannot balance each other and still produce the known local preference. This gives a test on one eigenray without specifying its orientation. Its premise does not follow from the existing data.

## 1. What is inherited and what is counted?

The [33-site reduction](CONSISTENCY.md#1-inputs-and-result) starts with the specified diagonal site states and 31 equalities within two groups. Each group has a two-dimensional support. In its local eigenbasis the group density is respectively

$$
A=\operatorname{diag}(b,a),\qquad B=\operatorname{diag}(a,b),
\qquad a=8/67,\quad b=59/67,\quad r=b-a=51/67 .
$$

We use no additional constraints on total excitation number, sector weights, purity, connections between groups or physical processes. The mathematics below works for every $0<a<1/2$ with $b=1-a$. This generalization removes dependence on a particular numerical occupation profile while retaining the equality of the two local spectra. If even the local data are dropped, the examples remain counterexamples to universal necessity. The three-level threshold itself need not survive unequal group spectra.

Resolve the joint state on the tensor product of the two marginal supports. Count one projector $V_s$ per distinct eigenvalue of the joint state, keeping degenerate eigenspaces whole. A level retains local direction if its projector divided by its rank reduces to a matrix with unequal eigenvalues on a group. A scalar reduction has no preferred axis, even when the original global ray is unique. A mismatch means the reduction and that group's density do not commute. A direction need not be a new axis relative to other levels.

The [count theorem](COUNT_THEOREM.md) shows the count $N$ is identical on the two groups and gives the equivalence

$$
N=2\quad\Longleftrightarrow\quad
\text{all levels align on both sides}\quad\Longleftrightarrow\quad
C=P\rho Q=0,
$$

where $P$ spans $00,11$ and $Q$ spans $01,10$ in the marginal eigenbases. The count includes the kernel once if present. The three matched examples in section 2 have no kernel on the four-dimensional space, so either counting convention gives the same answer.

**Why two can suffice.** The product $A\otimes B$ preserves the internal information and has two directional rays and one locally scalar double level. More generally [every compatible joint spectrum](SPECTRA.md#2-constructing-a-completion-with-zero-coherence) has an aligned realization with these marginals. The [entangled examples](SECTORS.md#5-what-the-existing-assumptions-leave-open) establish that even entanglement on all 528 site pairs can coexist with $N=2$. The next comparison also rules out degeneracy, independence and missing global eigenvalues as necessary explanations of the two-level case.

## 2. Three states with the same global and local eigenvalues and all the same occupation probabilities

Use basis order $00,01,10,11$. Let $X$ exchange the two local basis vectors, $Z=\operatorname{diag}(1,-1)$, and write $ZX$ for $Z\otimes X$ and likewise for the other products. Define

$$
d=a/2,\quad D=\operatorname{diag}(d,d+r,d,d),\quad
0<e<d,\quad h=\frac{\sqrt{r^2+4e^2}-r}{2},\quad \ell=\sqrt{rh/2}.
$$

These parameter choices construct witnesses. They are not requirements on the admissible state. The following states are alternatives, with no transformation between them.

| Joint state | Directional levels | Mismatches on A | Mismatches on B |
|---|---:|---:|---:|
| $\rho_2=D+e\,XX$ | 2 | 0 | 0 |
| $\rho_3=D-h\,XX+\ell(ZX+XZ)$ | 3 | 3 | 3 |
| $\rho_4=D+e\,ZX$ | 4 | 0 | 4 |

Each added product has zero diagonal and vanishing partial traces. Thus all three have the exact same group densities and the same four joint diagonal entries. The four logical basis vectors expand on disjoint sets of site strings in the inherited occupation basis. Every joint occupation probability is therefore the same across the three states. The 17 possible left patterns and 18 possible right patterns give 306 strings with nonzero weight. All other strings have zero weight. The common $00$ probability $d$ differs from the product value $ab$, so the groups are dependent in all three states.

**Exact spectrum.** Since $e^2=h(r+h)$, we have $0<h<e<d$. For each state the characteristic polynomial of $\rho_j-dI$ is

$$
(x^2-e^2)(x+h)(x-r-h).
$$

For $\rho_2$ the two planes P and Q give the two quadratic factors. For $\rho_4$ the two values of the left index give them in reversed order. For $\rho_3$ set $p_\pm=(|00\rangle\pm|11\rangle)/\sqrt2$ and $q_\pm=(|01\rangle\pm|10\rangle)/\sqrt2$. The vector $p_+$ has shifted eigenvalue $-h$. On $p_-,q_+,q_-$ the shifted matrix is

$$
\begin{pmatrix}
h&2\ell&0\\
2\ell&r/2-h&r/2\\
0&r/2&r/2+h
\end{pmatrix}.
$$

Expansion using $2\ell^2=rh$ gives the remaining factor $(x^2-e^2)(x-r-h)$. Thus the four eigenvalues $d-e,d-h,d+e,d+r+h$ are positive, simple and sum to one. Entropy, purity and the total quantum mutual information between the groups agree automatically. The proof does not require a predetermined value of any of those quantities.

**Exact counts.** In $\rho_2$ the two distinct balanced eigenrays $p_\pm$ both reduce to $I/2$ locally. The two Q rays retain opposite preferences along the local axes. In $\rho_3$ the eigenray $p_+$ has no local direction. The off-block entries $L=M=\ell$ give a mismatch on both sides by the [second-moment identity](SECTORS.md#2-a-necessary-and-sufficient-test-using-a-single-state), forcing at least three mismatches on each. In $\rho_4$ the four eigenrays are product vectors with definite left index. The off-diagonal entries $\pm e$ of the two right-side blocks make every right eigenray misaligned. This proves the table throughout the parameter interval.

**Numerical example.** At $a=8/67$ and $e=0.01$ all three have eigenvalues approximately $(0.04970149,0.05957014,0.06970149,0.82102687)$. With eigenrays ordered by those eigenvalues, the differences between their two reduced eigenvalues on either side are

| State | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| $\rho_2$ | 0 | 0.999655 | 0 | 0.999655 |
| $\rho_3$ | 0.858359 | 0 | 0.873525 | 1.000000 |
| $\rho_4$ | 1 | 1 | 1 | 1 |

Zeros follow from symmetry. Nonzero entries are rounded. The last gap of $\rho_3$ is slightly below one.

## 3. What one eigenspace could establish

For one side let $g_s$ be the eigenvalue difference of the **unnormalized** reduction of $V_s$. This is the normalized gap multiplied by the level's rank. For a simple eigenray it is just the gap used in the table. If only two levels $i,j$ are directional then their traceless reductions must cancel by completeness. The marginal is the eigenvalue-weighted sum of those reductions, so

$$
g_i=g_j=\frac{r}{|\lambda_i-\lambda_j|}\ge r .
$$

Hence **one level with $0<g_i<r$ forces a third**. Unequal nonzero gaps of two levels would also suffice. Neither test compares axes. For our local data the single-level cutoff is $51/67\approx 0.76119$. The example $\rho_3$ shows the weak gap is sufficient and can be absent even with three directional levels.

The [bounds and controls](DIRECTION_BOUNDS.md) establish that for a single simple ray this cutoff is sharp if only its gap and the given marginals are used. Every gap from $r$ through one has an aligned example. The proof also separates an excluded eigenspace at zero weight from three **positive** directional levels. One weak direction alone can force the former count without forcing the latter.

## 4. Implication for the thesis

The local data fix a net preference in each constituent. Two opposite contributions of equal strength can produce that net preference because their global eigenvalues differ. The unresolved information is how individual global eigenspaces divide the local preference among themselves. The full spectrum and even nonzero total correlation leave that division open.

For the specific inherited weights the [earlier cross-pair result](LOCAL_RAYS.md) applies whenever $N\ge3$. All 272 cross pairs must then show a mismatch, including every one of their four eigenrays on at least one side. This is a constraint within a single state. The model gives no necessity for the third directional level, a physical initiation event or an arrow of time.

The next question is whether a separately justified relationship already present in the model can exclude the equal-strength pair. One target is any invariant that bounds a nonzero single-level gap below the marginal gap. The two-level examples prove that the 31 equalities and the local states alone cannot imply such a bound. Even adding the particular spectrum and occupation data in section 2 leaves an aligned state available. Other joint data may exclude alignment, as the [sector-weight test](SPECTRA.md#4-if-the-sector-weight-is-also-fixed) shows.

## 5. Reproduction and scope

[Parent study](https://github.com/proteinfoldingengine/WetLabEngine/commit/051397328af0cf39a6c59af7cf483e5932796723) · [Count script](count_checks.py) · [Count output](count_checks.txt) · [Matched examples](matched_checks.py) · [Matched output](matched_checks.txt)

Run both files in this directory. The recorded run used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0.

```sh
python -B count_checks.py
python -B matched_checks.py
```

The count checks include 266 states and independent changes of local basis. The matched tests verify the characteristic polynomial symbolically, sample 205 triples over five local spectra, check the 33-site distribution at the example point, test 255 aligned examples for sharpness, and include 128 general matrices with 64 rank-three cases. Different suites can overlap. Tolerances apply to finite checks only. An arbitrarily small nonzero gap or eigenvalue splitting may be numerically unresolved. The exact arguments above determine the thresholds.
