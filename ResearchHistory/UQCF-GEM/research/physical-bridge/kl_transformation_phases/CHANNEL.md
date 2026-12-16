# A phase difference compatible with global information preservation

## Which records are unavoidable in the one-step model?

Take the ordered chart space and allow each chart s to stay or make one stock withdrawal. Each arrow must have positive probability for this test. Write a quantum isometry as

$$
V|s\rangle=\sum_{t\in D(s)}|t\rangle|r_{ts}\rangle
$$

where D includes the source and its immediate destinations. The vectors may have arbitrary norms consistent with isometry.

Two distinct sources have at most one common output. For different withdrawal counts only successive counts can overlap, at the higher-count source itself. At equal counts, a shared output must have two parents, obtained by reversing one step in either noncentral coordinate. The parents differ in exactly those coordinates. The outward direction selects the unique common child. [Exhaustive check](graph.txt) gives 244 disjoint pairs and 56 with a single overlap.

For a shared output t, column orthogonality reduces to $\langle r_{ts}|r_{tu}\rangle=0$ for distinct s and u. At any terminal corner two incoming arrows and the compulsory unchanged terminal input therefore need three orthogonal directions. Even after dephasing the chart, **the joint endpoint and full receipt preserve perfect distinction of basis inputs**. This conclusion concerns basis records, not superpositions. It does not give an actual participant access to the receipt alone.

Three directions suffice. Use one for stay and one for each edited branch. At a given endpoint the branch uniquely identifies the predecessor. Set

$$
V|s\rangle=b_s|s\rangle|0\rangle+
\sum_{s\to t} a_{ts}|t\rangle|j(t,s)\rangle ,
\qquad b_s^2+\sum_{s\to t}|a_{ts}|^2=1 .
$$

Here j identifies branch 1 or 2. Take stays real positive and all arrow magnitudes positive and symmetric. All phases from the [main proof](README.md) are possible. The columns have disjoint joint basis supports, so V preserves every inner product. It extends to a unitary on the chart and three-dimensional record with a common blank input, without constraining the unused columns to be withdrawals. The isometry respects branch permutation on the tags and holder exchange acts trivially there. A symmetric unitary extension also exists. The blank input subspace and its image carry equivalent representations, so their orthogonal complements in the same finite representation are equivalent by cancellation of irreducible multiplicities. This is an existence proof. It neither selects the extension nor mandates a transition.

## Why this is more than a change of coordinates

Trace out the receipt and write the resulting linear channel on the matrix units $|s\rangle\langle u|$ as a matrix S. With the three tag coefficient matrices $A_j$ this is $S=\sum_j A_j\otimes\overline{A_j}$ in ordered-pair coordinates. An entry either stays on both coordinates or advances both on the same branch. Each nonzero entry gets only one such contribution. Consider

$$
M_3=\operatorname{Tr}[(S^\dagger S)^3]=\sum_k\sigma_k(S)^6 .
$$

This scalar is unchanged under separate unitary changes of the input and output operator bases. A common unitary on the discarded receipt also leaves the entire channel unchanged. The power here evaluates a polynomial of a single map, without assuming repeated use, a time parameter, a measurement or a preferred input. A controlled transformation on the receipt conditioned on the endpoint is a different joint operation and can change the channel.

**Strict inequality for any common positive magnitudes with this receipt.** For the positive real assignment, every nonzero term in the expansion of the trace is positive. With phases, the absolute magnitudes of all terms stay fixed, so the sum of their real parts cannot increase. A single term with nontrivial phase gives a strict decrease.

Pair a ket square with any bra square, ordering both by horizontal then vertical versus vertical then horizontal. Write p, x, y and t now for the ordered ket-bra pairs of starts, horizontal intermediates, vertical intermediates and ends. The trace includes the product

$$
S_{x p}\overline{S_{x x}} S_{t x}
\overline{S_{t y}} S_{y y}\overline{S_{y p}} .
$$

Its phase is the ket W times the conjugate bra W, since the two stays are positive. Any nontrivial loop can be paired with one of the eight symmetry-fixed loops. Thus every nonflat case has strictly smaller $M_3$ than the positive case with the same magnitudes. This establishes inequivalence of reduced channels under those basis changes. The scalar need not distinguish all nonflat assignments from one another.

An equivalent single-chart ratio uses $a_{xs}a_{tx}b_y/(a_{ys}a_{ty}b_x)$. It cancels even independent input and output chart rephasings and constant tag phases. With positive stays its phase is the earlier W.

## Replay and countercontrol

The numerical example weights every permitted output of s, including stay, equally. Put $d_s=1+\#\mathrm{out}(s)$ and $D_{(s,u)}=d_s d_u$. For real signs $S=M D^{-1/2}$ with integer M. Then $S^\dagger S$ is similar to $M^\top M D^{-1}$. The [script](channel.py) clears denominators and computes the traces of its first three powers with Python integers and exact fractions. A separate dense NumPy calculation checks those values. The second and fourth singular-value moments coincide in these controls. The sixth differs.

If instead an orthogonal flag labels every pair (s,t), tracing flags gives the chart output

$$
\sum_{s,t} \rho_{ss}\,p(t|s)\,|t\rangle\langle t| .
$$

Every phase drops out. Conditional on using physically orthogonal full receipts, storing more route data can remove chart sensitivity to phase. The stock function returning the before and after data to a software caller does not prove that this is the physical implementation. Neither receipt convention follows from global preservation alone.
