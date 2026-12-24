# Why allowing mixtures matters

Coordinator supplement, outside the frozen review. Ignore the common root and let the optional tips be a and b. The four views are ∅, a, b and ab. Both tips have certified extensions outside these views. Compare ab to a, ab to b, and b to ∅. These comparisons form a connected path, but a is never compared downward.

For deterministic outputs, sharing a possible output means equality. Connectivity forces the output ∅ everywhere. For randomized outputs, fix ∅ and a, send b to ∅, and send ab with equal probabilities to a and ∅. All required comparisons have shared outputs and every output is fixed upon repetition. This second rule leaves a unchanged. Adding the comparison from a to ∅ forces the minimal rule.

[Thirds-grid control](thirds.py) checks the same three families by integer matrix multiplication, with rows scaled by three. It finds 38, 23 and 212 idempotent kernels respectively and checks all 8, 16 and 32 comparison masks. These counts are specific to this grid.