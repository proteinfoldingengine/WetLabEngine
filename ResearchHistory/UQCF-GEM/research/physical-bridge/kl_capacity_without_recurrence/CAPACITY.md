# How much record space is required for a finite star?

These counts concern addressed configurations reachable by the [union-preserving atomic edit](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L23-L27). The calculation contains no interaction rate, maximum entropy postulate or recurrence requirement.

## Exact count

If the current holder sets are Hₗ of sizes hₗ ≥ 1, then a possible descendant independently retains any nonempty subset of each Hₗ. Every assignment is reachable since one may remove each discarded membership in any order, retaining a final witness throughout. Thus

    D = ∏ₗ (2^hₗ − 1)     distinct descendant states, including the input
    T = ∏ₗ hₗ             terminal states, one holder per leaf
    B = Σₗ (hₗ − 1)       length of any maximal removal path.

D and T are counts of states, not orders of events. B = 0 gives D = T = 1. With k leaves and two holders per leaf these become 3^k, 2^k and k. The rule by itself imposes no fixed bound on k.

## Exact minimum for an optional compression task

Suppose every descendant is an orthogonal input with the same initial auxiliary state. Require each input to finish in a legal terminal configuration, with global inner products preserved. Allow any assignment consistent with reachability. Under these assumptions the minimum auxiliary dimension is

    r = ceiling(D / T).

Necessity follows from D ≤ Tr. For sufficiency, let each input divide unit mass uniformly over all its reachable terminal configurations. Independent permutations of the original holders of each leaf preserve this bipartite graph and act transitively on terminals. Hence each terminal receives total mass D/T. This symmetry concerns the abstract assignment problem. It need not be a physical relabeling of the entire atlas.

Replace each terminal by r slots and split its mass evenly. Each slot receives at most one unit. The neighbors of any subset of inputs therefore contain at least as many slots as there are inputs in the subset. [Hall's matching theorem](https://math.mit.edu/~fgotti/docs/Courses/C.%20Combinatorial%20Analysis/30.%20Matchings%20and%20Hall%27s%20Theorem/Matching%20and%20Hall%27s%20Theorem.pdf) guarantees an injective assignment. A terminal input can only map to itself on the chart. Permute its slots to put it in the blank slot. Extend the resulting assignment linearly. This gives the desired isometry on ready inputs. Its extension on all other inputs is unspecified.

For the original 968 leaves each initially held by 25 charts, the exact integer r is the ceiling of ((2²⁵−1)/25)⁹⁶⁸. Its minimum binary register width is 19,705 qubits. This number concerns a hypothetical simultaneous encoding of the entire descendant universe in one specified channel. It is neither a measured capacity nor the earlier 24-qubit task. [Integer and small matching checks](capacity.py) · [Output](capacity.txt)

## Symmetry can raise the minimum

For one leaf held by three charts, D = 7, T = 3, so r = 3 under the preceding assumptions. Requiring covariance under every permutation of the three holders, with an invariant ready input and product action on output, raises the exact minimum to four.

The input has three independent invariant vectors, the sums over subsets of each size. An invariant output is fixed by its tag at chart 1, which must be fixed by the permutation exchanging charts 2 and 3. Conversely any such tag gives an invariant output by transport to the other two charts. With only three tag dimensions, all three must be fixed by this exchange, hence by every conjugate transposition. The tag action would be trivial. The two inputs {1,2} and {1,3} would then have identical nonzero amplitudes at their only common survivor, chart 1, contradicting orthogonality.

Four dimensions suffice. Use two invariant tag directions for the singleton and full-set inputs. Use the two-dimensional sum-zero plane in three coordinates for pair inputs. At survivor j of the pair {i,j}, let k be the other chart. Take the normalized sum of the two orthogonal unit vectors (3eⱼ−1)/√6 and (eᵢ−eₖ)/√2. The other possible pair at survivor j reverses the second vector, giving orthogonal tags. Use equal amplitudes for the two survivors. The [witness](symmetry.py) checks every column, legal endpoint and all six permutations. [Output](symmetry.txt)
