# Prospective receiver-redundancy source-acquisition test — 2026-12-05

Follows the minimal-receiver source-blindness theorem (receiver size m=h) in PR #229. This is a **new constructive scope**, not a re-labeling of prior tests. Freeze before implementing or executing the following numerical experiment.

## Question

Can a larger complete receiving module make a newly arriving mover intrinsically identifiable from its current uncolored *receiver-local* h-uniform membership edges, without knowing the old partition or tagging an old edge? If yes, does unchanged stock M5 actually provide that observation to a receiver-owned consumer, or does it remain an analytical projection?

## Frozen mathematical objects and hypotheses

Let h>=2, S be an original receiving module with m>=h+1 labels and T a disjoint larger donor module with m+2 labels. Let v in T be a selected mover (in stock this selection uses min-index ordering). Let C_h(S) be all h-subsets of S. The first completed source-containing rewrite adds one edge E={v}∪P, P subset S with |P|=h−1.

Grant the receiver the *entire positive uncolored module-row family* R=C_h(S)∪{E}, without old/new tagging, global donor rows, target address, path index or observer. The receiver may recover its current visible label set U=∪R=S∪{v}; it must not be provided U externally. This is a generous **hypothetical local view**, NOT actual physical receipt or a native reader.

Also study full receiver completion R_full=C_h(S∪{v}), and the minimal-size adverse control m=h (previous theorem gives orbit size two after one added row).

## Prospective predictions and alternatives

P1. In R, mover v lies in exactly **one** visible h-edge, whereas each s in S lies in at least C(m−1,h−1)>=h>=2 edges. Hence v is the unique incidence-degree-one vertex; every automorphism of the *full uncolored receiver-local h-hypergraph* fixes v. No past-edge marker or supplied source identity is needed to recover v **from the granted local view**.

P2. For m=h, the first added edge gives two incidence-one vertices (v and the single s omitted from E), and the source orbit has size two. This is the mandatory negative control.

P3. Once the full complete module C_h(S∪{v}) is rebuilt, all m+1 labels have the same incidence and the mover's full orbit is m+1 (full symmetric group). The local source witness is therefore temporary, just as the global one can be.

P4. Independently enumerate every permutation on U for (h,m)=(2,3),(3,4),(3,5),(4,5) and corresponding adverse minimal m=h cases. Check both the full local automorphism group and mover orbit, not merely incidence degrees, as well as relabeling covariance and complete-endpoint erasure.

P5. Run a scoped original-worker experiment on the **new** (4,6), h=3, k=10 noncyclic complete-module preparation using pinned original v16.54 M5 `group_core/relocate` and the original independent verifier. The historical campaign generator did not include this larger width pair; explicitly report whether the unchanged mechanism and verifier admit it. Check the first row replacement, all produced triples, their actual **storage slots**, the source identity orbit of the granted local projection, and its loss after complete return. Do not fabricate a direct original receiver-local read or claim physical origin.

P6. If the original verifier rejects (4,6), report its exact reason and retain only the general mathematical construction. No retrospectively edited fixture/target/rank to force success.

## Controls and verification requirements

Preregistered protocol precedes numerical execution. Use an independent standard-library local hypergraph verifier, separate from original M5 source. For the stock comparison pin model/mechanisms Git blob identities and require the unchanged historical independent verifier to accept the complete prescribed stock relocation, including floors, hitting ranks and exact program trace. Capture run receipt and exact output; preserve RED and other failures. Do not claim source-custody transfer, self-selected first label, consumer actuation, quantum interference or pre-time geometry. Any extra viewer/reader remains SUPPLIED.

Status PREREGISTERED; no test has run for this particular extension. Independent review pending; native bridge NOT_DERIVED.
