# Which information predicts the next event?

**For this archived construction, the earlier carrier coherence changes the later probability by 1/81. Reading the correlated record and discarding its outcome changes that probability by zero.** Sorting runs by the record outcome separates the two conditional probabilities by 1/27. These three numbers answer different questions.

The main calculation uses the full output of an archived qutrit channel. No preparation outcome is selected. The test joins existing operations in a specified order. There is no demonstrated archived process that makes those connections by itself.

The companion numerical investigation reproduced the failure in PR 267 and verified a correction on the known exclusion family with a specified strength. Generic paired singular value decomposition in ordinary precision still has a symmetry error. The two investigations use different operators. The joint qutrit test never calls the faulty Julia or shift routines.

## 1. What comes from the archive

The initial qutrit is maximally mixed, I/3, as in the archived record diagnostic. The absorbing channel in predictive_consumer uses its original contraction M and all of its Kraus operators. It produces the normalized state

$$
H=\frac{1}{108}
\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix}.
$$

The nonzero off-diagonal entry is −2/27. It comes from the nonorthogonal rows of the chosen contraction through the active block $MM^\dagger/3$. The channel already contains this structure, a preferred active plane, and a route for lost probability to the anchor. An initially mixed state by itself does not specify these choices.

The existing record isometry V writes a coherent exclusion record R alongside carrier C. On coordinate j it places R in an equal superposition of the two other labels. Every output has zero probability that the original record and carrier coordinate match. This is the original nine-dimensional representation. No additional outcome copy, clean qubit or directed repair is used in this part of the audit. We explicitly retain the two factors and choose which observables to apply to them.

For the record read we use the complement A of the third archived event projector. A projects onto the uniform ray. The other outcome is I−A. For the later carrier test we use the ordered closure $B_c=P_0P_2P_1P_0$ already implemented by predictive_consumer. Success means obtaining that specific branch and its probability is $\operatorname{Tr}(B_c^\dagger B_c\,\sigma)$. All results are probabilities per specified application. They do not measure an elapsed time or the probability that a physical interaction starts.

[Source and access audit](SOURCE.md) identifies the archived functions, the external wiring and the limits of the historical controller in another model. [Exact arguments](RELATIONAL_PROOF.md) derive the joint states, observable bounds and classical comparisons.

## 2. Three controlled comparisons

The probabilities below are exact. The record is read locally on R. The two conditional columns divide the joint probabilities by the corresponding record probabilities. In the original state A has probability 2/3 and its complement has probability 1/3.

| Preparation and record treatment | Later success given A | Later success given I−A | Later success when outcome ignored |
| --- | ---: | ---: | ---: |
| H through the coherent writer | 533/3888 | 389/3888 | 485/3888 |
| Replace joint output by product of its exact marginals | 485/3888 | 485/3888 | 485/3888 |
| Dephase only the record after writing | 485/3888 | 485/3888 | 485/3888 |
| Remove coherence from H before writing | 437/3888 | 437/3888 | 437/3888 |

**Prediction.** Knowing the actual binary outcome changes the conditional success estimate from 10.005% to 13.709%, a gap of exactly 1/27 or about 3.70 percentage points. Making the two factors independent while preserving both local states removes the gap. That product control can create coordinate matches. The separate record-dephasing control retains the original exclusion and also removes the gap, while changing the record marginal.

**Influence of the input.** Dephasing H leaves its coordinate probabilities unchanged. Under the same writer and same later test it changes the average from 485/3888 to 437/3888. The difference is 1/81, or about 1.235 percentage points. The carrier itself retains enough of the earlier coherence to account for this difference.

**Influence of reading R.** Omitting the record read entirely gives 485/3888. Averaging both outcomes gives the same value. The two unnormalized carrier branches are $2\rho/3$ and $(3\Delta\rho-\rho)/6$ for any input $\rho$, where $\Delta$ removes coordinate coherences. Their sum is $\sigma=(\rho+\Delta\rho)/2$, the state seen on C without a record read. This identity was verified on all nine matrix units. The general reason is that a trace-preserving local operation on R cannot alter the marginal on C. A later interaction would have to depend on something beyond such an unread local operation.

## 3. One scalar accounts for the unconditional difference

This is an analytical interpretation of the contracted comparisons. Write z for the real part of the input coherence between active coordinates 1 and 2. The given closure effect vanishes on the anchor and has active block

$$
X=\begin{pmatrix}1/4&-1/6\\-1/6&5/9\end{pmatrix}.
$$

With the input diagonal held fixed, its diagonal contribution is $d=\rho_{11}/4+5\rho_{22}/9$. The writer halves z in the carrier marginal. Direct substitution gives

$$
p_A=d-z/3,\qquad p_{I-A}=d+z/6,\qquad
p_{\rm ignored}=d-z/6.
$$

For H, $z=-2/27$. The predicted within-preparation contrast is $-z/2=1/27$ and the effect relative to the diagonal control is $-z/6=1/81$. This identifies a sufficient scalar for this probability difference given the diagonal and fixed model. It makes no claim about a universal bit count. A real parameter and a binary outcome have different meanings. The normalized A branch actually recovers the full input state in this model.

A further paper deduction in [SOURCE.md](SOURCE.md) tests whether the historical record is required for these statistics. On this known writer family, a specially chosen four-outcome measurement on the carrier alone can simulate the entire table of binary record and subsequent closure success. It generates a synthetic label. It provides no access to which historical record outcome actually occurred. A single carrier-only effect cannot reproduce the two uniform probes' coincidence probability for every input. The algebraic proof arose during review and was outside the preregistered numerical checks.

## 4. A calibrated entanglement test

On identically prepared ensembles, measure matching coordinates in one setting and the two uniform-ray effects in another. Write e for the coordinate match probability, p_R for the record A probability and c for the coincidence probability of both A outcomes. For every separable pair of qutrits with e=0,

$$
2p_R-3c\ \le\ 2/3.
$$

Each pure product term of a separable mixture then has disjoint coordinate supports. Either R has a single coordinate and $p_R=1/3$, or C has a single coordinate and $c=p_R/3$ with $p_R\le2/3$. The bound follows by averaging. The exact proof also supplies a continuous bound when e is nonzero.

The unconditioned H preparation gives $e=0$, $p_R=2/3$, $c=46/243$, hence $2p_R-3c=62/81$. The excess is $8/81$. The carrier partial transpose independently has a principal minor of $-1/729$. These certify entanglement for the specified state, tensor factors and trusted observables. The proof of that last test uses the [Peres separability criterion](https://arxiv.org/abs/quant-ph/9604005). The entire writer family is separable exactly for coordinate-diagonal inputs.

The simple maximally mixed control has zero contrast. For a separate selected preparation A, obtained with probability 1/3 from I/3, the two binary reads agree perfectly. Pooling the preparation outcomes yields I/3 again. A separable comparison state reproduces the selected state's two local density matrices and perfect binary table, while violating coordinate exclusion with probability 1/3. A pointer phase change with a fixed probe can also eliminate the coincidence signal. Carrying the probe's phase reference with the writer restores it.

These are calculations in a trusted quantum representation. The exact verifier constructs classical random variables for the recorded settings and the later conditional success table. The results therefore provide no device-independent exclusion of classical explanations. In particular, [Q148](https://github.com/proteinfoldingengine/WetLabEngine/commit/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8) remains applicable to coordinate statistics of the earlier blank-qubit construction. The present test uses different inputs and calibrated effects.

## 5. Did the numerical correction work?

The comparison at [PR 267](https://github.com/proteinfoldingengine/WetLabEngine/pull/267) failed a 2e−12 unitarity limit at full strength. The new run keeps that threshold, repeats the archived failure and tests 36 method and input combinations with both Julia and one-tail shift matrices. It compares each method against an analytic ideal with both the historical 1e−7 matrix tolerance and the stricter 2e−12 tolerance.

| Method | Operator checks passed | Strict ideal comparisons passed | Largest right-unitarity residual |
| --- | ---: | ---: | ---: |
| Archived independent roots | 9/10 | 8/10 | 6.17e−9 |
| Shared NumPy SVD | 9/10 | 8/10 | 1.80e−15 |
| Shared 80-digit SVD of binary input | 10/10 | 8/10 | 4.71e−16 |
| Declared-strength formula, specified family only | 6/6 | 6/6 | 7.86e−16 |

All four methods meet the looser matrix comparison. The ordinary paired SVD repairs unitarity yet violates permutation symmetry at full strength. High precision repairs both in this test set. At the two largest strengths both generic paired methods still miss strict agreement with the ideal built from the declared strength. The high precision routine receives rounded matrix entries. Extra precision later in the calculation cannot be assumed to reconstruct the intended unrounded operator.

For the specific family $M=\sqrt{g}J$ with g known at construction, use the candidate in [structured.py](candidate/structured.py). Its formula keeps the exact endpoint distinct from the interior case $1-2^{-52}$. It has no endpoint inference or positive-gap snapping. This implementation depends on a known form and supplied strength. The archived general implementation was left intact. [Numerical results and implementation limits](A_RESULTS.md) give the method details.

## 6. Reproducibility and limits

The [contract](CONTRACT.md) was committed and read back at 2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef before this campaign. Source SHA 33710b92f7d89e6bdc73c31d49f0fe50c6010c38 is the archived research source. The publication parent is f3e3ab5e066817679f6bccbd81e530ae65f4dc82. No workflow SHA is claimed. Numerical source results, exact calculations, comparison evidence and all known failures are retained. The [README](README.md) gives reproduction instructions.

This result establishes an observable consequence of retained coherence in a specified process, a conditional prediction available from correlated outcomes, and an exact obstruction to unconditioned influence from reading R alone. The experimenter connected the channel to V, retained the joint output, selected the measurement settings and applied the later closure. No inspected caller chooses and executes this chain on its own. A separate historical feedback model uses a declared control wire and schedule. There is no demonstrated link binding that controller to this qutrit record.

A decisive further test would hold the carrier marginal fixed and vary only the correlation that a documented existing joint receiver can access. Its unconditional later behavior would have to change under the same inherited operation. Every locally unread R-only candidate can be excluded from that search by the argument above. Full inherited CI, external review, merge and post-merge replay remain open.
