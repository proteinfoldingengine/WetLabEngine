# M9: an inherited write enables another write, then both orders rejoin exactly

## Two-withdrawal criterion

Consider a valid M9 boundary with distinct singleton leaves having union U⊆S, at least two spares T=S−U, and two supplied withdrawals: occupied x∈U and unused y∈T. No other local edits occur within the block. Let z=min(T−{y}).

- Withdraw y first: no local clearance happens. Withdrawing x next replaces x with z.
- Withdraw x first: if y=min(T), the original clearance writes y into x's leaf, making the otherwise inactive withdrawal of y trigger a second clearance y→z. If y≠min(T), the first clearance chooses z and the later withdrawal of y still does nothing.

Thus both orders end with the same **indexed** leaf memberships and the same parent-support row. They differ in the number of clearances if and only if y was the minimum spare, and only in that case is the second clearance causally enabled by the first write. The implication is a checked dependency between leaf writes conditional on the two commands, not an explanation of who scheduled either parent command. For either order with y=min(T), nested primitives count 6 versus 4 (two parent withdrawals plus two versus one clearance, two primitives per clearance). No leaf naming or comparison of clocks is needed to distinguish whether the second clearance took place. Selection of the minimum is the inherited, supplied numeric order; this is not an uncolored invariant selection law.

## Complete exact stock rejoin

On the four cases emitted by the original M9 generator, the unchanged complete `native` outputs each pass their original full verifier. Screen these four outputs for two adjacent parent edits deleting an initially active label and the initial minimum spare at one child, with room for both withdrawals. There are exactly 39 candidate windows in this finite scope, including overlapping windows: (h,q)=(2,3): 3, (2,4):13, (3,3):4, (3,4):19. Stock takes the two-clearance order in 30 and the one-clearance order in 9. Each alternate splices just one parent intermediate plus the local nested block; no suffix edit is changed. Every whole spliced path passes the original width/cover/primitive and nested path validators, including global cover deviation, and rejoins the stock path at the **same complete, indexed nested state** before the suffix. This is not just agreement of parent support or an unlabeled isomorphism. The alternate path is not claimed to be the exact certified M6 plan or a second stock invocation.

For example, in (h,q,r)=(2,3,6), parent frames 3→5, original nested frames 7→13, row index 4 / child 13 has S={1,2,3,4}, leaves ({2},{1}) in slots 14,15. Stock `−1,−3` writes 1→3→4 in leaf 15. The reversed `−3,−1` writes only 1→4. Both have child support {2,4}, leaves ({2},{4}) and the same **entire** nested state at the join; the original suffix is then reused unchanged. Original-byte binding and check outputs are in the replay. Counts concern separate one-window substitutions, not the composition of all 39 substitutions.

## Scientific boundary

The long arm contains a genuine inherited write that makes a later offered edit produce a receiver rewrite, with a same-start, same-end, same edit-set adverse control. Neither the terminal memberships nor knowledge of the withdrawal set identify how many local interactions occurred. This is a constructive dependency inside a supplied edit sequence, not a claim that the system intrinsically chooses the sequence or retains its order in the terminal state. We do not add a detector, event flag, source adapter or reader, and do not establish a P1 source-provenance/physical correspondence.

The local minimum-spare reasoning extends the [reviewed parent-return result](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7449658888). The new advance here is this exact two-withdrawal criterion and full-path stock-anchored splice validation.
