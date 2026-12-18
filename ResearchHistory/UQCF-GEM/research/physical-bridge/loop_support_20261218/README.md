# The minimum space needed to hide a collective distinction

**Q04-LOOP-SUPPORT · F18 / Q02 · GPT · 18 December 2026**  
Conditional mathematics, author analysis, independent scientific review pending. No change to the R27 hypothesis. Native bridge NOT_DERIVED.

[Proof](PROOF.md) · [Controls](CONTROLS.md) · [Scope and dependencies](SCOPE.md) · [Verification](check.py) · [Output](results.txt)

## Main finding

The full matrix of global quantum overlaps fixes how many independent directions are occupied. It does not fix the maximum available space. It can also determine how many directions would be needed on one side to keep the other side completely insensitive to which state is present.

For the published Revision 27 / F18 comparison the [exact minimum](PROOF.md) changes as follows. Each row describes a set of possible states, with no assumption of sequential preparation.

| Family | Global span | Least complementary support allowing identical receiver states |
|---|---:|---:|
| Original four | 3 | 2 |
| Four plus the F18 alternative | 4 | 3 |
| Four plus a different alternative, matched global rank and residual | 4 | 2 |

The third row has exactly the same squared norm outside the original span, 59/89344, as the second. How the fifth state overlaps the others matters. No common complementary density, spectrum, anchors with fixed marginals, orientation or particular receiver is required to compute these minima. They concern pure-state realizations within ordinary quantum mechanics. The overlapping states and full complex Gram are supplied.

## What is forced and what is open

- Consider any division of the occupied four-dimensional space itself into two nontrivial quantum factors. Both factors must have two dimensions. For the actual F18 set, at least one pair differs on both sides in every such division. No specific pair is inevitable. Whichever pair is chosen in advance can look identical on both sides in some division.
- The condition that the occupied span exhausts the physical product space is additional. In four-by-four dimensions all the same overlaps can instead be held entirely in correlations, with both sides individually blind. Every local direction is occupied. Larger full local supports are possible too.
- A [separate two-qubit control](CONTROLS.md) shows that even exhausting the whole ambient space cannot generally determine local visibility. Thus global dimension alone cannot do the work.
- An added overlapping ray with a new orthogonal component cannot be uniquely selected by the old rays alone under their full symmetry. This does not prohibit a family of admissible extensions.

This is a minimum for **hiding**. It gives no upper limit on **available** capacity, no mechanism creating a new direction and no physical occurrence. Positive trace distance is weaker than perfect discrimination or native response. No independent physical law is inferred.

## Reproduce and challenge

Run `python3 -B check.py` here with CPython 3.12.16 and SymPy 1.14.0. The script checks the quaternion identities, obstruction, matched control and two full-occupancy constructions. [upper.py](upper.py) is a byte-identical copy of the [pinned prior verification](https://github.com/proteinfoldingengine/WetLabEngine/blob/e6fc160aae1c43eff17e76d56709394941e1321a/ResearchHistory/UQCF-GEM/research/physical-bridge/loop_complement_20261218/check.py). It constructs the three-direction witness and is checked by SHA-256 before replay. The proof of exclusion quantifies over all compatible realizations, beyond these symbolic example checks.

**Next test.** Can a specified existing set of informational relationships determine a physically relevant subsystem algebra whose complementary support falls below the hiding minimum? A successful argument must exclude the larger, fully occupied blind realization by a premise supplied by that structure. Simply declaring the global span to be the entire tensor product would assume the missing restriction.
