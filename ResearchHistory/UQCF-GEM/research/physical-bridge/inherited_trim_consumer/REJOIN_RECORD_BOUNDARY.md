# Exact rejoin boundary for a later retained receiver record

Date: 2026-11-30 America/Phoenix.

Status before independent review: frozen analytical consequence; native bridge `NOT_DERIVED`.

Source checkpoint: the independently reviewed case-813 correction at scientific SHA
`604e9fd35fe8178fc44d1e8cec759197b7023b7d`, Gemini Actions run
`46496268612`. The correction establishes an admissible splice that rejoins the
complete stock table at frame 22, before receiver leaf 7 first acquires label 2,
while preserving the receiver's entire later local word.

This note answers Grok Q871 at authoritative Path-A SHA
`c5ea2c5ace7e2204b5c749094cd19d646da5c561`. It strengthens Q871's fixed-later-
receiver conclusion and narrows its proposed general restatement.

## 1. Definitions and premise tags

Let (H,H') be two histories on the same indexed, provenance-bound retained table.

- (T_k(H)) is the complete retained table at frame (k), including every field
  that counts as table-retained state for the inherited verifier and table-local
  operations.
- A **complete rejoin at (j)** through a fixed later acquisition frame (a)
  means (T_k(H)=T_k(H')) for every (jle kle a).
- A **table-retained record at (a)** is a receiver-owned datum contained in
  (T_a). It distinguishes the histories only if its value differs between
  (T_a(H)) and (T_a(H')).
- A pre-rejoin consumer is **table-local** when its only history-dependent input
  at frame (k<j) is the current table (T_k), and any output it retains for
  later frames is written into the table.

For case 813, the complete rejoin at frame 22 before receiver-7 acquisition, and
the fact that the corridor tables differ only in membership of label 2 at source
site 5, are **ACCEPTED-CONDITIONAL** from the reviewed correction. Actual-event
identification, receiver ownership/access, invocation and role priority remain
**SUPPLIED/OPEN** exactly as recorded there.

No premise says that a software verifier or guard is a physical receiver.

## 2. Rejoin lemma

**Lemma.** If (H,H') completely rejoin at (j) through a fixed acquisition
frame (age j), no table-retained record at (a) distinguishes the histories.

**Proof.** Complete rejoin includes (T_a(H)=T_a(H')). Every table-retained
record at (a) is a component or function of that same indexed table. Therefore
its two values are equal. A distinguishing table-retained value would instead
imply (T_a(H)
e T_a(H')), contradicting complete rejoin. (square)

This proof needs no determinism claim about unobserved physics. It is only a
statement about what is included in the declared complete table.

## 3. Exact trichotomy for a pre-rejoin consumer

Fix a table-local consumer at some (k<j).

1. If its history-dependent output is erased before (j), it leaves no
   table-retained distinction at (a).
2. If its history-dependent output persists in the table to (a), the histories
   do not completely rejoin, contradicting the premise.
3. If its history-dependent output persists outside the table, it is not a
   table-retained record under the declared carrier. Its physical use requires a
   separately earned receiver-owned carrier and access relation.

Thus a pre-rejoin read is not enough. On case 813 the stock guard is already an
existing system-side consumer of the current source vacancy. It certifies its
present input condition for the scheduled call; it does not create a
table-retained receiver-7 record that survives the exact rejoin.

## 4. Necessary alternative for the fixed receiver target

For a nonzero retained contrast at the **fixed receiver-7 acquisition after
frame 22**, at least one of the following must replace the case-813 setup:

1. **Earlier justified acquisition:** a receiver-owned available observation
   occurs while the tables still differ, before the rejoin;
2. **No complete rejoin at acquisition:** the provenance-bound retained tables
   remain different at the target acquisition;
3. **Earned external retained carrier:** an independently inherited
   receiver-owned retained state lies outside (T), is written by the event, and
   remains accessible.

Q871's proposed phrase “a carrier on which the histories do not rejoin before
receiver acquisition” is sufficient under the fixed table-only/later-acquisition
contract, but it is not the only logical alternative: an earned earlier
receiver-owned observation also escapes the lemma. An arbitrary frame log,
normalizer control state, invocation bit or role priority does not satisfy item 3.

## 5. Case-813 consequence

The reviewed splice therefore rules out case 813 as a witness of a persistent
**table-retained** record at the existing later receiver-7 acquisition. This is
stronger than saying that no consumer has yet been identified. It does not rule
out:

- the stock guard's present-state system dependence;
- an independently justified receiver-owned observation before frame 22;
- a different carrier whose histories do not rejoin before acquisition; or
- a separately derived retained carrier outside the table.

The first unsupported correspondence has changed for this example: another
search for a table-local consumer before frame 22 cannot by itself close the
later receiver record. The construction must instead earn one of the three
alternatives in section 4.

## 6. Rejecting controls

- **Persistent table mark.** Add a history-dependent receiver-local mark during
  frames 16–21 and retain it through acquisition. Then the acquisition tables
  differ, so the complete-rejoin premise is false. The lemma correctly does not
  admit the marked path as a case-813 rejoin.
- **Transient read.** Read the source vacancy during frames 16–21 and write
  nothing persistent. The tables still rejoin and no later record distinguishes
  the histories.
- **No-rejoin control.** Remove the equality premise at the acquisition frame.
  A table-retained distinguishing record is then possible; the lemma makes no
  claim.
- **Earlier-acquisition control.** Declare and justify a receiver-owned
  observation at a corridor frame where the tables differ. The lemma about the
  later acquisition does not erase that earlier observation; its ownership and
  access must still be derived.
- **Off-table control.** Write a frame log or control bit outside (T). This
  can retain history, but it is outside the theorem's table-retained conclusion
  and cannot be promoted to native receiver access without a producing
  operation and ownership proof.

## 7. Claim boundary

This is necessary mathematics and a changed example-specific blocker. It does
not derive an event/state/record correspondence, actual-event typing, a receiver,
receiver access, or a physical law. It is not an archive-wide no-go theorem.
The independently reviewed source-necessity correction retains its original
scope. Path B remains closed; broad C3/C4–C6 and physical origin remain open.
