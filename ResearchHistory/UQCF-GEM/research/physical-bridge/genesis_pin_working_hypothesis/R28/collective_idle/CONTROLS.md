# What the theorem needs

## Idle and silence are separate tests

Let x₀ be the complete unchanged configuration. If x₀ satisfies each fixed predicate Cᵢ, then x₀ satisfies every Cᵢ together. No inconsistency can be inferred by combining them. What fails for the tetrahedron is the exchange of quantifiers. For every proper subset there exists a reference q at idle. There is no single q at idle meeting the same requirement for the entire set. If one fixes q first, at least one individual test already fails at idle.

The physical invocation of a channel is another premise. Four states alone are consistent, and any globally reversible evolution includes identity as a candidate unless something else restricts it. A nontrivial unitary on A alone with the complement left in its blank changes some preparations yet gives the same complementary output for every input. This rules out inferring complementary distinguishability from mere activity.

## Dimension and access

The theorem identifies a retained qubit and allows its entire complement. An extra unused source level in dimension three lets a reference on that level pass with overlap zero without changing the original two-dimensional family. The benchmark must refer to the same space. Reading just a subpart of B also need not work. Append an unused blank to B and that part alone remains silent.

## Reversible evolution with a mixed blank

A unitary on the source and a mixed auxiliary system preserves global information, but the accessible auxiliary system need not include its purification. Here is a concrete failure of the all-pairs conclusion at c=17/40, strictly less than 1/2. This control does not establish failure at 1/3.

Use a qutrit auxiliary with weights (5/8,3/8,0). For input bit i write s=(−1)ⁱ. Define the following four orthonormal images, with the input bit first.

    |i,0⟩ ↦ (|00⟩ + s(4|11⟩+3|02⟩)/5)/√2,
    |i,1⟩ ↦ (|10⟩ − s |12⟩)/√2.

Complete these to a unitary as in [verify.py](verify.py). For either bit, A has diagonal (17/40,23/40) and B has diagonal (1/2,1/5,3/10). The B coherences cancel exactly between the two initially occupied branches. Both reduced matrices are diagonal.

Include an independent maximally mixed flag in B and use it to control an input Z before the unitary. Tracing out B now averages the input with its Z conjugate. The output A is constant on every input. For the two basis states B including the flag still gives identical outputs. Thus the single test [0] at 17/40 passes the full tetrahedron but a distinct pair has zero distance on B. A fixed input rotation can send the eigenbasis of any one tetrahedral difference to the two bit axes and hide that selected edge as well.

This operation preserves global trace distances because it appends a fixed mixed state and acts unitarily. If the purification is retained as part of the full complement, the isometric theorem applies again. The example distinguishes global reversibility from information being locally available.

## Reproducibility

Run `python3 -B verify.py` with assertions enabled and SymPy. The deterministic verifier constructs the four projectors and all 14 nonempty proper subsets, checks a complete unitary extension, six edge-specific witnesses at three thresholds, a noncentered family and the two symbolic trace-norm polynomials. It also checks the unused level, source-only unitary and mixed-blank examples. [Output](REPLAY.txt). The general result rests on the [proof](PROOF.md).
