# Same-original two-edge relay with a retained amount difference

**Scope: a prepared single pair in the stock v16.52 membership invocation, with the separately inherited v16.25 P1 grade calculation.** The native grade consumer remains open. This is not a numbered campaign or an independent reviewer verdict.

- Prospective scope: [first tagged relay](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7433823979), [balanced-global-total extension](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7434199732).
- Results preceding this evidence commit: [equal-amount cancellation and retain-role control](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7433837959), [amount-preserving pair](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7434211442), [operation-first assessment](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7434336655).
- Stock source parent: `57f56ec726aa2797dc190360fe8a991552e9738f`. The replay pins the producer, verifier, and exact P1 implementation by Git blob. Do not substitute latest source for the pinned versions.

Both paths begin with the same total amount of every role. Role-1 births at BX and SX are exchanged between the two preparations; the tree, ordered palette and actual initial incidences are supplied. At the B→R loss, all tagged receiver holdings immediately before the cut agree, and the two packets are {B,BX} and {B}. The corresponding R→Q loss finds identical full tagged Q priors and emits {R,A,B,BX} versus {R,A,B}. The marked original is exactly the one from BX. The alternative SX original remains under S: it was not recreated or lost. The complete terminal membership tables and stock verifier's reported peaks coincide. Q's final role-1 custody has 5 versus 4 units, and its final total is 30 versus 29. Neither the whole initial state nor the whole trajectories agree; 44 and 42 edits were executed.

For a gain at site u, reverse pullback deletes u from the demand set because zero extension never creates new originals. For a loss at u with retained parent p, its preimage adds u exactly when p is demanded. All other demands are unchanged. Intersect the pulled-back demands with the starting holdings for that role. This gives the exact origin set for each queried output and uses neither the replay's forwarding accumulator nor its deepest-prefix diagnostic. The checker also rebuilds the complete initial and terminal tables, evaluates every local rank by exhaustive subsets (regardless of producer annotations), requires one membership edit per frame, locates each actual cut, and recomputes all tagged receiver priors and final custody. Rejection controls cover copy, reset, same-size wrong origin, fake pre-existing record, lost compensation, wrong valid transcript, duplicate frame, and rebound cut. This is **algorithmic independence**, not a Gemini review.

```sh
python3 -B replay.py > reproduced.json
cmp result.json reproduced.json
python3 -B verify.py reproduced.json
sha256sum -c SHA256SUMS
```

**Open:** the stock worker takes the same corresponding actions; the grade resides in the mathematical lift, not in a natively consumed runtime field. The next evidence must show the authentic grade flowing into an existing Q-local consumer, without adding that access. No native triggering, coherence witness, physical prediction or independently reviewed closure follows from this replay.
