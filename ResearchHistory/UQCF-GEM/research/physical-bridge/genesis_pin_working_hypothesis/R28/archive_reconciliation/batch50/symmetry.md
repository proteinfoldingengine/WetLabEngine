# Which response does symmetry select?

The archived 7 × 7 periodic grid supports **three** independent linear rules from the coarse imbalance to a cycle. It supports **ten** when the input is itself a cycle. These are different domains. No measurement of strength, physical propagation or source identity follows from counting either space.

Run `python -B symmetry.py` with Python 3.10 or later for the [integer reconstruction](symmetry.py) and compare with the [saved output](symmetry.json). For an additional check of the declared graph, give the path to `ResearchHistory/UQCF-GEM/demos` from commit `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0` as the only argument. This reads two pinned files as data. Both modes produce identical standard output.

## Coarse imbalance or microscopic difference?

Use one positive horizontal and one positive vertical edge at each vertex. The boundary B assigns −1 at the tail and +1 at the head. The source Q is the space of vertex vectors summing to zero, of dimension 48. Every such vector is a boundary because the graph is connected. The cycle space Z = ker B has dimension 98−48 = 50. A change of edge description that leaves the source unchanged lies in Z.

[3237 · Linear rules on Q](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.28-coupling-space/README.md) uses the [signed action](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.28-coupling-space/representation_actions.py) and [cycle-valued constraint](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.28-coupling-space/coupling_gate.py). [3240 · Linear rules on Z](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.31-source-extension-minimality/README.md) takes the same [cycle target](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.31-source-extension-minimality/source_extension_gate.py). We regenerated all 49 translations combined with eight signed coordinate permutations.

For each symmetry g, the trace on Q equals its fixed vertex count minus one. The trace on oriented edges counts a fixed edge as +1 if its direction survives and −1 if reversed. Subtracting the trace on Q gives the trace on Z. As a second check, every cycle splits into a face boundary and a constant flow in each coordinate direction. There are 48 independent face boundaries because a linear combination with zero boundary has equal coefficients across every adjacent pair of faces. The two constant flows have independent directed totals, while all face boundaries have zero totals. Thus for every one of the 392 actions with linear part A,

`χ_Z(g) = det(A) × (fixed faces − 1) + tr(A).`

Both trace calculations agreed for all actions.

| Trace on Q | Trace on Z | Actions | Contribution to Q → Z | Contribution to Z → Z |
| ---: | ---: | ---: | ---: | ---: |
| 48 | 50 | 1 | 2,400 | 2,500 |
| 6 | −6 | 28 | −1,008 | 1,008 |
| 0 | −2 | 49 | 0 | 196 |
| 0 | 0 | 98 | 0 | 0 |
| −1 | 1 | 216 | −216 | 216 |
| **Sum** | | **392** | **1,176** | **3,920** |

Averaging the group action on linear maps projects onto the equivariant maps. Its trace is the average product of the output character and the input character at the inverse. Here the characters are real and unchanged by inversion. The dimensions are therefore 1,176/392 = 3 and 3,920/392 = 10.

## Where the three freedoms lie

A new control separates the two winding directions from face boundaries. Translations act trivially on the constant flows. The translation average of any imbalance in Q vanishes. Hence any linear translation-equivariant map from Q into those two directions vanishes as well. **All three cycle corrections from Q are face boundaries.** This concerns differences of currents with the same source. It does not require each cut of an individual current with nonzero boundary to have zero flow.

We also construct the three rules explicitly. Start with face coefficients centered on the source vertex. Double each coordinate of a face center and reduce modulo seven to a signed residue from −3 to 3. Reflections reverse the sign of a face coefficient. When one residue is zero or their absolute values coincide, a reflection fixes the face and forces its coefficient to zero. The remaining unordered absolute pairs are (1,2), (1,3) and (2,3).

For each pair in turn put +1 at its positive, increasing representative and extend around its eight images by the determinant sign. Take the boundary and translate this column to every source vertex. Each resulting map kills constants. The three columns at the origin are independent because their face patterns have disjoint supports, and no nonzero combination is constant. Thus their restrictions to Q remain independent. The replay checks all 3 × 49 × 392 transformed columns. Symmetry locates the ambiguity without fixing its coefficients.

## What the archive says about source identity

[3238 · Source identity](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.29-provenance-faithfulness/README.md) starts from a [unit horizontal edge](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.29-provenance-faithfulness/fiber_model.py). Add either the boundary of the face above it or a horizontal cycle wrapping around the grid. The three descriptions differ and have the same boundary. The replay verifies that equality under every group action. One can assign the same identity to all descriptions with equal boundary, or distinguish descriptions by exact equality. Both relations are symmetry invariant and agree on the previously specified incidence data. The choice between them needs a connection to what the source identities actually mean.

[3239 · Four proposed origins](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.30-provenance-fiber-definability/README.md) considers history lineage, a ternary role, a retained graph source and a six-dimensional carrier. We checked the four domains in the [candidate list](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.30-provenance-fiber-definability/docs/CANDIDATE_EVIDENCE.json) against the 15 entries of the [prior inventory](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.29-provenance-faithfulness/provenance_inventory.py) using the [declared certification classes](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.30-provenance-fiber-definability/typed_carrier_graph.py). The inventory contributes five directed links. Four concern history and one concerns a source role. Adding the boundary projection gives six. Even ignoring direction, the edge descriptions and their coarse sources form a component disconnected from all four candidates. Supplying one hypothetical projection from each candidate to the common quotient in turn makes the check succeed.

This tests the recorded classifications. We did not independently establish the completeness of the inventory, reclassify all underlying artifacts or exclude future bridges. No physical meaning for the cycles is assumed. Over the rationals or reals one can average a linear section of any equivariant surjection over this finite group to get an equivariant section. That construction supplies neither a preferred meaning nor an integral splitting. The ten-dimensional count specifically uses Z as input and cannot be assigned to an arbitrary extra source space.
