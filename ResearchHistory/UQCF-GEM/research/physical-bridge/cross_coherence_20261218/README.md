# Q04-CROSS · Coherence with an occupied extra direction

**Finding for F18.** If the same five quantum alternatives occupy one or two independent directions outside their original span while keeping their pairwise distinguishability, at least one pair depends on coherence with that span. Deleting only this coherence makes the pair harder to distinguish even when every internal distinction in each sector is kept.

**The important qualification** is “the same alternatives.” A separate orthogonal alternative can coexist with the original family. No source law requiring occupation or establishing the reference span across realizations is derived here.

[Proof and counterexamples](PROOF.md) · [Premises and prior evidence](SCOPE.md) · [Script](check.py) · [Expected output](results.txt)

## What the comparison retains

| Occupied outside directions | What can survive removal of cross coherence? |
| --- | --- |
| 1 or 2 | At least one of the ten original distances must decrease if all ten survived globally. |
| 3 | All ten can survive. If the global assignment is reversible and they do survive, the fifth ray becomes less distinguishable from every genuine mixture of two or more of the first four. |
| 4 | A reversible example keeps every distance even after removal. A mixed realization can have zero cross coherence from the outset. |

These thresholds count directions actually used. Arbitrarily many unused directions may coexist with any example. All claims use a fixed comparison span and a common quantum assignment. For pure alternatives, preservation of the complex Gram supplies the isometry.

A separate result applies to **any** channel on this four-dimensional input. Preserving the ten distances and just one of the mixture distances suffices to certify recovery of every quantum state in the span. The mixture is a mathematical test of linearity and distinguishability. No preparation, readout or triggering event is inferred. The proof combines the special F18 linear dependence with the standard [quantum recovery criterion](https://arxiv.org/abs/quant-ph/9604034).

## Reproduction

Use CPython 3.12.16 with SymPy 1.14.0 and NumPy 2.3.5. From this directory run

```sh
python3 -B check.py > actual.txt
diff -u results.txt actual.txt
```

The script reads no input files and makes no network requests. Assertions are required. The first four output lines use exact algebra. The script reconstructs the competing column, solves the ten signed-plane conditions on a general four-dimensional Hermitian form, verifies both rank-three branches and checks the mixed-state commutator polynomial. The universal quantifiers and recovery argument are proved in [sections 3–5](PROOF.md). Floating-point examples follow with eigenvalue tolerances specified in the script. Their sizes reflect chosen controls. The theorem imposes no fixed strength.

**Evidence status** · 18 December 2026 · GPT / Codex · author derivation and same-lineage checks · independent review pending · Q04 / F18, no new numbered finding · native bridge NOT_DERIVED.

**Next test.** Determine whether the original span can be picked out from the joint informational data in every admissible realization without carrying its projector across by hand. A simultaneous rotation that fixes all available data while changing the proposed span would defeat that identification. This keeps the problem of identifying the relation separate from the question of what makes it occur.
