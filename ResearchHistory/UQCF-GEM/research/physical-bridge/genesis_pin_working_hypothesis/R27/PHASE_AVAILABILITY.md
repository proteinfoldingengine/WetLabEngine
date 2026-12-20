# Does R27 make its phase directions physically available?

F16 · proposed Q01-R27-PHASE-AVAILABILITY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay only. Independent scientific review pending.

**No entailment from the quartet geometry alone.** The same four alternatives admit descriptions with different operational resources. Even granting all three intersection tests leaves the sign of the intrinsic contrast hidden. A specific archived split makes the sign statistically accessible in joint correlations. Any of the four original rays works as a fixed reference. Forgetting a uniformly randomized reference cancels this signal exactly.

## What is already encoded

Use the [intersection lines](ALIGNMENT.md) and [previous contrast](INTRINSIC_VISIBILITY.md). In coordinates e,f,g the ordered alternatives are (8,√3,±√5)/√72 followed by (8,i√3,±√5)/√72, positive sign first. Write Pᵢ for their projectors. Let A,B,Z project respectively onto f, x = 8e + √3(1+i)f/2, and g. Then

    C = i[A,B]/√((3/131)(128/131)),    C² = I−Z,
    h = √6/9,    scores of C = (−h,−h,h,h),
    (P₂+P₃−P₀−P₁)/2 = h C.

We ask how far one binary effect can separate inputs 2,3 from 0,1. Its gap is the smaller positive-class probability minus the larger negative-class probability. The best gap is at least zero since a constant effect is possible. This is a one-use probability difference, independent of within-class weights. Mixtures below certify upper bounds by convexity even if no such mixture can be prepared.

With arbitrary effects the gap is exactly h. Comparing class averages bounds it by the positive trace of h C, namely h. The effect (I+C)/2 attains this bound on the four original inputs. It does not require preparing either eigenray. Its physical implementation is an additional premise.

## A countermodel with all three intersection tests

Grant the original inputs as alternatives, and projective tests of A,B,Z with their complementary outcomes and Lüders updates. Allow finite adaptive sequences, classical randomization and conditioning on nonzero-probability outcomes. This is a resource model for testing logical necessity. It makes no assertion that nature imposes this restriction.

After changing coordinates by diag(1,exp(−iπ/4),1), all the outcome matrices are real. Inputs 0 and 2 become complex conjugates, as do 1 and 3. Every fixed path has a real matrix product K, hence equal squared output norms for conjugate inputs. Summing paths and conditioning preserves equality. The gap is zero. This argument covers real Kraus paths generally. See [Wu et al.](https://arxiv.org/abs/2007.14847) for related work on real operations.

For the stated projective tests there is also a sharp preparation ceiling. Each target projector H± = (C² ± C)/2 has maximum conditional squared overlap

    1/2 + 4√6/67.

Indeed the first A or B test, either outcome, reduces the e,f component to a real line up to a scalar, or kills it. Further tests preserve that property and never mix g into the plane. Since C is purely imaginary in these coordinates, the resulting overlap is at most 1/2. With only Z tests the plane is unchanged or removed. The largest initial target probability is 67/144+h/2. Conditioning on I−Z divides this by 67/72, attaining the ceiling. Convex mixtures cannot improve it. The ceiling need not hold for larger operation sets.

## The archived relay and a reference control

Use the [relay](RELAY.md) and [sector reduction](RELAY_COMBINATIONS.md). Take P=P₀, Q=I−P, S=ee†. For the three flags P,SQ,(I−S)Q, class weights (1/2,1/2) and (4/5,1/5) produce identical distributions. Thus flags alone give zero uniform gap, even though some individual pairs differ.

On the archived Bell probe after discarding flags and old token, the pointer and spectator together have fixed orthogonal sector states with probabilities

    Dⱼᵢ = |⟨j|P|qᵢ⟩|² + |⟨j|Q|qᵢ⟩|²,    j = e,f,g.

Without this split all four columns are (64,3,5)/72. With it, the flag collision above has sector difference (0,2/27,−2/27). A binary effect with sector weights (0,1,3/67) gives probabilities

    (3/67, 3/67, 71/603, 193/1809).

Its gap 112/1809 is optimal. Compare input 3 against inputs 0,1 weighted (285/4154,3869/4154). The sector difference is (−112/1809,112/1809,0), bounding every effect by that same gap.

Replacing P₀ by Pⱼ permutes columns by binary exclusive-or with j. This follows from flipping g and conjugating with a compensating f phase, both preserving coordinate probabilities. The verifier checks all four. A fixed known reference therefore always works, reversing the outcome convention for j=2,3. A uniform unrecorded reference makes all columns equal. Keeping just the reference class suffices to restore the gap by reversing the binary outcome when appropriate. These are controls on a supplied apparatus. They neither derive a choice of reference nor require a record to form.

## Scope and replay

The distinction is between defining a direction, preparing it and using it. The quartet supplies an algebraic contrast. The split, Bell probe, retained systems and readout remain supplied. There is no inference of initiation, physical occurrence or a universal restriction on quantum operations.

Run python phase_availability.py with SymPy and assertions enabled in this directory. The [verifier](phase_availability.py) imports intrinsic_visibility.py and checks the finite identities used in the proofs. The arbitrary-path step follows analytically. [Exact output](PHASE_AVAILABILITY_REPLAY.txt). The sector reduction uses the earlier relay calculation.
