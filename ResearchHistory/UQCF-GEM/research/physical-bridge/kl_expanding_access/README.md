# When a new record changes an old distinction

15 December 2026 · Genesis Pin · Research result for independent review · Physical bridge NOT_DERIVED

**A new distinction need not disturb every existing reader.** A separate fresh bit can coexist with every old readout. Even a new record about the old chart can leave its entire reduced quantum channel unchanged. The decisive condition in this experiment is whether the new record separates alternatives whose interference an old reader uses.

**A result without a storage ceiling.** In the inherited two-leaf correction model, if the history of which leaves changed cannot be recovered perfectly after resolving the terminal chart, some opposite-leaf preparation can affect a local singleton probability. Leaf exchange gives influence in both directions under the same operation. This remains true with arbitrarily many auxiliary states. Conversely, a perfect independent record of those histories removes all four of the specific interference signals in the proof. Other forms of influence can remain.

## What changed from the previous experiment?

The [three-versus-four study](https://github.com/proteinfoldingengine/WetLabEngine/blob/454e029478437924b4d94fa3b51a681722e5d3a9/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_reciprocal_influence/LEAVES.md) assumed a bound on auxiliary dimension. The [three-leaf follow-up](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7755845089) pursued that bound at a larger size. Here the number of leaves stays at two and the record space can grow freely. We ask which old operations remain effective.

Each leaf has singleton values 1 and 2 and duplicated value 3. We require a single isometry V on the nine charts into terminal charts and a record R of unrestricted size. Every duplicated leaf becomes a singleton and every original singleton stays in place. These are the [legal endpoints](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L46). R includes all remaining degrees of freedom. No blank-output convention, choice of amplitudes, uniform probabilities or symmetry is needed for the one-direction theorem. We assume a quantum representation and the terminal correction. We do not derive their physical invocation.

A resolved terminal means the ordinary terminal label has been read and coherence between different terminals is unavailable. The reader may then perform any measurement on R depending on that label. If a real participant has access to only a fraction of R, failure by that participant alone does not meet the theorem's premise. With coherent access to the entire output an inverse on the image can always recover the input.

## Two ways of expanding the record

1. An independent incoming bit b can be carried as $V|\psi\rangle\otimes|b\rangle$. Every old readout is unchanged. A fresh superposition also gives distinguishable branches without supplying a pre-existing value b. Isometry cannot turn one fixed input into two independently selectable inputs. A claim of a unique spontaneous outcome would need further physics.
2. In the stock map the terminal blanks use tag 0, while all damaged inputs use tags x,y. Append a new flag coherently indicating whether the tag is nonblank. This writes a genuine fact about the input to a separately readable register. The isometry acts on the tag alone, so tracing out tag and flag leaves **every chart observable** unchanged on every superposition. The old tag alone can lose coherence between blank and occupied. The test verifies all 81 matrix units. This copies a distinction already implicit in the old output.

## The old chart test and the new history test

The [stock cover function](https://github.com/proteinfoldingengine/WetLabEngine/blob/454e029478437924b4d94fa3b51a681722e5d3a9/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L10-L28) gives 1 on 11 and 22, and 2 on 12 and 21. Let H be the projector on cover 1. Its extension to quantum inputs is the ordinary diagonal test. The coherent preparations below are supplied probes. The classical source alone does not prepare them.

Write $s=(31+32+13+23)/2$ in ket notation for the coherent sum of the four single-removal inputs and $d=33$ for both removals. Define C as the absolute difference of the cover-1 probabilities between $(s+d)/\sqrt2$ and $(s-d)/\sqrt2$.

Let D be the trace distance between the outputs for s and d **after resolving the terminal**, retaining its label and the complete R. Then

$$
C^2+D^2\le 1.
$$

Indeed set $Z=2H-I$. Multiplying Vs by Z changes no resolved output. Its overlap with Vd has real part of magnitude C by orthogonality. Pure-state trace distance is the square root of one minus squared overlap and cannot increase under terminal dephasing. This is a chart instance of [which-way complementarity](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). Perfect identification of all four removal sets implies $D=1$ and hence $C=0$. This applies even when the recording operation reorganizes all the old auxiliary states.

### Why this forces a reciprocal response

For each single-removal input i define $\alpha_i=2\langle Vi|H|Vd\rangle$. For example, i = 31 can end only at 11 and 21. On this support H coincides with testing whether the first leaf is 1. Therefore changing the **second** leaf from $(1+3)/\sqrt2$ to $(1-3)/\sqrt2$ with the first fixed at 3 gives a first-leaf probability gap $\mathrm{Re}\,\alpha_{31}$. Varying the phase by a quarter turn extracts the imaginary part up to sign. Optimizing the phase gives $|\alpha_{31}|$. Each i has the same argument with the corresponding labels and roles.

Here is the full obstruction. Write $v_{ti}$ for the vector in R at terminal t on input i. Two distinct single-removal sources that can reach the same terminal share only that terminal. Isometry therefore makes their vectors there orthogonal. Likewise a terminal source is orthogonal there to every other source. The only possible ambiguity left is between d and a single-removal source i. They share two possible terminals, one of each cover. Their inner products at the two terminals must sum to zero and are precisely $\alpha_i/2$ and $-\alpha_i/2$.

**Thus all four removal sets can be read perfectly given the terminal if and only if every $\alpha_i$ vanishes.** For a fixed terminal each possible removal set identifies one unique source. Zero-probability alternatives need no decoding. Any failure of perfect recovery under the stated access implies a nonzero opposite-leaf response. Exchange covariance gives the reverse experiment. No upper bound on available storage entered this argument.

A quantitative version uses $p_i=\langle Vi|H|Vi\rangle$. At each terminal project the double-removal vector onto the span of the two single-removal vectors. Summing the projected squared norms gives

$$
L=\sum_{i:\,0<p_i<1}\frac{|\alpha_i|^2}{4p_i(1-p_i)}.
$$

The formula follows by summing squared projections onto orthogonal vectors of squared norms $p_i$ and $1-p_i$. At an endpoint $\alpha_i=0$. The remaining weight $1-L$ lies in directions exclusive to the double removal at the resolved terminal. This overlap measure is distinct from a decoding error rate.

### A maximal old response determines the usable record size

Because the four vectors ZVi are orthonormal, $\sum_i|\alpha_i|^2\le1$. Also $C=|\sum_i\mathrm{Re}\,\alpha_i|/2$. At $C=1$ equality requires all four coefficients to be the same real number, either $1/2$ or $-1/2$. This gives a **50 percentage point response in both directions**, even without assuming exchange symmetry. More generally the largest response is at least $C/2$. Each signed real response deviates from the signed mean by at most $\sqrt{3(1-C^2)}/2$, by projecting onto the subspace perpendicular to the constant vector.

Since $1\ge L\ge\sum_i|\alpha_i|^2$, at $C=1$ we must have $L=1$ and every $p_i=1/2$. The double-removal vector at each terminal is fully in the single-removal span. Its squared norm is $2(1/4)^2/(1/2)=1/4$. After normalization it is the equal superposition of the two orthogonal single records up to a common sign. The terminal source contributes one more orthogonal state.

The **occupied dimension at each resolved terminal is exactly three** regardless of total dimension. This derives even the balanced probabilities from the maximal old contrast and legal isometry. With uniform source charts the four conditional priors are $(4,2,2,1)/9$. Any measurement in three dimensions succeeds with probability at most the sum of the three largest priors, attained by reading the terminal and the two single records and never guessing both. Hence the earlier [8/9 limit](https://github.com/proteinfoldingengine/WetLabEngine/blob/454e029478437924b4d94fa3b51a681722e5d3a9/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_reciprocal_influence/RECEIPTS.md) follows without imposing a three-state auxiliary. Even slightly below maximal contrast a fourth direction can appear.

## What remains open

The full contrast is attained by the archived balanced lift. Its value is an input to the conditional inference, not a consequence of the classical chart. In particular, all 81 ordinary probabilities are compatible with no cross-leaf influence. The next question is whether the inherited operations prepare or preserve any nonzero single-versus-double interference term. A receipt log, a diagonal label or failure by a restricted reader cannot settle this.

[Explicit continuously varying examples and decoding bounds](TRADEOFF.md) · [Check script](check.py) · [Recorded output](result.txt)

From this directory on the research branch, use Python 3.12 with NumPy 2.3.5. The script checks seven inherited Git blob IDs and replays the previous receipt calculation. The tests include 256 balanced complex examples, 256 unequal-weight examples, 101 real parameter choices and imaginary-phase controls. The universal claims follow from the proofs.

~~~bash
set -eo pipefail
python3 -B check.py | diff -u result.txt -
~~~
