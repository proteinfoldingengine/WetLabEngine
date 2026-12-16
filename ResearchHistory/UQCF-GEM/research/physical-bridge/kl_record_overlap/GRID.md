# The 25-chart grid distinguishes arrivals from departures

The [inherited graph](https://github.com/proteinfoldingengine/WetLabEngine/tree/e4e4fac4256223dc59420d49d4a260863aec7f4f/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_transformation_phases/) has two depth-two branches, two holder rows, 25 charts and 40 forward withdrawals. In signed coordinates each branch is a five-point path directed away from zero. Holder exchange H negates both coordinates. Branch exchange B interchanges them.

## Arrivals at one chart

A single withdrawal deletes exactly one incidence. Two distinct charts that share an immediate successor must differ by the exchanged incidences, so the only possible shared successor is their rowwise intersection. If stay is permitted, two inputs of unequal size can share only the smaller input itself. Thus at most one outcome is shared. Isometry forces orthogonal receipts at every such join. See the [prior one-step proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/e4e4fac4256223dc59420d49d4a260863aec7f4f/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_transformation_phases/CHANNEL.md).

For any of the 16 order comparisons, suppose there is an isometric step defined on the relevant intermediate chart and memory vectors, with the same one-step forward support for each. The alternatives enter the final step from distinct intermediate charts. Those inputs are orthogonal regardless of earlier memory. Their only common output is the meeting chart, so the two complete residual records there are orthogonal whenever both are present. In operator form, if $M_{tx}$ is the memory block for x to t, then $M_{tx}^\dagger M_{ty}=0$ on the specified input spaces for distinct parents x,y of t. No assumption of a fresh memory for each edit is needed. This conclusion is conditional on separately represented intermediate alternatives. It does not follow for an arbitrary direct isometry to descendants.

No one-step probability at the join sees the route phase after the receipts are ignored. A joint observable could still see coherence. The conclusion also need not propagate through a subsequent split. For instance, two orthogonal memories at a chart x can be mapped into $(|x\rangle\pm|y\rangle)|b\rangle/\sqrt2$ for a legal neighbor y, with identical probabilities on the named memories and parallel records at each output. This is a consistency example on those two inputs, not a native next operation.

## Direct maps allowing more endpoints

Allow a direct output up to k deletions away, including stay. This expands the support of a single isometry. It does not assume k actual steps. Among the 300 unordered pairs of different inputs the [enumeration](grid.txt) gives

| k | No common output | One | More than one |
|---:|---:|---:|---:|
| 1 | 244 | 56 | 0 |
| 2 | 188 | 68 | 44 |
| 3 | 172 | 52 | 76 |
| 4 | 168 | 48 | 84 |

In this class all pairs with multiple shared endpoints can simultaneously have a nonzero real overlap at every common endpoint with enough record space. This holds more generally for ordered ancestor-closed rows on a fixed tree with positive symmetric weights on the permitted outputs. If two charts share any descendant, their rowwise intersection m covers the tree. It is ancestor-closed and can be reached from either by deleting surplus tips. It requires no more deletions than any shared output. Hence m is the unique largest common endpoint and is selected equivariantly.

Use endpoint Gram matrices with the fixed probabilities on their diagonals. For a pair with n shared outcomes, put $\epsilon(n-1)$ in its two conjugate off-diagonal entries at m and $-\epsilon$ at every other common outcome. Set entries elsewhere to zero. These contributions cancel globally. For sufficiently small positive epsilon the matrices are positive definite on their positive diagonal supports by strict diagonal dominance. The construction is covariant, and square roots of the matrices provide vectors transforming by the input permutations. Choosing epsilon zero makes all these overlaps zero with identical probabilities. The [script](grid.py) checks every positive semidefinite matrix, relabeling and sum for uniform per-input probabilities on this grid. The construction uses no selected endpoint in a physical operation.

## Departures from one chart

Here compare records across **different output charts of the same input**. Use the same record space at every chart and full support on all withdrawals and stays. Keep the chart and record tensor factors fixed. Let $\mu$ be the greatest modulus of a normalized receipt inner product between distinct alternatives of any one source. We minimize it over isometries covariant under both exchanges, with ordinary chart permutations and a unitary representation on the receipt. Stays may use different record vectors at different charts. Each column retains its full list of legal probabilities.

| Receipt dimension | Minimum maximum among withdrawals | Minimum maximum including stays |
|---|---:|---:|
| 3 | 1/3 | 1/2 |
| 4 | 0 | 1/4 |
| 5 or more | 0 | 0 |

The two optimization columns permit different implementations. This is a bound on at least one pair, not a value for every pair. The central chart has four withdrawals plus stay. For N unit vectors in dimension d, the squared Frobenius norm of the Gram matrix is at least $N^2/d$ by Cauchy-Schwarz on its eigenvalues. It is at most $N+N(N-1)\mu^2$. This proves the lower bounds for four withdrawals in three dimensions and five alternatives in four dimensions.

**The stronger bound at dimension three with stays.** At terminal (2,2) the stay and the two arrivals are an orthonormal frame after normalization. B fixes the stay and exchanges the other two, giving a single odd eigendirection. At (2,−2), HB has the same property. These involutions commute. If their odd lines coincide, H is identity on the records and two opposite central departures have equal records. Otherwise the lines are orthogonal and the common even line contains the central stay. Let a be the squared magnitude of a central departure record along that line. The modulus of its overlap with stay is $\sqrt a$. Its overlap with its holder-exchanged counterpart is $2a-1$ since H is negative on both other directions. Thus $\mu\ge\max(\sqrt a,|2a-1|)\ge1/2$. If all stays were required to carry a single invariant blank, the central departures would instead have a=0 in this case, forcing parallel or antiparallel opposite receipts.

**Attainment.** The [explicit normalized vectors](grid.py) cover every one of the 65 supported input-output pairs. At dimension three the two constructions use the commuting diagonal actions of B and HB described above. At dimension four the four directed unit steps are a permutation basis. Labeling moves by step and using a stay vector in the unused directions makes withdrawal receipts orthogonal. For the stay-inclusive optimum use the four permutations of $((1+3\sqrt5)/8,(1-\sqrt5)/8,(1-\sqrt5)/8,(1-\sqrt5)/8)$ at the center with the uniform stay vector. The script gives the adjacent stays and all other vectors. A fifth direction allows a common orthogonal blank. Each construction verifies the representation action on all chart transitions, endpoint orthogonality and the global isometry. Reweighting the entries by any positive symmetric probabilities with column sums one leaves these normalized bounds unchanged. An invariant input blank exists in each construction, and the blank subspace and image are equivalent representations. Matching their orthogonal complements gives a covariant unitary extension.

For a single input s the reduced chart coherence between outcomes t,u equals $\langle r_{us}|r_{ts}\rangle$. A forced normalized overlap therefore implies a nonzero off-diagonal element for at least one pair. It gives neither a positive universal magnitude of the unnormalized response nor an implemented joint read.
