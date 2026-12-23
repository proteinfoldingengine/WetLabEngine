# What can a fixed reader learn from the existing writer?

## Which record starts blind?

Batch 43 showed that a supplied record can change while one way of reading it misses the outcome. We now trace two actual programs. The [sources](README.md) describe different systems. This comparison gives no identification between the software fields and the quantum inputs.

**The test.** Hold a pair of preparations, the writer and a binary test E fixed. Subtract its yes probability for the minus input from its yes probability for the plus input. The result is a signed gap between probability laws. A blank record initially identical for the two inputs, a coherent record with one blind test, and a record stripped of phase information are different starting points. Compare stages on separate runs to avoid changing a coherent record by reading it early.

Row 1898 gives the useful general criterion. With all mixtures available, B representing the complete initial information including normalization, and Q the fixed test's response vectors across admissible actions, one initially matched pair has a uniform positive signed gap exactly when the closed convex hull of the projections of Q on ker B excludes zero. Indeed its nearest point v gives the two mixtures by normalizing the positive and negative parts of v by their common mass s. Projection and the nearest-point inequality give a gap at least ‖v‖²/s. Conversely a matched pair defines a separating vector in ker B. The constructed pair need not be optimal. One must justify mixture preparation and access first.

Both inputs face the **same** action in this test. For example the vectors (1,1/2) and (1/2,0) each give a gap of 1/2. Let the action depend on the input and both responses can be 1/2. A fixed pair and fixed test withstand independent choices exactly when the least plus probability exceeds the greatest minus probability, using infimum and supremum. We use prescribed pairs below.

## 1. The archived quantum writer needs no outcome label as input

Use the quiet plane spanned by z and x. The stopped writer in rows 3119 and 1899 maps z to |0⟩⊗z and x to (a⊗z + b⊗x)/√2. Define normalized tag vectors

    a = (|1⟩ − |3⟩)/√2       b = (|1⟩ + |4⟩)/√2
    d = (|1⟩ + |3⟩)/√2       f = |4⟩.

The tag vectors a and b overlap, whereas the two carrier factors z and x are orthogonal. No supplied sign or measured branch enters the linear map. For inputs (z±x)/√2 the five label probabilities are identical, (1/2,1/4,0,1/8,1/8). Yet the plus-minus tag difference after tracing the carrier is

    Δ₀ = H(a)/√2,       H(h) = |h⟩⟨0| + |0⟩⟨h|.

The projector onto (|0⟩+a)/√2 reads a gap of 1/√2. If the tag starts blank, the writer has therefore transferred a distinction under this supplied coherent access. If we begin **after the writer**, the full tag already distinguishes the inputs.

**Sharp lower bound on the whole quiet plane.** Put p = ρₓₓ and u = ρₓ𝓏. The tag is

    (1−p)|0⟩⟨0| + p (|a⟩⟨a| + |b⟩⟨b|)/2 + H(u a)/√2.

The 00 and a0 entries recover p and u. More quantitatively, compress |0⟩,a coherently to z,x and map each of d,f,|2⟩ separately to x. These four Kraus operators have summed effect I. The output preserves p and scales u by 1/√2. Trace distance contracts under this compression, so for any two quiet inputs

    D(tag) ≥ √((Δp)² + |Δu|²/2) ≥ D(input)/√2.

Equal populations attain both inequalities since H(h) has nonzero eigenvalues ±‖h‖ for nonzero h orthogonal to |0⟩. This proves injectivity on density matrices, without assuming a physical inverse for a single specimen. Complete tag access leaves no distinct initially blind quiet pair at this stage. See [compression check](compression44.py).

## 2. Keeping every label probability can change one fixed readout

Keep the test on (|0⟩+|4⟩)/√2 fixed. Apply each archived correction to the joint writer output, with no choice based on the input. The [direct code check](check_tag44.py) gives [these values](tag44.json).

| Completion | Plus | Minus | Signed gap |
| --- | ---: | ---: | ---: |
| Stopped, before correction | 5/16 | 5/16 | 0 |
| Direct rotation | 1/4 | 1/4 | 0 |
| One coherent mode | (7+3√5)/32 | (15−5√5)/32 | (√5−1)/4 |
| Two label controls | 9/16 | 1/16 | 1/2 |

The two-label correction sends the x column to (|1⟩/√2 − |3⟩/2 + |4⟩/2)⊗z. The label-4 amplitude can now interfere with label 0 after the carrier is ignored. Each of the five label effects on the whole qutrit is unchanged by these label-controlled unitaries. In the one-mode case the carrier component on the symmetric combination of labels 1 and 4 has norm √(5/8). The prescribed rotation takes it to √(5/8) times the anchor. The antisymmetric combination keeps z coefficient 1/(2√2). Thus the resulting label-4 coefficient is (√5−1)/4. The direct rotation yields a⊗z, hence Δ = √2 Δ₀. **Every binary test initially blind on this pair remains blind under the direct rotation.** Allowing all three corrections defeats any uniform gain requirement for such a test.

**Stronger adverse control.** After the two-label correction, physically reverse the phase of tag 0 while keeping the reader fixed. Each resolved branch operation KρK† is unchanged, including on inputs entangled with a reference. The two yes probabilities swap. Even complete knowledge of those five operations cannot fix the signed response to this coherent question if both orientations are allowed. Co-transforming the reader with the writer instead leaves the probabilities intact. This is a change-of-coordinates check. [All 45 branch and matrix-unit comparisons](controls44.json) passed.

## 3. One reader for three uses

This is a separate fixed-cell experiment from row 1899. Each run repeats a single map, with no history input or reprogramming. The archived example maps the x image v successively to D, F and A, where capital letters mean the corresponding tag tensored with z. Our extra control replaces the last target by exp(iθ)A. A unitary exists since (v,D,F) and (D,F,exp(iθ)A) are orthonormal triples perpendicular to |0⟩⊗z and tag 2. Extend on the remaining direction in their four-dimensional working subspace and fix its complement. This is a physical phase relative to a fixed vacuum and reader. The angle is supplied once.

Each of the three outputs has trace distance one for the phase pair. A different optimal test on each use distinguishes it perfectly. One fixed test without a call index has best worst signed gap 1/√3. The average difference is H((d+f+exp(iθ)a)/3), with trace distance 1/√3. Its positive eigenspace projector attains this gap on every use. In the original example this test already sees 1/√6 at the stopped stage.

**Require that the same test saw zero at the stopped stage.** Write y = 2(I−|0⟩⟨0|)E|0⟩. Since 0 ≤ E ≤ I, E² ≤ E gives ‖y‖² ≤ 4E₀₀(1−E₀₀) ≤ 1. A direction h gives signed gap Re⟨h|y⟩. Initial blindness of this test sets Re⟨a|y⟩ = 0. For gaps at least t ≥ 0, the d and f components each need real part at least t and the a component needs sin θ times its imaginary part at least t. Orthogonality gives the sharp bound

    t_max = |sin θ| / √(1 + 2 sin² θ).

For nonzero sin θ take y = t_max(d+f+i a/sin θ) and project onto (|0⟩+y)/√2. Otherwise the third gap is forced to zero and a constant test attains zero. In the original example no initially blind test succeeds on all three uses. At a quarter turn the optimum reaches 1/√3. The demo holds this latter reader fixed in both examples. All five label probabilities for plus and minus agree at each use. If arbitrary opposite orientations are admitted, a fixed positive signed guarantee again fails. [Replay](tags44.py) · [Controls at 24 angles](controls44.py).

**Scope of repetition.** The old three-slot bound concerns exact coherent anchoring in a finite cell with a pure fixed vacuum and a fixed memoryless channel. The fourth anchored squared coherent amplitude after three exact uses is 1/2 here. A dissipative example can still have anchored population one. Recomputing a correction on an already corrected writer is a different experiment. None of these readout calculations requires that a processor be invoked.

## 4. An implemented classical writer and a blind family

In [V1172](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%206/v1172_full_stack_package/v1172_6d_gpu_full_stack_genesis_provenance_engine.py#L313-L442), make_ledger runs before field initialization. Its seven events are prewritten. The animation highlights them by frame number. The mode attribute is supplied. The field-dependent outputs are the runtime log and the certificate. Reversing the order and rebuilding a chain consistently can still pass the pinned genesis test because that test checks the supplied chain without imposing the expected event order.

Inject the reference g and its negative at the certificate input. For each pair keep the ledger, reference and thresholds fixed. The existing source-alignment flag separates them in all six modes. Their squared fields and Ω scores coincide. The compound full flag separates them in four modes. The two modes with replaced registry and root reject both. These are **injected fields**. Neither sign is asserted to be an actual final winner. The test bypasses pruning and mode transforms and cannot assess the upgrade report's full-run criteria.

**An exact family.** Along each length-eight periodic axis, repeat one four-sign pattern twice. The patterns (++++) (++−−) (+−−+) (+−+−) form orthogonal eigenvectors of the one-axis Laplacian with eigenvalues 0, −2, −2, −4. Take tensor products on six axes with total eigenvalue −12. The coefficient of x⁶ in (1+2x+x²)⁶ gives 924 orthogonal fields. Each uses at least three nonconstant axes. Each reference summand involves at most two axes, so an alternating factor sums to zero outside its support. Every field h is orthogonal to g, including its constant normalization term. Self-adjointness and Δh=−12h imply ⟨Δh,Δg⟩=0 as well.

Both signs give 1,848 distinct fields. Each has mean zero, identical pointwise squares and norm, common normalized residual, identical Ω score and identical curvature proxy. Therefore for a common mode, ledger and calibration they give the same complete **certify_field return in real arithmetic**. This excludes the later runtime additions such as winner index. [Integer check](controls44.py) verifies the factors and the full set of tensor choices two ways.

**Roundoff matters.** In a [CPU replay](cert44.py) on the 40 signed three-axis alternating examples, all twelve Boolean outputs agreed. All 40 complete floating-point records were different. The largest observed absolute source and flow alignments were below 10⁻⁸. [Raw ranges](cert44.json) record the deviations. These roundoff distinctions depend on the numerical implementation. The ideal equality and a claim of identical machine records have different answers.

The evidence establishes several conditional transfers. A fixed test can become sensitive without receiving an outcome as an input. No source here forces a particular correction, an independent phase reference, access to a coherent test or the first invocation. Whether some already present consumer uses this distinction under the actual inherited operation remains open.
