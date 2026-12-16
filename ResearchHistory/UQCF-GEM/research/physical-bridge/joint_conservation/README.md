# Can a shared relationship enforce its own conservation?

UQCF-GEM · Exploratory research following Revision 25 · 15 December 2026 (Arizona)

Independent project review pending. Physical origin of the interaction **NOT_DERIVED**.

**Conditional answer.** Two configurations can have the same legal consequence under the archived withdrawal rule. Connecting them reversibly gives an interaction that conserves every represented leaf, needs no global membership test, and can make a formerly disjoint pair interact. The interaction uses the current relationships to determine where it can act. Conservation alone still permits zero coupling.

The distinction matters for the [Revision 25 working hypothesis](https://github.com/proteinfoldingengine/WetLabEngine/blob/90f404b30b078c7468913a632719b2234ad4ad0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md). A prior [two-record calculation](../native_admissibility_dependency/LOCAL.md) established a local witness for a single withdrawal. The [joint endpoint analysis](../native_admissibility_dependency/JOINT.md) showed that conservation leaves several possible endpoints. Here the question is whether an interaction can maintain the constraint internally and change the availability of another interaction under the same rule.

## A concrete dependency

Read a string as a set of leaves in one record. The common root is always present and excluded from interactions. Letters and column positions help trace the calculation. The rule treats all renamings alike.

| Configuration | First record | Second | Third | What changes |
|---|---|---|---|---|
| Initial | a | abcd | bcde | The first and third have no contact. |
| One allowed exchange | ab | bcd | bcde | The first and third now share b. |
| A newly available exchange | abe | bcd | cde | The first and third use b to make e available to the first. |

In the first two columns, both `(a, abcd)` and `(ab, bcd)` permit a withdrawal to `(a, bcd)`, by different records. The second exchange has the same explanation with common result `(ab, cde)` in columns one and three. Each step preserves the presence of a, b, c, d and e. The number of copies of an individual leaf can change.

These are terms in one operator. The example does not prescribe a firing order, an intermediate measurement or an endpoint for the operator. Below we check **all** two-step contributions, including cancellation under superposition. The target is a diagnostic chosen during the search.

## 1. From the archived rule to a possible joint interaction

In a star chart a single nonroot membership can be withdrawn exactly when another record holds it. This concerns membership legality only. The [stock function](../kl_leaf_access/stock/atomic.py) also computes global grades and a trigger, which are outside this construction.

On a pair of records define linear maps with unit entries for the accepted pair withdrawals. Write $W_1$ for withdrawing from the first record and $W_2$ for withdrawing from the second. For instance,

$$
W_1|A,B\rangle=\sum_{x\in A\cap B}|A\setminus\{x\},B\rangle .
$$

The candidate pair term is

$$
V=W_2^\dagger W_1+W_1^\dagger W_2.
$$

The matrix element of the first product counts common results of a withdrawal from record one on the input and a withdrawal from record two on the output. The adjoint transposes the relation. It is generally **not an inverse**. No controller executes the two factors in succession.

Expanding gives

$$
W_2^\dagger W_1|A,B\rangle=
\sum_{x\in A\cap B}\sum_{y\in A\setminus B}
|A\setminus\{x\},B\cup\{y\}\rangle .
$$

The first record gives up x while the second still has it. The second acquires y while the first still has it. The shared leaf changes from x to y on this two-leaf portion. The reverse uses the same construction. Each term is a rewrite of a three-edge path joining two records and two leaves in the incidence graph. Occupied links cannot be written twice. Thus the rule can be stated with local incidences alone. It need not construct the whole chart or its table of successors. The verification code enumerates whole charts as an external check.

Put the same term on every pair, $H=g\sum_{i<j}V_{ij}$. Indexing the sum is mathematical bookkeeping. A disjoint pair gives zero and there is no list of enabled partners fixed at the start. Repeated records can participate without an arbitrary tie-break. The interaction does require that a shared leaf is a physically meaningful common incidence, with joint access to the incident records. Two isolated copies of an equal string would not supply this.

### What is fixed, conditional on the form of the interaction?

Assume a Hermitian pair term bilinear in the two unit-weight withdrawal maps and their adjoints, one factor from each record, with constant coefficients, invariant under record exchange. Require disjoint records to have zero off-diagonal coupling. Up to a real scale the sole off-diagonal possibility is $V$.

To see this, both withdrawals commute with each other, since they must remove different shared leaves. Their adjoints likewise commute. The double gain and its adjoint have a complex coefficient and its conjugate. The remaining two Hermitian combinations are $V$ and $W_1 W_2^\dagger+W_2 W_1^\dagger$, each with a real coefficient by exchange symmetry. On the disjoint pair `(x,y)` the double gain reaches `(xy,xy)`. The gain-first mixed term reaches `(xy,empty)` and `(empty,xy)`. These outputs are distinct and $V$ vanishes. Silence on disjoint inputs eliminates both competing coefficients. Empty denotes a root-only record. This argument uses the full record space, including root-only records and at least two leaves. It does not force the remaining scale to be nonzero.

**Boundary with the archive.** Neither joint move below is a stock deletion. Each adds one membership, and `factor` rejected all eight directed elementary transitions. In a finite chart basis a Hermitian generator with off-diagonal support confined to strict withdrawals has no such entries, because its reverse entries would be gains. The new premise is treating common legal consequences as amplitudes for a joint physical transformation. The original directed code alone does not supply that premise.

## 2. A broader class and its conservation laws

Allow any uniform elementary Hermitian term on two records and two nonroot leaves. In a nonzero off-diagonal entry require both records to change, the union to be preserved, and the two records to share a leaf on this portion both before and after. Require invariance under exchange of the two records and exchange of the two leaves, with no spectator-dependent weights. This is a specific locality assumption, stronger than relabeling symmetry alone.

There are just two independent off-diagonal amplitudes. On this portion of the records the moves are

| Amplitude | Input | Output | Individual leaf multiplicities |
|---|---|---|---|
| $u$ | (xy, x) | (x, xy) | Fixed |
| $v$ | (xy, x) | (y, xy) | One decreases and the other increases |

Include inverses and renamings. A shared one-leaf union cannot change both records and stay shared. With two leaves, a full pair `(xy,xy)` cannot change both and retain both coverage and contact. The remaining possibilities have three occupied incidences. Of these only the displayed two alternatives change both rows from `(xy,x)`. A record swap reverses the first type and a simultaneous record and leaf swap reverses the second, so Hermiticity makes both coefficients real. The pair construction in section 1 is precisely $u=0,v=g$. One can add a real diagonal invariant under the renamings.

Every elementary move preserves the union of its two rows and total incidence count. For each leaf the projector onto its absence from **all** rows commutes with each term individually, hence with their sum, even when individual terms on overlapping pairs do not commute. No one reads that projector to decide a move. If the finite Hermitian law generates $U(s)=\exp(-isH)$, this evolution also preserves all global inner products, including for coherent inputs. These are distinct claims. Coverage by itself does not preserve quantum information. Unitarity here is an assumption about how to realize the model.

A control with no joint interaction is instructive. Suppose a sum of independent private generators preserves each leaf's absence sector and acts on the full chart space. A single-row matrix element losing x would leak to the absent sector when every other record lacks x. Other private terms cannot cancel this particular change of row. Hermiticity excludes the reverse gains too. All private generators are diagonal in membership, although they can still change phases. A physical joint term is substantive.

## 3. The new contact is necessary for a whole class of outcomes

Take $S=(a,abcd,bcde)$ and $T=(abe,bcd,cde)$, forgetting the names of all rows and leaves. For each configuration use the normalized uniform quantum superposition over its distinct renamings. The orbit sizes are 120 and 180 respectively. A classical mixture over names is tested separately below.

Each elementary operation transfers a unit of row size. From sizes (1,4,4) to (3,3,3) requires at least two terms. At order two each large record must give once to the small one. Initially only the second can do that. It makes one of b,c,d available to the first. This shared leaf is the **only** contact that allows the third to give to the first. Freezing eligibility to pairs that met initially sets the entire second-order contribution to zero.

For each choice of first gain, the third can then supply either of the other two leaves among b,c,d or e. The target is characterized by all three row sizes being three and leaf multiplicities (2,2,2,2,1) in some order. Indeed, the row with the singleton omits two doubletons, and each other row omits one. This fixes the configuration up to renaming.

| First, second | Ways per labeled source reaching the target orbit | Reason |
|---|---:|---|
| $u,u$ | 9 | All choices preserve multiplicities. |
| $u,v$ | 3 | The second gain must be e. |
| $v,u$ | 0 | The first gain leaves a triple that the second step preserves. |
| $v,v$ | 3 | The second step removes the triple and must duplicate e. |

Multiplying the sum by $\sqrt{120/180}$ gives the exact normalized matrix elements

$$
\langle T|H|S\rangle=0,\qquad
\langle T|H^2|S\rangle=\sqrt6(3u^2+uv+v^2).
$$

The factor is $(v+u/2)^2+11u^2/4$, strictly positive for every real pair except zero. Diagonal terms cannot enter at this order. Destructive interference is possible on other inputs. For example, from `(ab,ac)` to an anonymous pair of sizes (1,3) the summed weight per source is $2(u+v)$, zero at $u=-v$.

**Statement requiring no clock.** Every $H$-invariant subspace containing the specified input contains a vector with a nonzero projection on the target. Equivalently for this calculation, some spectral projector of $H$ has a nonzero matrix element between the two states, since otherwise every power would vanish between them. This is an algebraic dependency. It makes no assertion of a realized history.

**If continuous evolution is supplied**, the target probability for the coherent orbit input starts at $\frac32(3u^2+uv+v^2)^2s^4+O(s^6)$. For an incoherent uniform mixture of source names, measuring membership in the target orbit gives $(9u^4+3u^2v^2+3v^4)s^4/4+O(s^6)$ because the 15 paths per labeled source have distinct endpoints. The coefficients differ, but both are positive for a nonzero interaction. Reality of the matrix makes the probabilities even in $s$. Neither calculation picks an interaction time. A nonstationary starting configuration and the evolution law remain premises. The orbit test is a diagnostic, with no claim of a local measurement procedure.

## 4. What fails when an assumption changes?

- Zero coupling and a diagonal law both preserve coverage and distinguishability. Neither changes the memberships.
- A nonzero alternative can conserve even individual multiplicities and remain silent at this input. Use only $u$ moves and require exactly two common leaves across the whole pair. Exchange of an exclusive leaf keeps the shared set fixed, so this is reversible. The initial overlaps are 1, 0 and 3. The rule is active on 2,700 of 3,915 tested charts but silent here. This control uses spectator data outside the elementary term.
- Keeping the old eligibility list removes all 1,800 two-step contributions. The distinction is between current contact and a frozen initial list.
- With only delayed separate decisions, some snapshot-safe rules lose a leaf. [The delayed-withdrawal analysis](DELAY.md) gives a precise criterion and a four-leaf exhaustive check.

A related established technique is [particle-conserving facilitated hopping](https://arxiv.org/abs/2210.15607) on supplied lattices. The calculations here address a different question about contact defined through the records themselves. No claim of priority or experimental verification is made.

## 5. Reproduction and evidence boundary

Run `python3 -B verify.py` from this directory in the repository with Python 3.10+ and no third-party packages. The parent commit is `d1317ea94c7406288b4f42ffac32e82f7b15d4c1`. The verifier checks the archived source blob and compares all four program outputs with saved text. No network, AI call or simulation of a physical apparatus is required.

| Test | Finding |
|---|---|
| [Pair classification and paths](exchange.py) · [output](exchange.txt) | 256 entries, 8 directed off-diagonals in 2 real classes. All 120 source renamings, 180 possible target renamings, 1,800 paths. |
| [Stock withdrawal reconstruction](common_result.py) · [output](common_result.txt) | All 1,024 pairs on five leaves, 5,120 withdrawal attempts, 2,560 accepted. The cross products give exactly 2,560 directed terms. |
| [Separate incidence implementation](crosscheck.py) · [output](crosscheck.txt) | All 3,915 full-coverage three-record states with nine memberships, 20 symmetry classes, 45,360 directed terms of each type. All 45,360 $v$ terms agree with the stock reconstruction. Signed-weight check at 169 points. |
| [Delayed decisions](delay.py) · [output](delay.txt) | Of 1,215 four-leaf rules safe on a common snapshot, 286 survive arbitrary delays under the stated model. |

The code and proofs are exploratory. A second implementation checks the result within this research packet. Independent project review and the physical bridge remain open. A direct next test is whether an inherited physical operation generates the cross term between two withdrawals with a common result, while keeping disjoint pairs silent, without inserting an adjoint coupling by hand.
