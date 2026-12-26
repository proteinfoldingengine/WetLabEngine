# Retaining a distinction and detecting it with a fixed test

F16 / Q02-R28-RETENTION-AND-SILENCE · [Scope]( https://github.com/proteinfoldingengine/WetLabEngine/blob/5acefc45806d11effde678369107f3f4ab9b7765/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/RETENTION_SCOPE.md ) · [Reviewed baseline §5.6.14](https://github.com/proteinfoldingengine/WetLabEngine/blob/4f468b0e2a593655d55cf3282985ec5f31f94d4b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Exact checks](retention.py) · [Output](RETENTION_REPLAY.txt)

## What is being varied?

The earlier calculation compresses the two successful probes to the normalized old carrier states x (precursor) and d=(x+u)/√2 (focus), in the existing orthonormal basis z,x,u. Use the inherited fixed closure effect C and response effect T/3, with

    C = [[0,0,0],[0,1/4,−1/6],[0,−1/6,5/9]],  T=|u⟩⟨u|.

Closure expectations are 1/4 and 17/72. Trace distance D (half the trace norm of the difference) is 1/√2. We compare candidate outputs of these two normalized probes, keeping the pointer z fixed and evaluating only this three-dimensional carrier. Any extension to a separate memory changes what distance is being compared. No later operation is assumed to exist. Silence means zero weight under the specified response test.

## 1. Recovery permits silence

Swap u and z, fixing x. The two states become x and (x+z)/√2. Both are silent. The same swap recovers every input exactly, including correlations with any untouched reference. There is no added capacity. The focus closure expectation changes to 1/8. This is an active alternative relative to a fixed effect. Moving the effects along with the states preserves the old predictions. The counterexample preserves the states' entire mutual geometry, not their alignment with all the original effects. It concerns hypothetical continuations after compression, leaving the original records untouched. If no transformation occurs the original probabilities stay as they were and no event need occur.

## 2. How distinct can two silent outputs remain?

Now require both closure expectations again on the outputs. Under silence the outputs are supported on span(x,z), where closure measures x weight divided by four. The precursor must equal X=|x⟩⟨x| and the focus must have x weight a=17/18. For any focus output ρ,

    D(X,ρ)² ≤ 1−a.

This standard pure-reference trace distance bound follows by convexity over pure components and concavity of the square root (also [Fuchs–van de Graaf](https://math.berkeley.edu/~linlin/qasc/live_notes_0121.pdf#page=81)). Thus silent outputs can retain at most **1/√18**, exactly one third of the original distance. Distinctness alone survives. The earlier dephased example has distance 1/18.

The maximum is attainable with a single channel on the two inputs. Put ψ=(√17 x+z)/√18. Map x to x⊗e₀ and d to ψ⊗(3e₀+√8 e₁)/√17. The Gram matrix is unchanged, hence this defines an isometry on their span. Discard the auxiliary factor. This is a channel construction for sharpness, with auxiliary space explicit. The swap above and the next saturation need no auxiliary space.

## 3. Keeping the original distance

Keep both readings and precursor silence. Require output distance at least the input distance. Again the precursor is X, so a≤1/2. Let t be the focus u weight and r the real x,u coherence. Positivity gives |r|≤√(at). Hence

    17 = 18a + 40t − 24r ≤ 9 + 40t + 24√(t/2).
    q=√(2t) ≥ 0 implies 4(5q−2)(q+1) ≥ 0.

Thus **t≥2/25**. Conditional response is at least **2/75**. Weighting by the original focus success J=3/55 gives **2/1375** if that success is used. The following unitary fixes x and attains equality.

    u ↦ (−2u+√21 z)/5,     z ↦ (√21 u+2z)/5.

The original §5.6.14 bound concerns the same input pair. The present bound compares different possible outputs, under extra constraints on two probes, allowing leakage. There is no claim that all closure readings or coarse success probabilities repeat.

## 4. Why the precursor condition matters

Release precursor silence alone. Keep focus output ψ silent and put w=(x−√17 z)/√18. A precursor output (ψ+cos(θ)w−sin(θ)u)/√2 has constant inner product 1/√2 with ψ. Its closure expectation starts below 1/4 and ends above 1/4 as θ runs from zero to π/2. Some interior angle matches 1/4 exactly. A unitary realizes the two outputs by Gram equality. The precursor then responds. Thus preserving both readings and distance excludes simultaneous silence but does not choose the responding probe.

## Interpretation

The inherited readings do not impose their own repetition. Even reversible information retention allows silence relative to the fixed test when retests are free. Under the two retests, retaining more than one third of the initial distance excludes joint silence. Neither retesting nor a distance floor nor physical invocation follows from static consistency. These are mathematical controls, with no empirical or priority claim. The next test is whether another already recorded relation can witness a distance above the threshold **on the outputs** without assuming full distance preservation.
