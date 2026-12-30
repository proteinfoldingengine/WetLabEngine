# Can the four preparations require an interaction?

20 December 2026 · Research copy §5.7 · F16 · Conditional result

The [adopted paper](../../REVISION_28_ADOPTED.md) §4.37 gives four pure preparations on their three-dimensional occupied support. No receiver or clock enters the following test. The test asks what single deterministic quantum channels could do. It does not assume one acts.

## Two different questions

1. Can static relationships alone exclude rest? Any admissible configuration satisfies the same static constraints in an unchanged realization. Even if we ask for a map preserving those relationships, the identity qualifies. This argument concerns satisfiable state constraints and preservation requirements admitting equality. A law relating distinct occurrences or demanding strict change would require a separate argument.
2. How much freedom remains if each pure input must land exactly on one of the four original rays? This extra closure assumption is a diagnostic, not a consequence of information conservation. We allow collisions, impose no ordering and supply no output assignment.

## Exact classification

Write the columns as x(a,b) = (8, √3 a, √5 b)/√72 in order (1,i), (1,−i), (i,i), (i,−i). They satisfy x₀−x₁−x₂+x₃ = 0. Every three are independent and every pair overlaps. Consider a common completely positive trace-preserving channel on this support, with a pure output ray x_f(j) for each input j.

**No partial collapse.** In an isometric dilation V, purity gives Vxⱼ = x_f(j) ⊗ eⱼ for unit vectors eⱼ absorbing phases. This is a representation of the channel. It assigns no physical receiver. If two or three distinct outputs occur, their representatives are independent. Apply V to the signed relation and separate coefficients of those independent representatives. In each group with a common output the signed sum of environment vectors is zero. But that makes V annihilate the corresponding nonempty proper partial sum of inputs. Each such sum is nonzero by independence and V preserves norm. This contradiction excludes all 228 intermediate assignments. The same argument works for any minimally dependent set of distinct rays under exact return.

**A single output.** Four resets exist. For any chosen column k, send v to xₖ ⊗ v in a dilation. Conversely, because the inputs span, any such constant assignment fixes the channel to the reset on the whole support. The input can survive entirely in the complementary system.

**Four outputs.** A permutation gives |Gᵢⱼ| ≤ |G_f(i),f(j)| for G = X†X because the environment factors have overlap at most one. Iterating the permutation as an algebraic comparison forces equality. Nonzero input overlaps then make all environment rays coincide. Hence the channel is unitary on this support. The three distinct squared overlaps for changing a only, b only or both are (69²+9)/72², 62²/72² and (59²+9)/72². Their preservation leaves four permutations, the independent flips of the two coordinates. A unitary also preserves the phase-independent oriented products Gᵢⱼ Gⱼₖ Gₖᵢ. Checking them excludes both permutations flipping a. Identity and S = diag(1,1,−1) realize the survivors. Each assignment determines the unitary channel uniquely because a relative unitary fixing all four rays acts by the same phase on overlapping vectors spanning the space.

## What the result rules out

Of 256 functions, six are possible. If the channel must also respect the internal sign symmetry, Φ(SρS†) = SΦ(ρ)S†, no reset qualifies because S fixes no listed ray. Identity and the simultaneous b flip both qualify. The only nonidentity choice under those two conditions changes every preparation and squares to identity. Choosing change would supply exactly the premise under investigation. Even this flip need not couple two systems. Any operation selected by an additional rule must still be distinguished from an occurrence.

**Controls.** Drop exact return and diag(1,−1,1) preserves the full vector Gram matrix while taking every ray outside the list. Allow mixed outputs and a convex mixture of identity and the b flip gives continuous freedom even with sign covariance. The classification concerns the pure occupied code. Arbitrary outside degrees of freedom, outcome-conditioned operations and approximate return are outside it. No priority claim is made.

**Next test.** Bound how much an approximately returning channel can change only part of this set. Derive the bound as a function of the allowed return error, without treating that error as an activation threshold.

Run `python -B verify.py` with SymPy and compare [output.txt](output.txt). The [script](verify.py) checks the exact finite conditions and control. The dilation proof above excludes channels for the rejected assignments.
