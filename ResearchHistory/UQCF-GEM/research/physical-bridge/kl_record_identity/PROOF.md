# Access to relative phase under withdrawals

## 1. Support test for a missing subsystem

Fix a finite rooted tree with ordered holder slots. Each row is an ancestor-closed set containing the root, in canonical sorted order. The union is the entire tree. Equal rows are allowed. Use an orthonormal chart basis in the product of row spaces. For input s let D(s) be a nonempty allowed set of output charts. For any isometry of the form

$$
V|s\rangle=\sum_{y\in D(s)}|y\rangle|a_{ys}\rangle,
$$

the vectors on the right may include arbitrary auxiliary systems. Zero terms are allowed. Let J be retained rows, I the other rows, and retain all auxiliary systems. Consider any two input states with density difference $\Delta$.

**Claim.** All such isometries give identical retained states exactly when, for every $\Delta_{st}\ne0$, the possible restrictions $D(s)|_I$ and $D(t)|_I$ are disjoint.

Indeed the reduced difference is

$$
\sum_{s,t}\Delta_{st}
\sum_{y\in D(s),\ z\in D(t)}[y_I=z_I]
|y_J\rangle\langle z_J|\otimes|a_{ys}\rangle\langle a_{zt}|.
$$

Disjointness kills every term. Conversely choose orthonormal flags $(s,y)$ with amplitudes $1/\sqrt{|D(s)|}$. The retained entry labeled by any matching pair of flags and their retained rows is $\Delta_{st}/\sqrt{|D(s)||D(t)|}$ and cannot cancel. This proves sharpness even with all allowed outputs populated. It grants extra flags and joint coherent access to them, neither inferred from the model.

For the specific code $(|s\rangle\pm|t\rangle)/\sqrt2$ with distinct s,t, just one matching pair suffices for **possible perfect** retained discrimination when zeros are allowed. Choose these two outputs deterministically and retain orthogonal source flags on all columns. The discarded row vector then factors out of both code states. The remaining vectors with opposite signs are orthogonal. If the initial records are superpositions over many charts the criterion concerns possible nonzero bias, generally not perfect discrimination.

## 2. Eliminating the output search

Let $A_v$ and $B_v$ be the sets of row indices holding global leaf v in the two inputs. Suppose outputs must be legal descendants including self, or even terminal descendants only. The discarded projections intersect exactly when

$$
\forall v\text{ with } A_v\cap B_v=\varnothing,
\qquad J\cap A_v\ne\varnothing\quad\text{and}\quad J\cap B_v\ne\varnothing .
$$

**Necessity.** A leaf with disjoint owner sets cannot remain in a common discarded row. Each chart must keep the leaf somewhere, so each must retain a holder in J.

**Sufficiency.** Independently for each leaf with a shared holder, assign it to the same such holder in both charts. For a leaf with disjoint owners choose a holder in J in each chart. Construct each output row from its assigned leaves, all their ancestors and the root. The rows in I now coincide in both outputs. Every row is a subset of its input row and every vertex remains covered. Delete surplus tips in descending depth. A surplus vertex has no child required by that row's target, by ancestor closure. Union is preserved throughout since the target already covers the tree. These are legal atomic withdrawals. The outputs are terminal since every remaining nonroot tip is a globally unique leaf in that output. This proves both versions at once.

Consequently the smallest possible number of retained rows is the minimum size of a set hitting all the disjoint-pair owner sets. The empty family has minimum zero. Any disjoint pair forces at least two retained rows. With unique ownership, include both owners of every reassigned leaf. This gives a necessary condition on retained rows on a potential phase response, with no promise of an available implementation. The terminal construction is a proof of possibility only. Blindness applies without any demand for termination.

The scripts independently compare this test to actual sets of reachable and terminal charts obtained recursively from [atomic](https://github.com/proteinfoldingengine/WetLabEngine/blob/3811dae927977f21f726e46b0a9f12bd5521acd2/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L24-L38). They cover every pair and every retained subset for two and three ordered rows on the specified tree.

## 3. Why the graph differentiates the signs

For each branch, write the two row depths on that branch as digits. Full union gives precisely five alternatives 20,21,22,12,02. The allowed branch arrows are

$$
20\leftarrow21\leftarrow22\rightarrow12\rightarrow02.
$$

They act independently across branches since the only shared vertex is the fixed root. Write $c=|22\rangle$, $s=(|21\rangle+|12\rangle)/\sqrt2$, $a=(|21\rangle-|12\rangle)/\sqrt2$ and $u,v=(|20\rangle\pm|02\rangle)/\sqrt2$ respectively. The unit-entry branch adjacency d maps c to $\sqrt2 s$, s to u and a to v, annihilating u and v. Hence in this basis

$$
dd^\dagger-d^\dagger d=\operatorname{diag}(-2,1,-1,1,1).
$$

For $C=d\otimes I+I\otimes d$, the mixed terms in $K=CC^\dagger-C^\dagger C$ cancel. K is the sum of these two branch commutators. The records in the main text are $s\otimes s$ and $-a\otimes a$. Their eigenvalues are +2 and −2. The spectrum lies in [−4,2], so $(K+2I)^2/16$ is an effect with expectations 1 and 0. Choosing this normalization is optional. The two spectral subspaces already differ. These branch factors each span **both** holder rows. No one-row test follows.

For any number m of identical depth-two branches and two holders the same decomposition holds. The states $s^{\otimes m}$ and $a^{\otimes m}$ have respective eigenvalues m and −m. Their relative signs differ according to the parity of leaf assignment to the second holder. Cross terms in the density difference join assignments of opposite parity. Every such pair changes at least one private leaf's owner and therefore needs both holders by section 2. This extension is analytic.

## 4. What is supplied by coherent edge addition?

The ordinary chart program returns classical edit data. Its binary incidence matrix as an integer array is canonical given the chosen basis. Physical coherent addition with those equal phases is a further specification. C itself fails isometry, for example it annihilates terminal inputs. No application of the adjoint as a physical reverse operation is inferred.

Consider any complex weighted matrix on the same edges invariant under permutations of the two holders and of the two branches, acting without phases on the chart basis. Each split chart and each together chart in the example have no common immediate successor. They have exactly one common predecessor. It duplicates the leaf whose owner differs between those charts, leaving the other leaf with its common owner. The four such predecessors form a single orbit. Call the amplitudes from each into split and together $\alpha$ and $\beta$ respectively. Every split-to-together cross entry of the weighted K (split row, together column) is $\alpha\overline\beta$. Each orbit sum is normalized by $1/\sqrt2$, so the cross entry between the two sums is $2\alpha\overline\beta$. The plus-minus expectation difference is twice its real part. This tests mean response, not the whole spectral distribution in general.

Let U act by i on the two T charts and by one elsewhere. It commutes with the two relabelings. For $C'=UCU^\dagger$ the corresponding $K'=UKU^\dagger$ has the same spectrum. The two fixed records, expressed in the rotated eigenbasis, have equal weights on +2 and −2 since $U^\dagger|R_\pm\rangle=(|S\rangle\mp i|T\rangle)/\sqrt2$. Thus even the whole spectral distribution of that test is blind. This changes the test relative to fixed preparations. A simultaneous change of basis for states and test would preserve every prediction. The control concerns this discriminator only, not every possible joint observable.

For a second control, sum $A_e A_e^\dagger-A_e^\dagger A_e$ separately over the edge matrices $A_e=|t\rangle\langle s|$. The result is diagonal, indegree minus outdegree, zero on the four active charts. This is the contraction without cross-edge interference. A classical list of all edges does not specify that cross terms enter a physical read.

Nothing requires a clock, observer or executed comparison in these identities. Coherent preparations, a holder decomposition and forward support are hypotheses of this model. Removing the support restriction or allowing a physically implemented coherent joint test changes what can be detected.
