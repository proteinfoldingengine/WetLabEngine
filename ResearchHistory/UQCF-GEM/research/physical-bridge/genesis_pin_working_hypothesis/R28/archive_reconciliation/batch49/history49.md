# Which distinctions must survive a choice?

**A record can predict every outcome probability and still erase what a receiver could distinguish.** The recovered v15.22 example concerns the next event's quantum output. Its v15.24 companion asks what would survive if we compared states only after both events. The point at which one makes the comparison changes the answer.

## One event, either event, or both together

[Original v15.22 report, row 3225](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/README.md) · [Computation](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/event_sufficiency.py) · [Original inspector template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/viewer.html)

At the initial context, take one unit vector in sector 00 and one in 10. Form the equally weighted sum and difference. The second bit is already fixed, so the B1 outcome is certain in both cases. The B1 operation preserves the phase distinction within that branch. Removing coherence across the first bit instead gives the same mixture for both signs. With mixture weight α on that removal, the B1 output moves by α/2 in trace distance for each input. The distance between the two outputs falls from 1 to 1−α. Every point on the 41-position comparison passed within 10⁻¹⁰. The prepared pair here shares a bit. A pair in opposite sectors would lose its phase under either event itself.

For one specified instrument, its orthogonal input effects `F_b` satisfy `K_b F_c = δ_bc K_b`. Deleting coherence between those effects therefore leaves each full branch unchanged. For two alternatives, suppose a single completely positive trace-preserving map on the current sector must preserve every full branch of either instrument on all inputs. Its adjoint must fix the matrix units within each effect block, since these are the pullbacks of branch observables. Each fixed block unitary extended by identity is in the multiplicative domain of the unital adjoint. Such unitaries span the block algebra, so the adjoint also fixes products across the two algebras. To reach matrix unit ij, choose k with the first bit of i and the second bit of j. The product of ik and kj is ij. Every joint sector is nonempty. This forces the identity on the current sector. The argument uses the supplied instruments and the all-input condition.

The rerun reproduced 45 contexts with seven allowing both events, 72 branch checks and 448 matrix-unit certificates. The largest matrix-unit residual was 6.74 × 10⁻¹⁵. Across 80 supplied histories and 320 matched steps, the largest state distance was 1.94 × 10⁻¹⁵.

## The completed batch can hide a joint difference

[Original v15.24 report, row 3228](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/README.md) · [Computation](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/composition_gate.py) · [Original inspector template](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/viewer.html)

The counted family consists of idempotent block maps on four joint labels. Each partition retains coherence within groups and erases it across groups. Every map leaves the completed two-event branches intact. Tracing out B removes cross-B terms. Independence of A's marginal from B's input therefore requires equal retention of 00–10 and 01–11. Reversing the roles requires equal retention of 00–01 and 10–11. Each condition is necessary by comparing remote preparations and sufficient by linearity. Seven of 15 partitions satisfy both. The two local binary retention choices give four independent products. The other three admit correlated phase mixtures. Only identity passes the earlier test of preserving either complete next operation.

On a uniform product superposition, retaining within parity groups and fully deleting off-diagonals give the same local outputs and four probabilities of 1/4. Their joint difference consists of two off-diagonal blocks, each with eigenvalues ±1/4. Its trace distance is 1/2. A joint exchange observable has expectations 1 and 0 respectively. The correlated output is a mixture of product states.

The rerun covered 105 context and partition combinations, 420 branch checks, 84 directional witnesses, 1,200 histories and 2,160 batch insertions. The maximum Choi discrepancy for completed branches was 1.12 × 10⁻¹⁵ in input-normalized Frobenius norm. The smallest discrepancy for a nonidentity candidate at the earlier comparison was about 0.354 in that metric. This finite list gives no universal trace-distance threshold for arbitrary channels. Neither study selects an event, a history or a retention rule.

## Reproduce the archive checks

Use a clean copy of WetLabEngine at commit `7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0`. From this packet's directory, point the first argument to that checkout's demos directory. The second argument must be a new directory. The run used Python 3.12.16, NumPy 2.3.5 and Node 24.24.0.

```sh
python -B history49.py /path/to/WetLabEngine/ResearchHistory/UQCF-GEM/demos rebuilt > observed.json
node history49-view.cjs rebuilt
```

The [runner](history49.py) verifies the [20 source files](history49-inputs.json) by Git blob and SHA-256 before copying just those files into the fresh workspace. It runs the 32 and 30 local unit tests and compares each model's verification file with its replay's verification file byte for byte. Both matched. Running the suites and generators again in a fresh directory reproduced the two inspectors, both data files and both verification files byte for byte. [Recorded results](history49.json) include regenerated file hashes for comparison. Numerical libraries can affect final digits.

Open `rebuilt/render22/event_sufficiency.html` and `rebuilt/render24/composition_gate.html` offline. The [Node check](history49-view.cjs) exercised 41 mixture positions, 29 contexts, 15 partitions and seven buttons with simulated DOM and canvas methods. It checked control behavior only. The local Chromium executable was unavailable for a visual check. These are regenerated inspectors from the pinned templates and code. Historical release bytes, video, original CI logs and earlier inherited test suites remain outside this replay.
