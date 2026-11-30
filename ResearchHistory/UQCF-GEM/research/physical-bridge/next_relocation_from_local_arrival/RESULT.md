# Which transfer information survives reordering?

A member of the receiving block can identify the label that actually arrived by comparing its own incident triples at two completed states. It can distinguish that outcome from the registered standalone move ending at the first state. For four possible labels, three selected yes/no observations suffice to identify any of the five outcomes. An earlier prediction made at another site is more fragile. It predicts the next label throughout the stock runs, yet all four possible first arrivals are compatible with the same indexed handoff and the same later transfer under primitive-admissible reorderings.

The evidence comes from the three-block M5 model of [PR #181](https://github.com/proteinfoldingengine/WetLabEngine/pull/181) and [PR #197](https://github.com/proteinfoldingengine/WetLabEngine/pull/197). The latter already established a one-label cycle inverse, first-completion detectors at all eight labels, and an identical global prefix for two registered callers. It also showed that the initial singleton can infer both migrants from its second-completion link with a known preparation. The contributions here are an early forecast of the signed triple changes, its fixed-slot order control, and an order-independent record at a receiving-block participant with an exact observation bound.

## The receiving label's record

Use the directed groups at the first handoff. A contains the initial singleton and the first migrant, B is the next donor, and C is its successor. Pick any c in C. A local observation is the set of pairs {u,v} for which {c,u,v} is a current triple row. It omits row numbers, full rows, storage order and group metadata. It assumes access to all triples incident to c. We compare the first handoff to the completed second relocation or to the final state of the standalone run. The producer supplies the boundary indices for scoring. The prior local completion detector is separate.

Before the second move, the observed graph contains a complete component on B. The other component consists of the clique C minus c joined to the independent set A. Here |C| is at least two and |A|=2, so that component is connected and noncomplete. Thus c recovers B as its unique nontrivial complete component without a roster, external names for groups or anchor ordering.

**Receiver theorem.** If y moves from B to C, the missing edges of that retained component are exactly {{y,v} : v in B minus y}. Indeed, before the move any two members of B with c form a triple under the two-in-one-group/one-in-its-successor rule. After the move a pair avoiding y still satisfies it. A pair containing y now has two members in C and a third in its predecessor B, and drops out of the core. At a completed boundary all padding rows contain the full palette. This proves the claim for the stated triple-core rule and completed representations. For |B| at least three the common endpoint of all missing edges is uniquely y. The stopped path retains the entire clique. These particular triples occupy original rows untouched by the first relocation, since they exclude its migrant.

For example, in the archive receiver 6 initially sees every pair on {1,2,3,4} at the handoff. The pairs {1,2}, {1,3} and {1,4} disappear at the second completion. The other three survive. Receiver 7 independently reads the same label 1 from its incident triples. Both observations use distinct local inputs from the same run.

**Minimum observation theorem.** Suppose a probe observes whether one fixed pair support vanishes, the donor set B of size n is known, and observations are made at completed alternatives. To detect a transfer, the probed edges must cover every vertex of B. The minimum is ceil(n/2). To distinguish no transfer and all n named migrants with fixed probes, the minimum for n at least three is

$$n-\lfloor n/3\rfloor$$

In the graph of probed edges, the codeword of a migrant is its set of incident probe edges. An isolated vertex collides with no transfer. Two distinct nonisolated vertices have equal codewords precisely when they form a two-vertex connected component: the only edge they can both touch is the edge between them. Thus every connected component must have at least three vertices. With at most floor(n/3) components, the graph needs at least n-floor(n/3) edges. Partition into floor(n/3) components of sizes three or larger and take a tree in each. This attains the bound. For detection alone, pair vertices and attach a remaining odd vertex to a covered one. With four donors the three edges of a star encode its center by three losses, each other donor by its own single loss, and no transfer by zero. Choosing a minimal probe set can require a supplied distinction among donor labels. Using the full clique makes the decoder equivariant under relabeling.

## What the early prediction uses

Initially the singleton o sees its predecessor block as a clique of pairs. In the inherited contiguous encoding o has code 0. During the first relocation, write x for the first migrant. Exactly the new incident triples {o,x,b}, b in the initial successor B, must be delivered. The stock worker sorts their target triples by the encoded names, so the first such triple contains the smallest encoded b. It also selects the smallest encoded member of B as the second migrant. Stock row replacement adds before deleting, so between initial and final triples a changed row has size greater than three. Replacing a triple by full padding creates no new intermediate triple. Therefore the first novel pair reveals x as an old neighbor and y as the new neighbor, even if storage rows are permuted. The observer uses no numeric label order or palette; the generating program uses both. No timing threshold enters the observer.

Let D=B minus y. Write yUV for the set of distinct triples made from y, one member of U and one of V, and y[U,2] for y and a two-element subset of U. The entire second core change is

- Lost: y[A,2] and yDC.
- Gained: y[C,2] and yCA.

Only triples containing y can change. The triples with y and two D members survive because their other two labels stay in B and y moves into its successor. Checking the remaining group occupancies gives exactly the four families above. The yDC rows are untouched throughout the first move. With a known palette the singleton predicts this signed change upon first arrival. Without it, the successive incident triples reveal all of B by the first completion, which also suffices. This predicts support identities and does not assign new holdings to storage coordinates.

For record 2063662, frame 2 predicts x=5 and y=1. The first move ends at frame 36, the second at 70. Seven distinct triples disappear and five appear. Six losses occur on original rows untouched through frame 36. The registered standalone caller has the same 37 global holdings states through frame 36 and returns there. It produces the same early forecast and never executes the second relocation. These frame numbers index primitive edits in a certificate.

## Fixed-slot reordering

We retained every source row, every assigned target and the stock sequence of toggles within each row replacement. Only the order of the nine different row replacements varied. Once a subset of replacements is complete, the whole indexed table is uniquely specified because each replacement writes a distinct row. For every subset and remaining row, we tested every primitive state in that next replacement. A hitting set intersects every row. On eight labels the existence of a size-five hitting set and absence of any size-three hitting set are equivalent to the required minimum hitting size in [4,5]. We also checked the width floor of three.

All 2,304 subset transitions passed. All 9! = 362,880 orders therefore reach the same indexed handoff within the primitive guards. All 24 local arrival orders occur, each in 15,120 slot orders. Each of four labels arrives first in 90,720. Each path can be followed by the identical archived second leg, which moves label 1, since its input holdings and group update are unchanged. A witness for each first label passed the stock primitive checker. The full stock verifier accepted the original witness and rejected each of the other three for its changed execution trace. These counterfactual schedules show that the primitive constraints allow every first arrival. The stock implementation prescribes one of them. The receiving clique's lost star is identical for all these paths.

## Computation and controls

| Preparation | Stock-verified presentations | Early lead in primitive edits | Lost / gained / previously untouched losses | Completed receiving-label readouts |
| --- | ---: | ---: | --- | ---: |
| (1,4,3), eight labels | 432 | 30–36 | 7 / 5 / 6 | 864 |
| (1,5,4), ten labels | 36 | 74–84 | 13 / 9 / 12 | 108 |

The primary presentations cover every 4! × 3! within-block encoding under three specified storage orders. The larger preparation uses 12 prespecified seeded encodings under the same three storage orders. It is a constructed out-of-enumeration input to the same stock producer and verifier. The original cyclic campaign enumerated six through nine labels. Each family reuses one preparation across its presentations. The certificate for the original ordered eight-label run was loaded by SHA-256, exactly reproduced in full, and passed the inherited verifier.

Every completed receiver readout identified the correct migrant. Both receiving labels returned the empty pattern on the standalone endpoint, and both decoded label 1 on all four reordered witnesses. Fixed-probe subset enumeration for n=3,4,5,6 agreed with the general proof. Corrupted migrants, an omitted loss, a receiver graph with an incomplete star, and a two-probe identification collision were all detected. Exchanging two payload assignments in a separate control changed the early prediction and preserved the unordered endpoint. The fixed-slot reordering test above preserves the stronger indexed endpoint.

## Scientific scope and reproduction

The receiving structure contains a record of a completed transfer even when the serialization of the first move varies. Silence at an intermediate state cannot certify permanent stopping. The standalone and balancing histories still agree through the point where their callers diverge. Neither the record nor the early forecast initiates the next move. The supplied initial preparation, inherited transfer rule, caller and local-access assumptions remain part of the model. A physical interpretation would require further derivation.

Prospective registrations: [arrival](PLAN.md), [fixed-slot reordering](ORDER_PLAN.md) and [receiver probes](RECEIVER_PLAN.md). Reproduction from this directory in a checkout containing the sibling PR #197 and stock M5 files:

```sh
set -e
for s in original primary heldout; do
    python3 -B audit.py "$s" > "/tmp/arrival-$s.json"
    cmp "$s.json" "/tmp/arrival-$s.json"
done
python3 -B orders.py > /tmp/arrival-orders.json
cmp orders.json /tmp/arrival-orders.json
for s in controls primary heldout; do
    python3 -B receiver.py "$s" > "/tmp/receiver-$s.json"
    cmp "receiver_$s.json" "/tmp/receiver-$s.json"
done
```

`arrival.py` contains the early predictor; `receiver.py` implements the independent receiving-block projection and minimum-probe census. The seven JSON outputs record the comparisons. This is an unnumbered, author-verified draft.
