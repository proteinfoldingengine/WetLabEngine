# What remains when we remove the five-leg channel?

Exploratory supplement to [§5.9](RECORD_CARRIER_NPT.md), F16/Q02-R28-CARRIER-RECORD. Independent review pending. This asks about a possible realization, without choosing a particular channel, receiver identity, coupling, invocation or time. A candidate two-factor output split is still an assumption. No novelty claim.

## A criterion for any candidate split

Let V be any finite-dimensional isometry. Call the two hypothetical output factors A and B. For orthogonal unit inputs z,b let Z,T be their reduced states on A and X the reduction of V|z><b|V†. Put S(R)=1−tr(R²). Consider the four mathematical input alternatives √p z + ω√(1−p) b for ω in {1,i,−1,−i}. No physical averaging operation is required.

Their mean output linear entropy on A equals

    p S(Z) + (1−p) S(T) + p(1−p) [tr((Z−T)²) − 2 tr(XX†)].

Indeed the reduced state is pZ+(1−p)T+√(p(1−p))(conj(ω)X+ωX†). In its squared trace the linear terms and ω² terms average to zero. The two mixed products each contribute tr(XX†). Expanding the remaining square gives the formula. Since each total output is pure, a positive value proves that at least one alternative is entangled. Zero implies all four are product. Either side gives the same entropy because a pure bipartite vector's two reductions have the same nonzero spectrum.

**If X=0**, each alternative and every phase has the same entropy. For 0<p<1 this vanishes exactly when Z=T is pure. In particular, if a part retains any difference between the alternatives while losing their cross term, every nontrivial coherent superposition must be entangled across that split. There is no lower bound independent of the retained difference. For example use orthogonal record flags and local rays with overlap cos θ approaching one.

## An exact exception without a preferred receiver

For a fixed split, suppose every input ray has product output. Two independent product images must share one factor ray, since otherwise their sum has coefficient matrix of rank two in the respective independent local bases. Fix one such pair. Any third product image outside their common factor ray would have to share the other factor with both, impossible because those factors are independent. Thus the entire image has a fixed factor and the other factor carries the input isometrically. The converse is immediate. This holds in either orientation, with one-dimensional input trivial. If both parts can distinguish some input alternatives, even different pairs, some entanglement is therefore compulsory for that realization. This does not force entanglement on every input.

## Why this still does not launch an interaction

Write the two input basis images as follows. All three maps preserve exactly the same global overlaps on the whole input span.

| Map | Images | Consequence |
|---|---|---|
| Idle | 00, 10 | A retains the phase. B is fixed. |
| Transfer | 00, 01 | A loses the cross term and the distinction. B carries the whole state. |
| Joint encoding | 00, 11 | A retains a distinction and loses the cross term. Entropy is 2p(1−p). |

The unsplit identity already preserves all global relationships. Introducing a split does not eliminate the idle example. Requiring that neither factor can hold the whole input would exclude the exceptions but would supply an extra capacity premise. The next target is an independently justified reason the original relationships already rule out concentration in a single part. No physical occurrence follows from this argument. The mixed-input result in §5.9 is specific to its channel.

[SymPy test](record_split_identity.py) checks the scalar expansion and 60 exact preparations including partial tagging and entangled basis images. Author output on SymPy 1.14.0 was `Identity and 60 exact preparations passed`. The general argument above is algebraic.
