# What symmetry determines about joint outcomes

Exploratory, unreviewed. Parent 6f741caae35f5bf5db963e64e01fabeb7be4bf04. See PROBABILITY_PROTOCOL.md. Run python3 probability.py and python3 correlations.py with assertions enabled and compare stdout with corresponding txt files. The latter is a post-hoc control.

## Probabilities

Assume the inherited finite star withdrawal domain, union preservation and covariance under renaming charts and leaves. At a fixed input let G be all renamings preserving it. Partition the possible outputs into orbits under G. Probabilities are constant inside each orbit. Conversely any allocation of nonnegative masses summing to one to the orbits, distributed uniformly inside each, respects G. Transport to other names by relabeling is well-defined because any two transports differ by an input symmetry. Thus with k nonempty orbits there are k-1 free real parameters. Empty supports admit no normalized distribution. This classifies symmetry constraints, without claiming physical implementation.

Idle always forms a separate orbit. Conditional on change, joint endpoints have exactly one orbit iff there is exactly one excess incidence above one holder per leaf and the two holders of that duplicated leaf can be exchanged by an input symmetry. With two or more excess incidences, both one and two deletions are possible and cannot be related by a renaming. With one excess there are just two options. Conditioning on change does not predict occurrence.

Census of 2401 labeled inputs, checked by orbit construction and fixed point averaging using stock atomic reachability. Counts are properties of this enumeration, not frequencies in nature.

|Domain|Empty|Unique|Multiple|
|---|---:|---:|---:|
|All endpoints|0|81|2320|
|Given change|81|84|2236|
|Exactly one withdrawal|81|178|2142|
|One holder left per leaf|0|189|2212|

The 81 unique all-endpoint states admit only idle. The last row includes these. Alternative domains introduce extra conditions.

## Fair individual odds leave joint consequences undetermined

Two identical charts hold x and y. Even requiring one final holder per leaf, assign AA and BB probability q/2 each and AB and BA probability (1-q)/2 each, where letters denote final holders in x,y order. Every q in [0,1] respects holder and leaf symmetry and gives each leaf fair odds. Every endpoint is stock reachable in both deletion orders. The expected terminal minimum cover is 2-q. A full-support law does not fix q. Independence would fix q=1/2 but requires an additional premise. The cover is a diagnostic and no native reader is inferred.

## Coherence and reversibility

For illustration only, supply orthonormal endpoint vectors. Even exact vector invariance permits a superposition of (AA+BB)/sqrt(2) and (AB+BA)/sqrt(2) with coefficients sqrt(q) and exp(i phi) sqrt(1-q). At q=1/2, phases 0 and pi yield orthogonal vectors with identical probabilities. No measurement distinguishing them is derived. For a single transitive orbit, exact invariant vectors are constant and normalization fixes the uniform vector up to phase, conditional on purity, this lift and exact vector invariance. Invariance of a density operator is weaker. On two swapped endpoints, equal diagonal entries 1/2 and real off-diagonal c in [-1/2,1/2] give invariant states with eigenvalues 1/2 +/- c. The chart rules supply no such amplitude or density matrix.

Stronger obstruction under a closed finite chart-only lift. Order all basis states by total incidences. A unitary supported only on allowed deletion endpoints is triangular since equal-size reachable states are identical. The first column of this upper triangular unitary has only its diagonal entry, of modulus one. Orthogonality clears the rest of that row. Induction gives diagonal phases only. Thus no nontrivial closed unitary on this basis realizes strict deletion. A single input preparation, a subsystem with complementary records, other state spaces or reversals have different premises. No universal impossibility for quantum dynamics follows. No integrated workflow, review or merge closure claimed.
