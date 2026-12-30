# Independent assessment and integration checks

The [independent assessment](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8042907936) is for [this reviewed draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/4e071d71db74467c6a93ed2071a13db7e661fc10/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#4195-can-the-relationships-exclude-their-own-center) at `4e071d71db74467c6a93ed2071a13db7e661fc10` and [these six files](https://github.com/proteinfoldingengine/WetLabEngine/blob/be02c453993b363b2899e27332a31ab4ef897026/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_center/README.md) at `be02c453993b363b2899e27332a31ab4ef897026`. The provisional subsection labels on that draft are 4.19.5 and 4.19.6. The stable research ID is F16/Q02-R28-INTRINSIC-CENTER.

Grok reproduced and conditionally supported both sections. Two clean replays matched the 540-byte transcript. The reviewer separately tested the scalar proof, inactive states, pair equivalence, commutator identity, auxiliary control, connected and disconnected recovery, and the limits on physical interpretation. The general recovery result is an analytical proof. No enumeration of all encodings is claimed.

The manuscript clarifies that the commutator mean uses the minimizing weights, which may include zeros. The reviewer added the distinguished ray of triple H as a fourth member. Its weight is zero, and averaging half the squared commutator norm uniformly would give 1/24 instead of 1/18. The integration replay confirms this and two unequal-weight variants in the review's ray order. [Output](INTEGRATION.txt).

One wording correction to the review's closing falsifier list is important. Matching **each pair separately** by a unitary while having different center membership is the demonstrated phenomenon. It would falsify sufficiency of pairwise comparisons alone, not our result. A **single common unitary** matching two whole families while changing center membership would contradict unitary invariance. The review's item 4 makes that distinction correctly.

## Additional checks by the integrating author

These checks are separate from the independent verdict. Reproduce with `python3 -B check_integration.py` using SymPy and enabled assertions. The [script](check_integration.py) uses explicit mixtures and verifies optimality against every input.

### Holding a qubit fixed

Use the three base states of the tetrahedron in [§4.19.1](../collective_idle/README.md). In the original coordinates their equal mixture is diag(1/3,2/3). Compare two possible lists of four states.

* Add the original apex |0⟩. The equally weighted four-state mixture is I₂/2 and V = 0.
* Add the opposite ray |1⟩. Each base state now has overlap 2/3 with the fourth, compared with 1/3 originally. Every mixture therefore gives the projector onto |1⟩ expectation at least 2/3, while I₂/2 gives 1/2. The base mean attains the trace-distance lower bound 1/6. Its purity is 5/9, its V is 2/81 and the fourth state has zero weight at the optimum.

Both families occupy the same two dimensions. The coordinates are a convenient representation of the relationships. The second list is a separate configuration. No physical map between the two is asserted. The first list is consistent with staying centered.

### Disconnected inputs

Adjoin an orthogonal fourth ray to the excluded triple H. Its optimal mixture gives the H block weight 2/3, with minimum purity 1/3 above the four-dimensional center purity 1/4. Attach a uniform two-dimensional auxiliary only to the first block. The recovery discards that auxiliary on its block and leaves the orthogonal ray intact. The optimal first-block weight is now 4/5. Minimum purity 1/5 exceeds the seven-dimensional center purity 1/7. The optimum weights changed while the conclusion survived.

### Interpretation

The calculation assumes a finite quantum family and ordinary mixtures. It determines a static internal distinction. It neither explains why a given family exists nor forces a new record, physical change, interaction or ordering. The working text leaves the adopted edition unchanged.
