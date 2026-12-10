# Independent review of the joint qutrit comparison

**Disposition.** The saved numerical and exact evidence agrees throughout the frozen Part B domain. The inspected composition generates a joint correlation, and the selected pointer result predicts different carrier success probabilities. This provides no evidence for an automatic change in the carrier when a local pointer result is ignored. Part A has separate gates and status.

## Independence and scope

I reviewed the [prospective contract](CONTRACT.md), [source replay](joint.py), [exact verifier](joint_exact.py), their saved outputs and logs, and [analytical note](RELATIONAL_PROOF.md). I authored neither scientific program. I authored [the source inspection and paper supplements](SOURCE.md) and the saved-data comparison. Those contributions are disclosed here because this review cannot serve as independent authorship of my own proofs. It is an in-session review. External review and post-merge certification remain outstanding.

The comparison program imports only standard Python modules. It constructs the case identities from the written domain and checks the saved documents directly. It never imports the archived modules or either scientific program. The numerical source program verifies eight Git blobs and the import paths. The independent symbolic program constructs the state by coordinate indices, obtains the selected carrier matrices by block summation and uses exact radicals for the phase controls. The source program instead applies archived branch amplitudes and sequences of projections. These are meaningfully different implementations.

## Evidence checked

The first execution of [crosscheck_B.py](crosscheck_B.py) passed. [Its output](crosscheck_B.json) contains the input hashes, canonical identities, case-by-case comparison maxima and separate numerical execution maximum. [The comparison log](crosscheck_B.log) records the result. The archived source files were independently checked against the source index and their saved Git blob identities.

| Coverage | Review finding |
| --- | --- |
| Input states and weights | All six input matrices and both preparation probabilities agree |
| Joint preparation cases | All 24 input and treatment pairs and three additional loss controls appear exactly once in both outputs |
| Linear identities | The nine matrix units are complete, with all four corresponding source checks present |
| Symmetry | All six common permutations are present. The numerical and exact prefixes differ and the same six permutations appear under both conventions |
| Joint and reduced matrices | Each complex 9-by-9 output, both 3-by-3 marginals and both unnormalized conditional carrier matrices agree |
| Measured statistics | All coordinate distributions, match weights, binary tables, conditional and unconditional success probabilities, selected success masses, classical simulations and branch weights agree |
| Specialized checks | All 18 partial-transpose principal minors and six witness values agree. The archived restricted reading formula is used only for the four specified input families on the original joint preparation |
| Rejection checks | Both programs reject missing, duplicate, substituted and incorrectly valued records. The numerical program also exercises invalid source bytes. The numerical optimized-mode check and separate exact optimized-mode log reject execution with disabled assertions |

The comparison covers 4,331 scalar or complex entries. This count includes some derived statistics and consistency checks. The largest component discrepancy is \(1.6653345369377348\times10^{-15}\) for the derived witness in the loss joint case. The numerical program's own maximum internal residual is \(5.9529077749218605\times10^{-16}\). Both are below \(2\times10^{-12}\). The tiny signed residuals around zero in the phase and shadow probability tables are consistent with the exact zero entries. They carry no evidence of a negative physical probability.

## Mathematical checks

The numerical replay obtains the absorbed input by summing every archived absorption Kraus contribution on the unbiased qutrit. The exact construction derives the active block from \(MM^\dagger/3\). Its off-diagonal value is \(-2/27\). This state requires no selection of the sharp loss branch. The separate loss and pass inputs do require conditioning. Pooling them recovers the unbiased state.

The binary table, carrier maps, and the ordered closure effect give success weights \(533/3888\) and \(389/3888\) conditional on pointer loss and pass. Their difference is \(1/27\). The mean with weights \(2/3,1/3\) is \(485/3888\), the same probability as applying the closure effect to the unmeasured carrier. A local trace-preserving operation on the pointer alone preserves the carrier marginal. The two conditional outcomes therefore cannot establish a directed control path.

For separable states with zero coordinate matches, each product component has disjoint coordinate support. The linear bound \(2p_R-3p_{AA}\le 2/3\) follows by considering pointer support of size one or two. The absorbed state gives \(62/81\), a gap \(8/81\). The robust extension in the analytical note uses the overlap of the component magnitudes, the fact that every two-element subset of three labels intersects every other, and concavity for mixtures. Its nominal leakage threshold assumes exact measured witness values. The coordinate and symmetric probes refer to separate settings. The exact classical simulator reproduces these matched-setting tables and the later success read with shared variables. The trusted qutrit separability criterion does not establish a device-independent violation.

Finally, the binary shadow reproduces both marginals and the loss input's binary table but introduces match weight \(1/3\). The phase controls require a relative calibration. A change to the writer phases alone changes the coincidence, while co-rotating the read restores it. A linear description of the carrier together with the known writer can predict more than a single local physical measurement can extract. The four-effect simulation in the source note is a paper supplement with a restricted target and a newly specified measurement. No archived implementation of that specific measurement was demonstrated.

## Remaining limits

The assembly of the absorbing output, coherent writer, selected reads and closure effect was supplied in this comparison. The source audit documents the inherited helpers and the actual separate callers. Their availability does not establish a native caller binding the joint output to an automatically initiated response. No new scientific execution was performed in this review.

To reproduce the comparison against the committed saved files, run `python crosscheck_B.py` from this directory in the repository checkout. The default source directory and pinned index are siblings of this audit. Use `--source-dir`, `--index` and `--output` to select explicit locations.
