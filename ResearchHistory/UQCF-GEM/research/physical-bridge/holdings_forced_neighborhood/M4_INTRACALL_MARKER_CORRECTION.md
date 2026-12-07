# In-program wrong-marker generation and repair in one M4 invocation

The preceding trusted-donor construction corrected an intentionally substituted receiver value after a supplied M1→M4 handoff. Here both assumptions are removed at once for a different, operationally narrower route: **one existing M4 clone-sequence case from the two original 17-site inputs**, no added row, no edit of any intermediate table, no external program handoff. The shared list is [(8,9),(4,7),(8,6),(3,0),(8,9)]. The commands and invocation are still supplied. Only original Z={9,z} differs initially, z=2 or 5.

## Exact intra-call argument

1. The first 8←9 has sole slot Y, donor Z, and writes {8,z}.
2. 4←7 overwrites only A from the common B data. This makes A independent of z and preserves its co-ownership of 8 and 9.
3. 8←6 has exactly slots W,Y and two demands {3,8} and {5,8} from the two unchanged rows {3,6} and {5,6}. Stock sorting assigns those two values in a way that depends on presentation. Call their respective holders C and P (one of W/Y each). These names are inferred from the actual generated holdings, not given to the program. After this operation both arms have collapsed to the same record {5,8} at P, although Z remains source-specific. For z=2 this is a wrong nonempty marker, produced by the original program, not injected.
4. 3←0 touches exactly C,D,F. Its three demands are two rows containing both 8 and 9 and one containing neither. Whatever assignment priority is used, none of these three remains a slot for 8←9. P is never touched by this clone. No other row has 8 without 9.
5. The last original 8←9 therefore finds sole slot P and sole donor Z. It writes {8,z}; in arm 2 only P changes and in arm 5 the same command is a no-op. At the actual prior stage the two whole tables differ only in Z and the receiving row P is identical. Afterward the tables differ exactly at Z and P.

Thus the correction's current donor, payload and receiving row are determined from the original code's live state. The specific name W or Y still varies with role-pairing presentation, but the same generated {5,8} carrier is corrected in either presentation and in both source arms. Both primitives and donor identity are checked by original code; the theorem does not require choosing an external observer to recognize P. In particular it is not just a repetition of the supplied-fault M1→M4 test.

## Controls and remaining gap

Deleting the fourth command leaves two live slots and one demand before the last clone, so stock puts a full-width fallback into the unmatched row. With all five commands, there is no fallback, and only the stale record is replaced during the final correction. The completed-clone ranks from initial 8 are [8,8,7,6,6]; after correction no compatible tree remains in either arm. This path removes a cross-case handoff and manual fault preparation, not the supplied command list, the initial choice to invoke it, numeric effects on recipient names, or the need for a matter-of-origin guarantee. The original source record persists unchanged in the table. It does not derive geometry, phase, conserved grade, or physical time.

The analytic slot/demand argument covers all presentations with the fixed uniform floors. The corroborating replay checks both sign orientations, several relative shifts and both row orders, uses both source arms with the same calls, reconstructs slot/demand endpoints separately, and verifies original execution and the omitted-step control. This is a proof-backed construction, not a numbered search campaign.
