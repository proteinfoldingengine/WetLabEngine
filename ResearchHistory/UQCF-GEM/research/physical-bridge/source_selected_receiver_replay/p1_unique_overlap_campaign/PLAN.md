# Prospective P1 unique-overlap campaign

Status before execution: **FROZEN / NOT RUN**.

This campaign prospectively checks the exploratory construction disclosed in PR #111 comment `7284925260`.  The exploratory total and default summaries are disclosed in `FREEZE.json`; they are predictions, not prospective evidence.

The fixed carrier is v16.52 tree `F=(T,T,L)`, with rank profile `(2,2,3)` and six labels.  The common admissible precursor is

`C=[99,163,289,23,11,513]`.

One P1 support-leaf contraction removes label 1 at source root 1 and gives

`A=[99,161,289,23,11,513]`.

The competing P1 support-leaf contraction removes label 0 at source root 1 and gives

`B=[97,163,289,23,11,513]`.

The receiver is the second `T` child (physical sites 5--8).  Both contractions leave it unchanged.  In each post-contraction state, source and receiver are the only overlapping nontrivial root pair, and their overlap is a singleton: physical label 0 in A and physical label 1 in B.

## Frozen primary claim

For every one of the `6 * 720 * 6 = 25,920` presentations formed by permuting root children, label order, and receiver leaf order, the unmodified stock normalizer:

1. selects the source--receiver pair;
2. selects the singleton shared physical label without a root-label tie;
3. places that physical label on the first presented receiver leaf at child return;
4. reaches the same indexed canonical endpoint in both arms.

This is a bounded necessary-mathematics claim.  It does not claim that the stock producer executes either source contraction before its anchor read, that a physical event is identified with the software edit, that the receiver leaf address is selected natively, or that the resulting record is physically accessible.

## Frozen diagnostics and rejecting controls

- exact default summaries: A has 13 edits and receiver return 7; B has 35 edits and receiver return 11; both verifier peak triples are `[1,1,1]`;
- physical first-leaf sites seen are exactly `{6,7,8}`, each in 8,640 presentations;
- missing deletion (`C`) retains a two-label source--receiver overlap and must fail the singleton-overlap contract;
- duplicated arm (`A,A`) cannot produce the paired record contrast;
- substituted expected physical label must fail the observed holding check;
- a receiver-bit substitution must fail the unchanged-receiver provenance contract;
- deleting label 3 at source root 1 must be rejected as a P1 leaf contraction because that label remains on source descendants 2 and 4.

The producer and checker independently reconstruct the complete frozen universe.  Exact count, per-site multiplicity, default summaries, rejecting controls, and a canonical row digest must agree.  Any mismatch, exception, timeout, source-blob mismatch, or verifier rejection is RED and stops the campaign.

