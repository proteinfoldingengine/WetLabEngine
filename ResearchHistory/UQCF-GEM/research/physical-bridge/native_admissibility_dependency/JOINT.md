# Can the holder relation determine its own joint withdrawal?

Unreviewed exploratory analysis, 15 December 2026. Parent bc9e91b7a9f82f93c91851ac687677dad658c85f. See JOINT_PROTOCOL.md and CYCLE_PROTOCOL.md. Reproduce with Python 3.10+ assertions enabled by running joint.py and cycle.py and comparing stdout with the corresponding txt files.

## What follows from the inherited domain

In finite rooted star charts with nonempty holder sets H(x), every deletion-only successor is described by choosing a nonempty subset K(x) of H(x) per leaf. Necessity is union preservation. Sufficiency holds because every deleted incidence can be removed in any order while some retained holder remains. Thus the joint feasibility relation factors by leaf. This proves reachability, without presuming simultaneous physical execution. Union preservation retains each leaf somewhere and permits holder relationships to change. It is weaker than reversible information preservation.

## Deterministic selection obstruction

Assume names are arbitrary, the endpoint is a concrete membership state on the original participants and the rule commutes with every renaming of charts and leaves. Any symmetry of the input must fix the output. If an invariant nonidle endpoint K exists, define K' by retaining H(x) on untouched leaves and retaining H(x) minus K(x) on every affected leaf. Both parts on each affected leaf are nonempty. Renaming commutes with this construction. K' is distinct, invariant and admissible. Applying this operation twice returns K. Thus invariant nonidle choices occur in pairs, even if idling is excluded. The same construction applied to a whole deterministic policy gives a competing policy. This concerns conservation and symmetry alone. An extra inherited constraint could distinguish the choices. It does not exclude random, coherent or set-valued dynamics, nor selection of an unlabeled equivalence class.

For two identical holders of a single record, swapping holders rules out a deterministic choice of one. Both withdrawing loses the record. A symmetric distribution over the three legal endpoints can give each single withdrawal probability p and idle probability 1-2p for any p between zero and one half. Independent identical decisions would lose the record with probability p squared. Nonzero progress therefore requires correlated outcomes here. A probability law and its realization remain separate assumptions.

## Pairwise implementation condition

For a fixed leaf and a common input snapshot let i point to j when i may withdraw using j as witness. If every enabled source withdraws, the survivors are exactly the vertices with no outgoing edge. Safety on this snapshot requires at least one such vertex. Safety on every nonempty induced subset with those same edge rules is equivalent to acyclicity. A cycle loses all its vertices on that subset. Conversely following outgoing arcs in a finite acyclic graph must stop. This condition does not cover arbitrary overlapping operations with stale snapshots or freshly recomputed edge rules.

Two constructive examples use every pair whose rows are strictly nested. One points from smaller to larger, the other from larger to smaller, only for shared leaves. Both are acyclic by row size and commute with renamings. Neither needs a designated participant in its mathematical definition. Both assume access to relevant pairs and a common input. For rows {x} and {x,y}, one leaves x with the second chart and the other leaves it with the first. In the first outcome the second chart holds the entire union. In the other outcome both charts are required. The difference survives forgetting names. Conservation gives no priority to either direction.

## Checks

joint.py compared the entire endpoint relation from nonempty submasks with transitive closure of archived atomic, then tested every input automorphism. Across 2,401 three-chart four-leaf states and 130,321 state-endpoint pairs including idle, 283 states had no invariant nonidle endpoint, zero had one, 2,118 had multiple. The two inclusion rules disagreed on 1,758 states and each passed all permutation and feasibility checks. Naively withdrawing wherever any witness exists failed in 2,320 states.

cycle.py checked every directed loop-free graph up to four holders against every nonempty induced subset and tested all safe full endpoints through stock sequential deletions. Of 4,096 four-holder graphs, 1,695 were safe on the full set, of which 543 were safe on all subsets. The graph test is a hypothetical implementation analysis.

The archived atomic function takes the family, actor and leaf. Its factor routine takes a target and uses ordering. Neither executes the two proposed policies autonomously. No physical coupling, initial occurrence, quantum dynamics or unique activating law is derived. These checks concern membership endpoints only, excluding trigger equivalence. No independent review, inherited workflow or merge closure claimed.
