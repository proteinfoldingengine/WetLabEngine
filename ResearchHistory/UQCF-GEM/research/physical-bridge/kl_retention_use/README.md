# Does a shared intermediate have to retain and use its origin?

UQCF-GEM · Exploratory research · December 15, 2026 (Arizona) · Independent review pending

**Retention can be forced while use remains optional.** At the exact intermediate in the [previous fork](../kl_fork_amplitudes/README.md), two orthogonal inputs cannot both arrive with positive weight in the same single chart direction under the inherited output support. Even allowing every existing chart with the same menu of legal withdrawals gives too little room for all renamed inputs if each keeps its own private bypass. Changing where the bypasses can go allows a reversible code on existing charts. Its origin record can be visible or invisible to the inherited trigger.

## The one-use constraint

Let V preserve inner products, and let M be a common output sector for two orthogonal inputs X and Y. Write P for projection onto M. Then

$$
\langle PVX,PVY\rangle=-\langle (I-P)VX,(I-P)VY\rangle.
$$

If the other outputs are disjoint, both sides vanish. Two positive arrivals require two orthogonal directions in M. The induced distinction is mathematically recoverable on that sector. No readout, occurrence or continuing access follows. If the other outputs overlap, cancellation across sectors can leave even identical conditional states in M. For example $(M+L)/\sqrt2$ and $(M-L)/\sqrt2$ are orthogonal while their components in M coincide. This is why global distinguishability alone cannot force local retention.

## The unchanged chart fork

The tree has edges 0–1, 0–2, 1–3 and 3–4. Digits are memberships, slashes separate rows. In the [stock fork](../kl_branch_origin/README.md), X = 01/0123/0134 and Y = 013/012/0134 can each withdraw into M = 01/012/0134. Their only other results are distinct L = 0/0123/0134 and N = 013/02/0134. With one direction per chart and no independent storage, each input by itself can reach M. Reversibility forbids positive arrival from both in one isometry with this support. Adding a distinct idle option per input leaves the argument intact.

We then relaxed the visible intermediate to mean the full set of legal named withdrawals, without prescribing a final chart. Exhaustive evaluation of all 259 ordered covering charts with three rows, including repeated rows, gives exactly three with this same menu. Only the first two rows may withdraw vertex 1. Index M by the location of the unique global leaf 2. Use * for the third row, which also holds 4.

| Carrier | Chart | Trigger if first row withdraws | Trigger if second row withdraws |
|---|---|---:|---:|
| $M_1$ | 012/01/0134 | 1 | 0 |
| $M_2$ | 01/012/0134 | 0 | 1 |
| $M_*$ | 01/01/01234 | 0 | 0 |

These values came from [atomic](../kl_leaf_access/stock/atomic.py). All three start with cover number one. The trigger checks whether the old minimum covers all fail after the withdrawal. The menu is coarser than the complete chart or the trigger profile. Holding the exact chart fixed leaves only one direction. Keeping the original leaf holders fixed also excludes the alternate carriers.

### Four arrivals into three directions

Exchange the two short rows as well. Write $X_j,Y_j$ for the two origins when short row j holds leaf 2. X has vertex 3 in that same row, Y in the opposite short row, in addition to the long row. The four origins are distinct. Each has one private bypass $L_j$ or $N_j$, all distinct. The stock move preserves the holder of leaf 2.

Even granting each source arbitrary access to the three menu carriers, keeping all four bypasses private forces four pairwise orthogonal projected vectors. At most three can be nonzero. With short-row exchange covariance each origin type is present twice or absent twice, so **at least one entire type must have zero arrival**. The proof only requires symmetry of positive support. The labeled basis and row permutation action are assumed. Collapsing relabeled charts to one state would change the problem.

## What changing the routing buys

Retain exactly the existing chart space. Set

$$
M_+=(M_1+M_2)/\sqrt2,\quad L_-=(L_1-L_2)/\sqrt2,\quad N_-=(N_1-N_2)/\sqrt2.
$$

For real $c^2+s^2=1$ and $\epsilon_1=1,\epsilon_2=-1$ define

$$
VX_j=(cM_+ + sM_* + \epsilon_j L_-)/\sqrt2,\qquad
VY_j=(-sM_+ + cM_* + \epsilon_j N_-)/\sqrt2.
$$

The four columns are orthonormal. In each family the two signs share a bypass direction that cancels the common-sector overlap. Different families have orthogonal menu records and disjoint bypasses. The map commutes with the short-row exchange and extends over tree and row renamings. Its inputs and outputs occupy disjoint chart subspaces, so exchanging each source with its image and fixing the orthogonal complement extends it to a unitary. There is no new dimension, clock, hidden label or required terminal. The transformation does **supply** coherent access to both bypasses within a family and permits redistribution of leaf 2. It is outside the deletion-only dynamics.

Every input reaches the menu sector with probability 1/2. Conditional on that sector, the X and Y records are orthogonal for every parameter. The chart distributions over $M_1,M_2,M_*$ are respectively $(c^2/2,c^2/2,s^2)$ and $(s^2/2,s^2/2,c^2)$. Either legal row query has a trigger probability gap of $|c^2-s^2|/2$. No preference between the two short rows is needed for this difference.

| Parameters | Conditional trigger probabilities X and Y | Absolute gap |
|---|---|---:|
| $c=1,s=0$ | 1/2 and 0 | 1/2 |
| $c=3/5,s=4/5$ | 9/50 and 16/50 | 7/50 |
| $c=s=1/\sqrt2$ | 1/4 and 1/4 | 0 |

The last two cases occupy the same chart support. In the last, *every* chart-diagonal test on arrival gives identical statistics. The sign remains globally distinguishable. This does not prove blindness of all coherent measurements or of the bypass sectors. The inherited trigger was evaluated as a diagnostic with each legal query supplied. No actual subsequent call is assumed or derived. The sector is a mathematical restriction, without a proposed monitoring apparatus.

## Research context and verification

The [overlap update](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759575202) distinguishes orthogonal arrivals at individual joins from nonzero overlaps under a compressed terminal code. The [dimension update](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759778879) separates logical indexing from independent physical directions. Our result uses a different three-row fork and tests the stock trigger on complete existing chart states. No identification with a P1 physical receiver is claimed.

Run `python3 -B check.py` with Python 3.10+ in this folder and compare with [results.txt](results.txt). The [audit](check.py) imports the blob-checked stock implementation via the original scan, verifies the menu and trigger table, replays all 72 renamed blocks and checks 101 rational rotations and the equal-weight control. Parent commit `d9b13cae6b3528cb3e5fbd2abe5d254e63e61f22`. The next unresolved question is whether any inherited operation joins the private bypasses or redistributes an existing incidence in a way that exposes the origin without an imposed decoder.
