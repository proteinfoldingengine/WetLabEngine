# Prospective test of interruptions during receiver normalization

## Anchor and known results

This follow-up starts from the published draft #187 at `830754cefa03a2a3d847f8a619aa3bafb9d69b62`. Its worker modules and its 24-site, seven-label fixture are the dependencies. The earlier result already establishes endpoint A–B overlaps of one and zero for normalization first and the sole initial loss first. It also establishes temporary disjointness in some uncut paths, a positive final remote deletion in one chosen order, and possible excursions of the measured cover profile during an uninterrupted call. Those findings are prior information. No interruption census or repeated-restart execution for this protocol has been run before this freeze.

## Fixed universe

Use exactly the two pairs of paths archived in #187: `matched_native_paths.json.gz` and `remote_atomic_receipts.json.gz`, both arms in each file, with their original orderings. Keep each indexed frame, including the first and last and any repeated raw states. In the cut arm the already executed initial source loss belongs to the physical history. At every frame:

1. Preserve the uninterrupted suffix as the reference. As a timing control, restart the original normalizer once from that same frame with its currently measured profile and no added edit.
2. Independently enumerate **every** stock atomic loss at the frame. For each, certify the edit and restart the stock normalizer once from its immediate result using its currently measured profile. Keep the matched timing control. No further interruptions occur in these one-interruption arms.
3. If the ordinary next normalization edit exactly equals a candidate atomic deletion, compare continuing the stored call to launching a fresh call from that identical post-edit membership state. Both histories have the same prefix through the deletion.

The branch and label defining the previously studied source event are R and 2. Count it only when its deletion raises H's cover from one to two. The observation at completion is the size of the intersection of the label sets at A and B. Record full named endpoints as well.

## Primary questions

- Which terminal overlaps occur under each arm? How many added deletions change overlap relative to the matched same-frame restart? Do any restarts with no added deletion already give a different overlap from the uninterrupted reference?
- In an uncut-start execution, can A and B finish disjoint without the named positive source event anywhere in the full joined path? Distinguish that historical criterion from absence of the event only before the restart.
- Can two calls with the exact same post-edit holdings and identical physical prefix give different terminal overlaps by keeping versus recomputing the call target? Report all matching edit identities, and one fully replayable witness if present. Failure to find one in this domain is a bounded negative.

## Repeated-restart diagnostic

From each of the four initial path states, compare three deterministic interruption policies. After the next stock primitive edit, (a) restart on every measured profile deviation from the call target, (b) restart on each stock-certifiable cover-raising deletion, or (c) restart on such a deletion only if its measured post-edit profile differs from the active target. At every new invocation, stop if its canonical endpoint equals the current state. A completed call without an interruption also stops. Repeated identical restart states certify a cycle for a fixed presentation and policy. Stop otherwise at 4,096 primitive edits, reporting the case unresolved. Here the interruption policy and the initial start arm are supplied. These are tests of proposed execution semantics.

## Verification and stopping

Independently reconstruct all indexed loss identities from membership, ancestry and site coverage. Check all admitted steps with the archived workers, compare each distinct restarted full endpoint with the independently constructed canonical state, and separately compute the receiving overlap from role widths, measured cover, and ordered child palettes. Include rejecting controls for missing and duplicated cases, incorrect endpoints or overlap, incorrect source history, and a changed anchor. Cache identical subproblems without dropping indexed cases. Retain all four original arms and report any run failures or resource limits; an incomplete arm cannot support a complete-universe claim. Save replayable evidence and reproducible checksums. Use a fresh process for reproduction before publishing the results. This finite experiment does not select a scheduler or establish physical time.
