# How many memberships must change together?

A route made of individual edits can exist even when every deterministic rule respecting the initial symmetries needs a simultaneous change whose size grows without bound. The distinction comes from what the rule may use when selecting a move.

The v16.51 preregistration credits the user with the triangle **{a,b}, {b,c}, {a,c}**. It notes that the triangle has cover size two and is no counterexample to a unit route. The [archived proof](README.md#source-register) uses an ordered palette and child order. We use the same starting pattern to ask a different question during reconciliation. We withhold both orders, and explicitly change the operation when allowing several memberships to change together.

## Setting

Use the [nested-set model](ternary35.md#model). At each vertex the value is the minimum number of labels that hit all child sets. The deviation of a state is the sum of absolute differences from target values over all internal vertices. Fix a nonnegative bound B, possibly unlimited. Require nonempty nested sets with fixed root and deviation at most B at every state.

One step changes a nonempty set of memberships at nonroot vertices simultaneously. Its size is the number of vertex-label incidences that differ between the two states. For a **mixed** step, additions and deletions may occur together. For a **single-sign** step, only additions or only deletions are allowed. Each step is atomic. Any sequential implementation would have to check its own intermediate states.

A deterministic rule may remember its entire history or stop. Moving the history by a tree isomorphism and a permutation of the labels must move its output in the same way. No preferred order, desired destination, random seed or external distinguishing record is supplied. We count different assignments on the same vertex and label sets, even if related by an isomorphism. The number sought is the least possible largest step among such rules that reach **any different exact assignment**. Stopping or remaining unchanged does not meet this conditional goal. Nothing imposes the goal on the system.

## Tree family

The root holds three labels, has three children and target 2. Call the branches by the label i each omits initially. Every nonleaf vertex in branch i starts with the other two labels. At depth parameter d = 0 each branch is a binary fork with target 2. Its two leaves start with different singleton labels from the pair.

For d ≥ 1, insert d levels of three-way branching inside each top branch before reaching the binary forks. Each inserted vertex has three children and target 1. Its children initially share both labels of that branch. There are N = 3^(d+1) terminal binary forks and 2N leaves. Every starting coordinate is exact.

## Sharp thresholds

| Total deviation bound | Least peak size with mixed steps permitted | Least peak size with single-sign steps only |
| --- | ---: | ---: |
| 0 ≤ B < N | 4N | No route |
| B ≥ N, including unlimited | 2N | 2N |

In particular, the triangle with three forks at unit bound requires twelve simultaneous membership changes if it is to reach a different exact assignment by such a rule. No fixed bound on step size works throughout the family, even if all deviation costs are removed.

### Why the initial symmetry persists

Each symmetry of the initial assignment fixes the history at the first decision. Equivariance then fixes the entire set of toggles and the next state. Induction fixes the history under every starting symmetry at every later decision. Memory of a symmetric history cannot distinguish equivalent choices.

All six label permutations act by simultaneously permuting the three top branches and mapping each leaf to the matching initial singleton in the corresponding fork. At every inserted ternary split, its three copies may also be freely permuted. Together these give the full starting symmetry group. A label permutation determines the branch map because the omitted labels are distinct. After choosing the maps of the interchangeable copies, each leaf map is forced by the initial singleton. These symmetries act transitively on the N forks and also on the 2N leaves. At any individual fork, an initial symmetry fixing that fork exchanges its two leaves, exchanges their two labels and fixes the omitted label.

### Why a different exact endpoint requires a reversal

In any invariant state all fork values agree. A fork can have value 1 or 2. If B < N, value 1 at every fork would cost N, so every leaf pair must be disjoint. This also holds at every exact endpoint for any B.

The omitted label of a branch cannot belong to either leaf of a disjoint pair. The symmetry swapping the leaves fixes that label, so putting it in either would put it in both. The two leaves are therefore nonempty disjoint subsets of the original two-label pair. They must be singleton labels in either the original orientation or the reverse. Transitivity makes the orientation choice the same at every fork.

Nesting forces every nonleaf vertex of each branch to contain its original pair whenever the leaves have this form. If any top branch contains its omitted label, symmetry forces all three top branches to be full. The root value would then be 1. Consequently at an exact endpoint all top branches carry exactly their original pairs, and nesting fixes every intervening vertex as well. There are precisely two invariant exact assignments, the start and the simultaneous reversal.

### Lower bounds and attaining rules

If B < N the orientation must change in a single step, since every state has one of the two uniform orientations. Each of 2N leaves loses one label and gains another. At least 4N toggles are needed in that step, even if edits elsewhere at the same time are permitted. A single-sign step cannot do this at any size. Exchanging the labels within every sibling pair in one mixed step attains the bound while keeping both endpoint states exact.

For any B, a step that changes one leaf must change all 2N by transitivity, hence must cost at least 2N. For B ≥ N, add the partner's label to every leaf together. Each fork now has value 1, the upper values are unchanged and the loss is N. Then remove each leaf's original label together, using the initial history. Both steps have size 2N, and each uses only one sign.

Both rules use only the initial sibling relationships and their labels. They can stop after completion and on histories outside the specified patterns. Their prescriptions commute with all tree and label renamings. They show attainability with no target input, while the choice to perform an exchange remains supplied.

## Would an observer of the final arrangement see the change?

Exchanging the two leaves at every fork takes the initial assignment to its reversal. This is an isomorphism of the two unordered labeled trees, even with the labels held fixed. Every statistic invariant under such isomorphisms has the same value on the two final snapshots. If equivalent trees count as the same outcome, there is just **one** invariant exact outcome in this family.

There is a distinction on histories. Count the leaves whose final labels agree with their starting labels at the same positions. The count is 2N for a return and zero for the reversal. A common renaming of the positions and labels in both snapshots does not change this count. The comparison uses a retained correspondence through the history. Nothing here derives a mechanism that records the correspondence or makes it available to a receiver.

## Controls and scope

If one chooses a fork and an order of its two leaves, the exchange can instead be made by adding each missing partner in turn, then removing each original in turn. Repeat one fork at a time. All 4N edits are single memberships, at most one fork departs and no other value changes. The order breaks the initial symmetry. The obstruction concerns deterministic equivariant selection, beyond the ordinary existence of paths. It implies no physical initiation or indivisible physical operation.

The [independent finite check](triangle35.py) generates the membership orbits from tree and label permutations. It inspects all unions of those orbits, recomputes every minimum by subset enumeration, and searches the graph of allowed states for minimum peak step size. It tests arbitrary mixed steps, steps confined to one depth, steps of one sign and steps changing a single orbit. It also checks the ordered route and rejects deleting all original leaf memberships first. In the [output](triangle35.json), a null threshold means no path. Counts are of invariant states only.

| d | Forks | Orbit unions tested | Invariant states at B = 1 | Mixed peak at B = 1 | Peak at B = N |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | 32 | 4 | 12 | 6 |
| 1 | 9 | 128 | 6 | 36 | 18 |
| 2 | 27 | 512 | 8 | 108 | 54 |
| 3 | 81 | 2,048 | 10 | 324 | 162 |

At d = 0 and B = 1 the four states are the two exact orientations and their versions with all three branch palettes expanded to the full set. Expanding or reversing that expansion costs three toggles. Crossing orientations costs twelve toggles if the branch palettes stay unchanged and fifteen if they also change. The finite enumeration illustrates the proof. It does not establish the full family on its own.
