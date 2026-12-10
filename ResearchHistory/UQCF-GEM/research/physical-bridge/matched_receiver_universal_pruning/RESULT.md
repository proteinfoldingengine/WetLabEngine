# A receiver protected from every universal pruning step

The registered comparison found 1,314 preparation pairs with identical receiver guard inputs, zero legal losses on one side and one legal first loss on the other. The receiver stayed unchanged in all 1,314 forced prefixes. A proof found after the count extends this obstruction to every legal pruning sequence on any finite instance with the same matching condition. The theorem is about the universal-deletion guard in #191. It does not assume a cap on tree degree.

## Registered comparison

A preparation has a uniquely full root, distinct sites and nonempty label sets. A loss is allowed on every compatible rooted inclusion tree when the site's row retains a label and none of its other nonroot subset rows holds the label to be lost. The scorekeeper designates a source and receiver. The rule takes neither designation, tree, target nor priority as input. Initial receiver guard input means the receiver's own labels and the identities and holdings of every other nonroot site whose labels are a subset of them. In the code the filter is implemented by global access. A local physical interface giving access to exactly these rows has not been derived. Strict matching tests equality of the stated support information, a stronger requirement than matching just the truth values of the individual legality tests.

Each comparison changes one source membership. Across the four sizes we enumerated 40,956 pairs, with bystander permutations counted once and names of labels retained. Of these, 26,190 matched the full specified guard input. These are finite counts of presentations, not frequencies of physical events.

| Labels | Nonroot sites | Full input matched | Zero vs one legal loss initially | Receiver acted on forced prefix |
|---|---:|---:|---:|---:|
| 3 | 3 | 108 | 30 | 0 |
| 3 | 4 | 378 | 108 | 0 |
| 4 | 3 | 3,024 | 132 | 0 |
| 4 | 4 | 22,680 | 1,044 | 0 |

Matching only the receiver's own row produced 2,406 zero-versus-one pairs. The receiver acted on the forced prefix in 402. In 48, restoring a single receiver membership abolished a different site's later forced edit. In zero did the same receiver's later edit pass that masking test. The strict comparison yielded no receiver edit to mask.

For example, let the root hold four labels a,b,c,d. Apart from the root, the quiet rows are (ab, ab, c, abc) and the active rows are (a, ab, c, abc), ordered here as source, receiver and two bystanders. In the active preparation only the receiver may lose b. After it does, only the fourth nonroot site may lose b. Restoring just the receiver's b blocks that second loss. The quiet preparation has a duplicate ab which supports b at the receiver. The active preparation changes that very support, even though the receiver's own row still reads ab. Counting gains as well gives three signed options on the quiet side and six on the active side. This example distinguishes an observable downstream effect from an initially matched receiver and distinguishes pruning quiescence from quiescence of the full edit relation.

## Why the receiver stays unchanged

**Proposition.** Let one preparation admit no universal deletions. Fix a nonroot receiver. In another valid preparation keep the receiver and every site in its original nonroot subset cone fixed, with its holdings. Every sequential universal-deletion path from the second preparation preserves all those sites' holdings. This includes paths that start with a choice among legal losses. Outside rows may differ and new rows may enter the cone. Initial strict matching in the experiment implies the proposition's hypothesis.

**Proof.** Let D be the original nonroot sites whose rows are subsets of the receiver's, including the receiver. Singleton rows cannot lose a label. For any other site v in D and any label x it holds, quiescence gives a distinct nonroot witness w whose row is a subset of v's and contains x. Transitivity of inclusion puts w in D. If an edit were the first loss at any member of D, that member and all its original witnesses would still have their original rows immediately before the edit. A witness would block the proposed loss. This contradiction proves invariance. The conclusion is independent of the number of outside sites, legal outside choices, and how many outside bits differ. Equal rows at different sites are valid witnesses.

As a post-registration falsification attempt, we also enumerated all legal descendants of the moving preparation in every strictly matched quiet-versus-nonempty pair, including initial ties. All 2,700 such pairs preserve the entire original cone. This checked 9,642 pair/reachable-state combinations, counting each start and counting repeated paths to one state only once per pair. Neither these extra counts nor the general proposition were prospective predictions.

## Scope for the Genesis Pin

The archive supplies a legality relation and a sample driver that repeatedly takes a unique loss. A mandatory-progress convention and a permissive convention that also allows the unchanged state have identical allowed non-idle losses and respect all renamings. They differ even at a state with exactly one legal loss. The relation does not choose between these conventions or assign probabilities. Furthermore, the proof shows that even mandatory progress cannot bring this receiver into the interaction under the matched conditions. This is a classical, model-specific obstruction. It leaves open a receiving rule with different native inputs, a gain or exchange that can change the protecting memberships, and the origin of a quantum interaction. A promising discriminating test would use an inherited operation that actually changes one of the identified witnesses while preserving the initial receiver match.

## Reproduction

The registration is commit 130bc8a005d592cecf30f207809b736131c3245a. Use Python 3.11 or later. Supply unbounded.py from the holdings_only_causal_pair directory at science commit 57f1af8cd95c878d4102c103eddef7e4411045cd. The script verifies the entire file hash and loads the original standalone menus function. Run:

```sh
python -B check.py /path/to/unbounded.py > actual.json
cmp actual.json result.json
python -B closure.py > closure-actual.json
cmp closure-actual.json closure.json
```

The independent bit-mask implementation matches the archived loss menus in all 42,672 labelled states. Direct enumeration of all rooted inclusion trees independently checks all 1,512 three-label states. Site and label permutation generators were checked at every labelled state. The full counts and example traces are in result.json. The all-branches check is in closure.json.
