# Case 813 correction: the guard needs the cut; the receiver history does not

## Corrected strongest claim

The stock case-813 worker removes label 2 at source site 5, and its unchanged later `replace_role(..., child=5, x=1, y=2, ...)` call refuses before any write when that membership is restored.  The source cut is therefore necessary for that scheduled stock call's receipt.

It is **not** necessary for the receiver's complete holding history.  Cancel the stock removal `-2@5` at frame 16 and its inverse restoration `+2@5` at frame 22, leaving every other primitive edit in its original order.  The resulting 39-edit path:

- keeps label 2 continuously present at source site 5;
- differs from the stock path only at that source membership through the splice corridor;
- rejoins the complete stock table exactly at stock frame 22, before receiver leaf 7 first acquires label 2;
- passes the inherited verifier with the same `[1,1,1]` peak, exact start, exact endpoint, and the same sole nonexact frame before the splice; and
- gives receiver 7 the identical complete local word
  `{0,1} -> {0} -> {0,1} -> {1} -> {1,2} -> {2}`, with label 2 retained through outer return.

The admissible splice is not a second execution of the stock normalizer and does not erase the literal guard dependency.  It shows that this receiver record cannot certify that the earlier source contraction occurred.  A direct insertion of label 2 at receiver 7 while parent support is absent fails the inherited ancestry/profile check, so the counterexample does not replace the write with an arbitrary receiver edit.

## Necessary consequence and remaining correspondence

The contraction supplies a live vacancy consumed by one inherited guard.  That is a system-side input dependence, not observer access.  But the complete later receiver holding is history-nonidentifying: the same receiver word and endpoint arise on an admissible path in which the source membership is never removed.

For this carrier, a source-to-receiver event record would therefore require an already-existing consumer to inspect the same provenance-bound source/receiver object while the histories still differ, before the exact table rejoin.  A later endpoint, the receiver leaf alone, or a post-hoc path diagnostic cannot supply that correspondence.  No such consumer is identified here.

## Scope and status

This is a consequential correction to the interpretation of the original case-813 result, not a new numbered campaign.  It uses the published archive case, stock producer and inherited verifier.  Invocation, role priority, presentation, actual-event identification, receiver ownership/access, and a pre-rejoin native consumer remain supplied or open.  The native bridge remains `NOT_DERIVED`.

Reproduce from this directory:

```sh
python3 -B source_necessity.py > /tmp/source-necessity.json
cmp source_necessity.json /tmp/source-necessity.json
```
