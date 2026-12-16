# Does a common permissible consequence force coupling?

UQCF-GEM · Exploratory follow-up to [joint conservation](../README.md) · 15 December 2026, Arizona. Independent project review pending.

**No, even if every legal withdrawal has positive probability.** A shared visible outcome can carry different physical records of its origin. The exact minimum record dimension below shows what this counterexample costs. A complementary result shows when the shared outcome *would* require direct mixing, without assuming a Hamiltonian.

## What is being tested

Take a finite pair of star records over $d$ possible nonroot leaves. The root is implicit. Use the [archived membership test](../../kl_leaf_access/stock/atomic.py), ignoring administrative fields. A single withdrawal deletes one occurrence of a leaf currently present in both records. A configuration is a basis vector. A visible output is its configuration with any auxiliary state ignored.

For a reversible one-use map $U$ with a blank input record, direct transfer from P to Q means a nonzero projection of $U|P,0\rangle$ onto the visible Q sector. This operational definition avoids choosing a Hamiltonian or a time parameter. It is narrower than all possible physical interaction. A record can interact with its complement even when transfer between two sources vanishes.

For the [previous example](../README.md), suppress the spectator third record. Use $P=(a,abcd)$, $Q=(ab,bcd)$ and $R=(a,bcd)$. P loses a in the second record, Q loses b in the first. R is the sole shared single-withdrawal result. The previous candidate $W_2^\dagger W_1+W_1^\dagger W_2$ assigns this overlap a nonzero weight by construction. We test whether that assignment is necessary.

## An active counterexample using only the removed leaf as a record

Let $E(S)$ be all legal withdrawals from S, represented by (result R, removed leaf x). For each nonterminal S define

$$
|f_S\rangle=\frac{1}{\sqrt{|E(S)|}}\sum_{(R,x)\in E(S)}|R,x\rangle .
$$

Swap $|S,0\rangle$ with $|f_S\rangle$ and fix the orthogonal complement, including terminal blanks. This defines one unitary without any dynamical generator. Equivalently every block exchanges its blank with its uniform outcome direction and fixes directions perpendicular to both.

Why it works is local to the two records. In R the flagged x occurs exactly once. Adding x to the other row recovers its unique source. Thus no two sources share a flagged basis output. The construction commutes with row and leaf renaming if flags transform with leaves. No actor number, source table or preferred outcome is stored. The model supplies a pair domain, joint access, an auxiliary and a reversible map. Its purpose is to test logical necessity, not to derive an autonomous interaction.

For P and Q the same visible R occurs with probability $1/2$ each. One output carries a and the other b. The source blocks are orthogonal, $U^2=I$, and every power gives zero transfer between these two equal-grade sources. This remains true for a continuous interpolation obtained by assigning a phase to each block's antisymmetric direction. Global distinctions and leaf coverage survive. Gains on nonblank inputs are allowed in this extension.

A chosen readout can even show the same one-dimensional outcome from both inputs. In the plus and minus basis on the two R flags, each outcome has probability $1/4$ from either source. Their contributions to the output inner product are $+1/4$ and $-1/4$. A nonzero overlap in one component does not establish a net overlap or source transfer.

## Sharp size of the surviving record

Assume every eligible blank input produces just one legal withdrawal, every legal withdrawal has positive probability, and every terminal blank remains fixed. The output space over each visible chart has the same dimension D including the blank. Then

$$
D_{\min}=d+1.
$$

Choose a terminal R with each of the d leaves held exactly once. Its d immediate predecessors are obtained by duplicating any one leaf. Two distinct predecessors share only R as a one-withdrawal output. Indeed their incidence sets differ by one exchanged incidence, and their intersection has exactly the required output size. Consequently their nonzero projections over R must be pairwise orthogonal by preservation of inner products. Each is also orthogonal to the fixed terminal blank. This requires at least $d+1$ dimensions. The preceding construction attains the bound simultaneously for every chart. It needs no coherent erasure of the source differences.

This is a bound for the stated single-withdrawal channel. A different allowed output set, a physical environment outside the accounting, or zero amplitudes on allowed edges changes the problem. Insufficient capacity rules out that specification. It does not by itself select a different process.

## When coupling is forced without a Hamiltonian

Consider two orthogonal blank inputs P,Q with a common visible result R of probability p from each. Let $c$ be the absolute inner product of their **unnormalized** R components. Thus $0\le c\le p$. Assume all outputs outside R and the two source sectors contribute zero net cross inner product. Disjoint other outcomes suffice. Write $x$ for transfer probability P to Q and $y$ for Q to P. Orthogonality of the whole outputs and Cauchy–Schwarz require

$$
c\le\sqrt{(1-p-x)y}+\sqrt{(1-p-y)x}
\le 2\sqrt{\bar x(1-p-\bar x)},\qquad \bar x=(x+y)/2 .
$$

The second inequality is Cauchy–Schwarz on two real components. Solving gives

$$
\bar x\ge \frac{1-p-\sqrt{(1-p)^2-c^2}}2 .
$$

A nonzero coherent overlap with no other sector available to cancel it forces some transfer. If $c>1-p$ the assumed outputs are impossible. If the R components are on the same ray, $c=p$, so $p\le1/2$ and

$$
\bar x\ge \frac{(1-\sqrt{1-2p})^2}{4}.
$$

This last bound is sharp. Fix the antisymmetric combination of P and Q. Rotate their symmetric combination into a single R direction with cosine $\sqrt{1-2p}$ and sine $\sqrt{2p}$. That direction can be orthogonal to a fixed terminal blank. The two transfer probabilities equal the bound. At $p=1/2$ their mean is at least $1/4$. Equality of the two directions follows for this construction or under exchange symmetry. Without symmetry the bound concerns their mean.

The two controls consequently share a visible probability of one half. Perfectly distinguishing flags allow zero transfer. A single common ray with no additional cancellation forces at least one quarter mean transfer. The second control allows source transfers and hence goes beyond withdrawal-only output support. This conditional theorem neither supplies those permissions nor establishes a physical rate.

## Reproduction

Run `python3 -B check.py` here in the repository and compare with [results.txt](results.txt). The [audit](check.py) uses only Python 3.10+ and the parent packet. It checks the stock blob, enumerates all one- through five-leaf pairs, verifies unique recovery of each flagged output and checks the normalized swap blocks by exact rational identities. It checks 101 rational rotations saturating the common-ray bound. The dimension proof and inequalities apply beyond the finite runs.

For five leaves the 1,024 pairs supply 2,560 directed withdrawals and 2,560 unordered distinct source pairs with a common result. Of the latter, 1,280 involve opposite withdrawing records. These correspond to the 2,560 directed terms of the prior candidate. All those overlaps can coexist with zero transfer between the sources. Six record states including the blank suffice and are necessary for the specified channel.

**Open physical question.** Does an inherited operation force nonorthogonal records of the two alternatives while excluding any additional output sector that can cancel their overlap? The shared membership result and preservation of global information alone do not impose either condition. No physical bridge, experiment or independent review is claimed.
