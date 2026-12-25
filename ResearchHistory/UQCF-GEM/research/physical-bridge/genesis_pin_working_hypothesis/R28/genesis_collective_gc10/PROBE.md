# GC10 • numerical falsification attempt and simpler proof route

Unreviewed continuation, outside GC09. Run `python3 probe.py` with NumPy. Representative output below. Allow rounding in the finite differences.

```
24h, smallest qutrit singular value 0.11129159824463031 0.0008826341445206564
delete 0 smallest qubit singular value 0.0005044848584050983
delete 1 smallest qubit singular value 0.0005044506280446952
delete 2 smallest qubit singular value 0.00043029677703179073
delete 3 smallest qubit singular value 0.05556602633013298
delete 4 smallest qubit singular value 0.11078466007044514
delete 5 smallest qubit singular value 0.05556602633013296
```

The inner triangle need not be equilateral. Use inner representatives √p |r⟩ + √(1−p) exp(i j t) e₃ for j=0,1,2 with p and r from the checkpoint, t small positive. All matched fidelities are exactly 1/2. In the projective line through |r⟩ and e₃, the three inner Bloch points lie on a circle of nonzero height 2p−1. Three distinct points on that circle are linearly independent because the plane misses the origin. The maximum inner dot deficit is 4p(1−p)(1−cos(2t)) for t small. It suffices that 24 times this quantity is below one for the path contradiction, even if any one inner edge is missing. The test uses t=0.05 radians. The three distinct points are all close to the negative unused axis in the deletion construction after rotating the pair into place and completing the triangle. Check the equilateral proof from CHECKPOINT.md with this unequal triangle instead. At collapse the unitary derivative for spokes is onto, so remains onto for sufficiently small positive t. The measured singular values at 0.05 are diagnostics, not certified interval bounds.

Next audit the incidence of all nine edges, classify the other cubic core and distinguish a property of this table from a property of every table on the prism. No public review request yet for GC10. Check [GC09](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8073661601) first.
