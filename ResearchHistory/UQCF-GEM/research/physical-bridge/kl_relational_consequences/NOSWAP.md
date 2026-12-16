# How far does the independent-record bound go without either symmetry?

**Conditional extension.** With no permutation assumption on leaves or holders, the lower bound of eight for three leaves still holds. Four leaves require at least sixteen. At six leaves there exists an exact 63-tag correction with independent single-leaf responses, beating the 64-tag product construction. No claim of minimality at six is needed. These results concern single-leaf marginal channels. The six-leaf channel can create nonlocal correlations.

## Contract

Each input leaf has two orthogonal singleton states and a third duplicated state c. One isometry V with initially blank tag maps every input to the all-singleton leaf space times a k-dimensional tag. Every all-singleton input stays unchanged with the original blank. Independence means that every output leaf depends only on its own input for arbitrary local product preparations, including coherent ones. The local channel identity then holds on matrix units by linearity. The assumptions imply the legal endpoint support used below. No restriction on nonblank input columns of a unitary completion is imposed.

This removes both exchange symmetries from the [three-leaf analysis](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7755845089). Keep separate the case in which the tag is inert under simultaneous holder exchange. That extra assumption rules out the example below.

## Orthogonality when duplicate sets share at most one leaf

For each subset S of duplicated positions, the remaining leaves have arbitrary singleton inputs. Each spectator's reduced output must be its initial pure state by the fixed-terminal condition and independence. It factors from the rest. Linearity on sums of singleton kets shows that the vector on S and the tag is a fixed pure vector $\psi_S$, independent of spectator values. Expand this vector in the singleton basis on S. Write $T_S$ for the span of its tag coefficients. In particular $T_\varnothing$ is the blank line.

For distinct S and R, the spaces $T_S,T_R$ are orthogonal whenever $|S\cap R|\le1$.

* For disjoint S and R, output orthogonality for the two inputs gives the claim by choosing arbitrary singleton spectators on S in the second input and on R in the first, with common remaining spectators.
* For intersection $\{j\}$, take the cross matrix unit between the inputs. Its reduced input on j is zero since another leaf is duplicated on only one side. Independence makes the j-output cross operator zero. Again choose spectator basis values separately on the two differences. Every matrix element on j is then the scalar product of any desired pair of tag coefficients. All such products vanish.

This directly covers the empty set, every singleton and every pair, simultaneously. Write p for the number of sites whose duplicated input has a pure local output, and $m=n-p$ for the number with rank two. The n singleton tag spans contribute $p+2m$ dimensions by the Schmidt decomposition. Every pair contributes at least one. A pair with exactly one pure site contributes two because the pure site factors and the other has rank two. Thus

$$
k \ge 1+2n-p+\binom n2+pm .
$$

### Two supplements

* If all sites are pure, at each site choose c or the singleton superposition equal to the site's pure duplicated output. The $2^n$ orthogonal inputs all have the same pure visible output. Their tags must be orthogonal.
* If exactly one site is mixed, fix its input to c. Vary the other p sites as above. All p pure outputs are identical across the $2^p$ preparations and factor out. The cross operator at the mixed site must vanish between any distinct preparations. Thus their mixed-site coefficient spans in the tag are pairwise orthogonal, each of dimension two. This gives $k\ge2^{p+1}$.

### Four mixed sites

At $n=4,p=0$ the count gives 15. If any pair span has dimension at least two the total is already at least 16. Otherwise every pair has a pure two-qubit output with both marginals mixed. Its two-by-two coefficient matrix is invertible.

Take any triple and a pair it contains. Fix the extra position in the pair input to any singleton basis value. Compare the two outputs, reducing their cross operator to the first shared position. It must vanish by independence. With that extra position fixed, project the triple vector onto the pair's tag line. If the resulting two-qubit coefficient matrix is B and the pair matrix is A, the cross operator is $AB^\dagger=0$. Invertibility gives $B=0$. Each coefficient of the triple is therefore orthogonal to that tag line. Other pair lines, the singleton spans and the blank are already excluded by the intersection argument. The triple adds at least one dimension.

| n | Lower bounds by pure count p from 0 to n | Exact minimum across all p |
|---:|---|---:|
| 2 | 6, 6, 4 | 4 |
| 3 | 10, 11, 10, 8 | 8 |
| 4 | 16, 17, 17, 16, 16 | 16 |

The minima are achieved by independent binary flags, leaving the singleton block unchanged and sending c to a fixed singleton superposition with the occupied flag. These low-dimensional bounds and the following counterexample do not decide the five-leaf threshold.

## A six-leaf counterexample with 63 tags

Number the six sites 0 through 5, with binary output symbols 0 and 1. The script represents c as 2. Untouched spectator values are always carried through. Begin with one tag for each of the 64 duplicate subsets. The empty tag is blank. Replace each singleton tag by two tags, using a normalized sum of 0 with the first tag and 1 with the second. The interim count is 70.

For $j=0,\ldots,5$ take $F_j$ to be all sites except j. Pair it with $S_j=F_j\setminus\{(j+1)\bmod6\}$. Pair the full six-site set with the four-set $S_6$ missing 0 and 2. All seven smaller sets are distinct. Let each larger set reuse its smaller partner's tag. This saves seven directions.

On the common four positions in increasing order define

$$
L_0=(0000+1111)/\sqrt2,\quad
L_1=(0011+1100)/\sqrt2,\quad
L_2=(0101+1010)/\sqrt2 .
$$

These three vectors belong to the [four-qubit error detecting code](https://errorcorrectionzoo.org/c/stab_4_2_2). The six words have mutual Hamming distances at least two. Therefore every single-site cross reduction between distinct $L_i$ vanishes, and every individual marginal of each $L_i$ is maximally mixed. The assignments are

| Duplicate set | Output on duplicated sites |
|---|---|
| Any paired smaller set | $L_0$ |
| Its five-site partner | $(L_1\otimes0+L_2\otimes1)/\sqrt2$, extra site last |
| The six-site partner of $S_6$ | $L_1\otimes(00+11)/\sqrt2$, extra sites 0 and 2 last |
| Unpaired set of size r at least two | $(0^r+1^r)/\sqrt2$ |

For every duplicate set each affected leaf has marginal $I_2/2$. The different sets are orthogonal globally. Sets using the same tag have disjoint support on the four common positions, and every pair of such words differs at least twice. Taking any one-site output leaves at least one difference traced out, so all cross operators between distinct sets vanish there. Within the same set, spectator coherence is transmitted exactly and no other input can affect a site's marginal. Thus each leaf has channel

$$
\rho\longmapsto \rho_{\rm singleton\ block}+\rho_{cc}I_2/2 .
$$

Every output of a damaged input is orthogonal to the blank tag. Swapping those inputs with their images and fixing the orthogonal complement extends the map to a unitary on the $3^6\cdot63$ dimensional full space. The correction's ordered pairings and codewords are supplied, and there is no permutation covariance requirement. A singleton tag must carry a nontrivial transformation if holder exchange is imposed, because the singleton-duplicate output is entangled with its tag.

[Exact test](noswap.py) · [Recorded output](noswap.txt). The test collects all entries of each of the six local channels on the $729^2$ matrix units by sparse partial trace. Equal-weight columns contributing to an entry have matching normalization, so multiplying by four gives integer coefficients. Comparison checks zero as well as nonzero entries. The low-dimensional lower bounds follow from the proof. The script also checks the integer counts.

~~~bash
set -eo pipefail
python3 -B noswap.py | diff -u noswap.txt -
~~~

## Holder exchange with a moving record

The 63-tag example can also respect simultaneous exchange of holder names if it permutes the two tags belonging to each singleton duplicate subset, leaving every other tag fixed. Use the same pairings. Change just the five-site partners. Let h₊ and h₋ be the normalized sum and difference of 0 and 1. Put L₂⁻ = (0101 − 1010)/√2. The modified five-site vector is

    (L₁ ⊗ h₊ + L₂⁻ ⊗ h₋)/√2.

Both terms are invariant under flipping every bit. The two minus signs in the second term cancel. The four common sites retain maximally mixed marginals by the same distance argument, and the extra site is maximally mixed since the two four-site vectors are orthogonal. All cross terms with the smaller partner vanish on single sites as before. The single-duplicate entanglement with its tag is now invariant under the combined bit and tag flip. No full leaf permutation symmetry is asserted. The disjoint image swap extends to a unitary respecting this holder exchange.

[Exact signed-integer verification](permuted.py) · [Output](permuted.txt). Every input matrix unit at each receiver is checked. Thus the action of holder exchange on the record matters separately from the existence of that symmetry. The construction neither proves that a physical tag carries such a label nor identifies the optimum at six leaves.
