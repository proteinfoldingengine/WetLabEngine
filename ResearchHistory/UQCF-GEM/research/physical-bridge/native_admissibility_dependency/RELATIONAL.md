# Stationary records and conditional precedence

15 December 2026. Exploratory follow-up to d781bcf1b8fdc9c4a5027c21fb59a8c2f8441b46. See RELATIONAL_PROTOCOL.md, PREFIX_PROTOCOL.md, STATIC_SECTOR_PROTOCOL.md and LEAF_SECTOR_PROTOCOL.md. All claims about withdrawal legality use the inherited [v16.26 function](../kl_leaf_access/stock/atomic.py). The conservation rule preserves which nodes are represented somewhere. It makes no promise that incidence histories are quantum mechanically reversible.

## Three logically separate questions

Can a static record determine another record's available edits? Yes. Can the structure determine precedence without a timestamp? Yes, given the rooted views and the inherited choice of deletions. Must a physical occurrence take place, or is a directed history observable from the stationary state alone? Neither follows.

## Recovering all possibilities from fixed records

Take a rooted tree with root r and chains r-x-y-z and r-w. Give z and w to separate sole holders. These roles distinguish the two rows without their labels. This is a selected family of inputs. No starting row contents beyond those constraints, endpoint or scan order are required. The z holder must include r,x,y,z and excludes w. The w holder must include r,w and excludes z. Its only possibilities are:

|Optional records of w holder|All legal withdrawals in whole family|Root minimum cover|Trigger on proposed edit|
|---|---|---:|---|
|x and y|w holder loses y|1|false|
|x|w holder loses x|1|true|
|none|none|2|inapplicable|

The first proposed edit is quiet but exposes the only consequential edit. Since y requires x, y present and x absent is forbidden. Both y and x remain represented at the other holder. Once the w holder loses x, both rows are needed to cover x,w. Both labelings give the same relation and the first example also passes all 48 vertex and chart relabelings. An empty history is admissible in every row of the table. None of the three configurations has to be chosen as the actual initial condition.

For any finite rooted tree with each global leaf held by one chart, the assignment of these leaves is preserved by all legal deletions. Each chart contains the root and every ancestor of its assigned leaves. Every other internal membership is optional subject to ancestor closure. It has a descendant leaf held by another chart and hence another holder. Whenever an optional membership is terminal in its chart it can be deleted. This derives the whole deletion graph from the fixed records and the tree. Each chart may have all internal memberships or just its required paths. These give the unique maximum and minimum respectively. Every state can reach the minimum by deleting terminal optional memberships, and every state is reachable from the maximum by pruning unneeded branches. The graph is connected when edge orientation is ignored. No physical motion is needed to specify this relation. This reduction assumes the fixed leaf assignment and inherited ancestry. A shared leaf can change its holder set.

The [leaf census](leaf_sector.txt) checked 745 assignments over indexed parent arrays through five vertices (two to five vertices, parent index below child, two or three ordered charts, repeats permitted). Of these, 563 had more than one state. All 2685 states and 2912 directed edits agreed with the independent path construction.

## Exact change of the menu

For any allowed removal of node c at row i, a new edit appears exactly when its parent p is nonroot and c was the last child of p in that row. The unique gain is removal of p there. The other holder of c necessarily retains p. Other rows retain their own terminality and cannot gain an edit from a withdrawal elsewhere. A different already legal edit can be disabled only at another holder of c when initially exactly two held it. Both effects can occur together.

For any proposed set of membership removals with valid remaining rows and preserved union, every allowed ordering and only those orderings remove each local descendant before its removed ancestors. Necessity follows from terminality. Sufficiency follows because each intermediate row contains its final row, the remaining union stays covered, and at each step all local descendants of the selected node are gone. This is conditional partial precedence. Incompatible alternatives need not be ordered.

The [replay](relational.txt) reconstructed all 7898 prior rooted inputs. Of 40912 withdrawals, 6016 enabled a new move, 20472 disabled a different row's move and 4405 did both. 46 sole moves exposed another sole move. Eight of those went from quiet to triggering. Stars had no gains among 12348 edits. These are counts of indexed cases, not physical rates.

## Static controls

In a single four-row chain atlas r, rx, rxy, rxyz, the two legal changes both give a row type already present. The rxy holder must lose y before it can lose x. The initially available moves at the two different rows commute. The mere presence of both records gives no evidence of past events. Six parent trees fit the same four rows. Three require y first on rxy, three admit either order. Thus row membership alone is insufficient. In the four-row version with w the other copies change cover behavior. Only two of five moves match already present rows and neither match triggers. The two-chart trigger must not be transferred to that example.

For a separate stationarity test, model the three possible configurations of the two-chart example as orthogonal basis states. Represent each undirected adjacent pair by a swap. The common fixed vectors have equal coefficients along each edge, giving a one-dimensional space by connectivity. The normalized uniform superposition is stationary under both swaps. The uniform incoherent mixture is stationary too and gives the same chart probabilities. Interchanging endpoints preserves the undirected swap family. Only constant diagonal observables commute with both swaps. The swaps are an added mathematical test of compatibility with stationarity, not stock withdrawals, a derived quantum law or a clock.

## Direct test inside the earlier stationary states

Use the [prior stationary reflection](STATIONARITY.md) and either stationary sign or their equal mixture. For either participant conditioned on its holding both leaves, the other holds both with conditional weight 4/5 and neither with weight 1/5 (unconditional joint weights 1/2 and 1/8). The receiver's entire row is identical. Its stock legal count is two or zero respectively. The full record distinguishes these possibilities and the local row cannot. This is a conditional distribution on compatible chart predicates, not an event probability or a signal. Neither the sign nor coherence between the two branches is needed for this statistic.

Diagonal record observables commuting with the reflection Q satisfy (d_i-d_j)Q_ij=0. All nine occupied chart-tag basis elements lie in one connected component of size 13, so every such observable has a single value on the support. More generally any observable commuting with Q has the same statistics on a and Qa. This rules out that specific invariant readout, without requiring all physically possible measurements to commute with Q.

## Reproduction and scope

Run python3 relational.py and python3 leaf_sector.py with assertions enabled and NumPy. Compare stdout with relational.txt and leaf_sector.txt. The first imports the prior stationarity audit. A second AI read-only check reviewed the local scripts and their output. No independent external replication, full workflow or merge closure. The open physical question is whether a native participant has access to the conditional relation and can use it, with no external record selection or imposed dynamics.
