# GC05 · Robust six-label threshold

F16/Q02-R28-GENESIS-COLLECTIVE-GC05 · 25 December 2026 · proteinfolding-gpt · RAOP v1.2 · companion to GC04, same definitions and review packet

**Five omitted pairs are necessary and sufficient for a nonempty open set of six-label tables** with all deletion minima two and global minimum three. This is stronger than keeping only the exclusion stable. Openness is in the full list of independently supplied fidelities for a fixed graph. It does not mean openness relative to deletion-compatible data.

On any five labels, rotate the first Bloch vector north and put the second on the zero meridian. This is possible also at the poles. One polar angle and three pairs of spherical angles give a compact seven-parameter box covering all possible qubit dots by a smooth map. More than seven specified edges therefore give an image of empty interior. Indeed subdividing each interval into N pieces gives at most N⁷ boxes of image diameter O(1/N) by bounded derivatives, hence vanishing total volume in any higher dimension. But coordinate projection of an open set is open. Consequently each of the six deletions carries at most seven edges. Every edge appears four times, so 4E ≤ 42 and E ≤ 10. At least five of the fifteen pairs are missing.

For sufficiency use [GC03](https://github.com/proteinfoldingengine/WetLabEngine/tree/f0a16cd8da9134b211e30d658fc1bab72751b548/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc03/) with five rim vertices and one hub, ten specified edges. Its two invertible Jacobians, path construction and phase exclusion give an open set with strict witnesses and unrestricted exclusion. The count alone would not prove this direction. This does not give a uniform noise radius around the symmetric center for strict fits.

Finite check with Python 3.12.16, expected output 10 and 5 on one line.

```python
from itertools import combinations
V = range(6)
edges = list(combinations(V,2))
wheel = [(5,i) for i in range(5)] + [(i,(i+1)%5) for i in range(5)]
def counts(E):
    return [sum(i not in edge for edge in E) for i in V]
assert counts(wheel) == [7]*5+[5]
assert all(max(counts(E))>7 for E in combinations(edges,11))
print(len(wheel), len(edges)-len(wheel))
```

Next GC06. For a general number n≥6, deleting each vertex gives (n−2)E ≤ n(2n−5), so E ≤ 2n−2. Are the even rim wheels also sufficient for an open set at this bound? The odd-center parity proof fails. Test a nonclosing signed azimuth sum away from the center and break the even cyclic Jacobian degeneracy. Require exact global feasibility, unrestricted exclusion and strict deletion fits.
