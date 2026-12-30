# Batch 83 · Does finite entropy bound relational structure?

A single two-bit Shannon entropy source supports every finite partial order as inclusion among binary events, even with each event probability between one half and three quarters. A uniform positive separation in disagreement probability would bound their number. The entropy bound alone supplies no such resolution.

## The counterexample

[Batch 82](../batch82/README.md) used uniform degree and path bounds. Test whether bounded Shannon entropy of a common discrete source forces those bounds when relations mean strict event inclusion. There is no assumed metric on events, clock or scheduler.

Use a positive integer J with P(J=j)=2^(−j), j ≥ 1. Its entropy in bits is the sum of j/2^j, equal to 2 by the geometric series. Label a finite partial order by 1 through n. For each x take

    E_x = {1} ∪ {j+2 : j ≤ x in the given partial order}.

Every event includes atom 1 and excludes 2. Each has probability strictly between 1/2 and 3/4. Transitivity gives inclusion for comparable elements. Conversely the private atom x+2 belongs to E_x and proves x ≤ y whenever E_x is contained in E_y. All indicators are deterministic functions of J, so their joint entropy is at most two bits. Equivalently truncate after n+2 atoms and pool the tail into one atom. This finite source gives the same events with entropy 2 − 2/2^(n+2) bits.

An arbitrarily large star and an arbitrarily long chain therefore occur even using only cover edges. Both can coexist by taking the disjoint union of their orders. The construction represents the order chosen by the analyst. It does not generate that order, determine optional shortcuts or derive the event menu. The source can have arbitrarily many possible values despite its low average information.

## A sufficient extra premise

Suppose the source has entropy at most H bits and distinct binary events disagree with probability at least δ > 0. Keep the atoms with probability at least 2^(−2H/δ). For H > 0, the discarded mass is at most δ/2 by bounding the expected surprisal from below on that tail. There are at most floor(2^(2H/δ)) kept atoms. Restrictions to them distinguish every event, giving at most 2^floor(2^(2H/δ)) events. For H = 0 there is one atom up to null sets. This sufficient bound requires a uniform δ. Neither a separate positive gap for each finite instance nor nontrivial individual probabilities provide it. On the geometric source, two successive nested events can differ on just one arbitrarily rare atom.

## Why the recovered work matters

[Historical findings and limitations](SOURCES.md) · [Screening ledger](screen.json) · [Python replay](check83.py) · [Output](output.txt). Run python3 check83.py. The replay deduplicates transitive closures for orderings consistent with a fixed numbering through six vertices, tests star and chain sizes up to 1,000 and checks the classical scalar control. The proof covers every finite size. This is a classical counterexample to one proposed implication. No physical readout, quantum mechanism or universal impossibility is inferred.
