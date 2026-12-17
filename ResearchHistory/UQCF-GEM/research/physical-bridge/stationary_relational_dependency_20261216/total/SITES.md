# What is fixed in the 33-site model?

[Summary](README.md) · [Logical factors](WHOLE.md) · [Site checks](sites.py) · [Order test](check.py)

This investigation separates three inputs. A table giving each site's density for every allowed alternative supplies less information than an embedding of the site's matrix algebra in the global system. A list of primitive connections supplies still different information. The distinctions affect which questions have unique answers.

## 1. Keep the global family and all individual site densities

Use the [two-group reduction](../CONNECTION.md). Set $N=\sum_{i=1}^{33}i^2=12529$, $X=1496$, $Y=11033$, $a=X/N=8/67$ and $b=Y/N=59/67$. The common abstract input is the family of all four-dimensional logical densities with fixed marginals $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$. The argument also works if the logical exchange entry $w=\rho_{01,10}$ is fixed to zero. Retain every named site's assigned density $\operatorname{diag}(1-n_i,n_i)$, where $n_i=i^2/N$.

Withhold the actual site factor algebras, the group sizes, the edge list and any assigned pair data. Consider the benchmark class of two disjoint groups with a vacuum and one normalized single-occupation vector per group. For a candidate first group J, define

$$
W_J=\frac{1}{\sqrt X}\sum_{i\in J}i\,|i\rangle,\qquad
W_{J^c}=\frac{1}{\sqrt Y}\sum_{i\notin J}i\,|i\rangle.
$$

Here $|i\rangle$ has just site i occupied in its own group. Map each logical zero to the corresponding vacuum and each one to the displayed vector. This gives an isometry $V_J$ exactly when

$$
\sum_{i\in J}i^2=1496 .
$$

The condition is also necessary in this encoding because each group holds at most one occupation and its expected total is its logical weight. Every site in J has probability $a i^2/X=n_i$, and similarly in the other group. Each single-site coherence is zero since the logical marginals are diagonal. These identities hold simultaneously for every member of the abstract family.

One can hold the ambient states literally fixed. Fix a reference embedding $V_0$. Extend the correspondence $V_0|\ell\rangle\mapsto V_J|\ell\rangle$ on the four logical basis vectors to a unitary $U_J$ on the existing sites. It may be chosen separately within each total-occupation sector. Leave each global density $V_0\rho V_0^\dagger$ fixed and use $U_J^\dagger\mathcal A_i U_J$ as the candidate site algebra in place of $\mathcal A_i$. The assigned state of each individual site agrees. The joint assignments for pairs may differ. This construction compares mathematical descriptions without applying an operation.

### Exact assignment count

The coefficient of $x^{1496}y^h$ in $\prod_{i=1}^{33}(1+yx^{i^2})$ counts possible first groups of size h. A separate include-or-exclude enumeration gives the same list.

| Size h | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Assignments | 2 | 8 | 76 | 444 | 1125 | 1632 | 1511 | 1002 | 506 | 213 | 51 | 11 | 3 | 1 |

The sum is 6,585. For example, $\{1,\ldots,16\}$ and $\{6,26,28\}$ both work. At size 16 only the original set works because the sum of the smallest sixteen squares is already 1496. The first group is identified by its smaller total weight, so no division by two is required. These counts concern assignments in this encoding. They do not count arbitrary Hilbert-space factorizations.

## 2. Entanglement can be compulsory without an individually compulsory pair

For sites in the same group the reduced state is the sum of a vacuum term of weight $1-n_i-n_j$ and the outer product of $\sqrt{n_i}|10\rangle+\sqrt{n_j}|01\rangle$. The partial transpose has a principal minor of determinant $-n_i n_j<0$, proving entanglement by the [Peres criterion](https://arxiv.org/abs/quant-ph/9604005). This holds for every member of the family. There are

$$
\binom h2+\binom{33-h}2=528-h(33-h)
$$

such pairs, at least 256. In the same logical state $\pi=\alpha\otimes\beta$ all cross pairs are products. This is a common admissible state, with no requirement that it actually be occupied. At that state the total number of entangled pairs ranges from 256 to 438 over the assignments.

For **every one of the 528 named pairs**, some assignments place its members together and others separate them. The number of separating assignments ranges from 139 for sites 32 and 33 to 3,498 for sites 1 and 5. As a concrete example, at $\pi$ sites 1 and 6 are entangled in the 16-site assignment and independent in the three-site assignment above. This explicitly rules out inferring their mutual state from the whole family and the separate site states alone. The two propositions “every assignment has entangled pairs” and “a particular pair is entangled in every assignment” have different quantifiers.

**An aggregate independent of the assignment.** Within this model let $F_i=|0\rangle\langle1|_i$ be the candidate site lowering. For a same-group pair, $|\langle F_i^\dagger F_j\rangle|^2=n_i n_j$. Across the cut it is $|w|^2 i^2j^2/(XY)$. Therefore

$$
\sum_{i<j}|\langle F_i^\dagger F_j\rangle|^2
=\frac{a^2+b^2-\sum_i n_i^2}{2}+|w|^2
=\frac{308912}{839443}+|w|^2 .
$$

Even the exchange magnitude is independent of the order of the two inferred logical factors. Their nondegenerate marginal spectra identify the larger and smaller eigenspaces. The magnitude of the matrix element between the two larger-label and two smaller-label product rays is $|w|$. At zero exchange the sum is constant over the whole restricted family. Individual summands can move among pairs. This identity requires the stated encoding and site data. It is not a general conservation law.

## 3. Supply the site factors, without a connection list

Now hold the original site algebras fixed. The joint support K is spanned by the four vacuum and singleton products. Pair reductions of the normalized support projector $P_K/4$ have rank two within either group and rank four across them. These ranks recover the groups directly. The smaller individual eigenvalues are $i^2/(2X)$ or $i^2/(2Y)$, all distinct because $Y/X=59/8$ is not a rational square. Thus the sites can be distinguished even without names. The minimum spectral separation is $3/176528$. This use of the projector is algebraic and requires no prepared state.

Within a group, restrictions of the lowering operators to K obey $F_j P_K=(j/i) F_i P_K$ in the original real phase convention. All 256 within-group proportionalities follow. Across groups the actions are independent. Any spanning tree in each component enforces precisely these same homogeneous matches by transitivity. Removing any edge opens a component and increases the homogeneous solution dimension from four to eight. Even requiring every equation to be indispensable leaves, by [Cayley's formula](https://www.isibang.ac.in/~d.yogesh/Course_Notes/DM1/Ch4.S1.html),

$$
16^{14}17^{15}=206259318210501191729371038768693248
$$

minimal generating networks on the distinguished sites. Here minimality concerns only one consistent scaled-lowering match per chosen edge. The code checks the count using integer determinants of complete-graph Laplacian minors.

Even the abstract topology and list of edge ratios can agree. On the first group make a star centered at 3 using every vertex except 2. Attach 2 either to 1 or to 4. Both added edges, read in increasing index order, have ratio 2. Interchanging vertices 1 and 4 identifies the graph shapes, but it changes their distinguishable one-site signatures. Keep the other group's tree fixed. The two lists give identical K, and no site permutation preserving the signatures equates them.

## 4. A different question uniquely recovers the original paths

For this test allow all densities on K, as in the homogeneous model without prescribed occupations. Let $D_i(\rho,\sigma)$ be trace distance between the two reductions to site i. Define an order by $i\preceq j$ if $D_i\le D_j$ for **every** pair of global alternatives. This is a static comparison of the allowed states, independent of any actual detector or chosen pair.

Write $\eta_i=i^2/\sum_{k\in G}k^2$ for its group's share. If the two logical marginals on that group differ in occupation by $\Delta t$ and in off-diagonal entry by $\Delta v$, [direct reduction](../sharing/SITES.md) gives

$$
D_i^2=\eta_i^2(\Delta t)^2+\eta_i|\Delta v|^2.
$$

Both coefficients increase strictly with $\eta_i$. Distinct sites in a group therefore form a chain. Different groups are incomparable because one logical marginal can change while the other stays fixed, in either direction. Of 256 strict comparisons, exactly 31 have no intermediate site. These are the edges 1–2 through 15–16 and 17–18 through 32–33 of the original paths.

The chain describes relative distinguishability. It does not specify which spanning tree generated the equalities, a causal order or a time step. For the narrower family in section 1 every single-site marginal is fixed. Using only that family's actual differences makes all these distances zero. Its span K can still be computed, but regarding every state in the span as physically possible adds a premise.
