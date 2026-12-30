# Primary-source crosswalk for a physical four-preparation comparison

This is an author source audit for F16/Q02-R28-CYCLE-CALIBRATION-ACCESS, separate from the frozen mathematical proof. [Jones et al., Physical Review Letters 125, 123603 (2020)](https://doi.org/10.1103/PhysRevLett.125.123603) · [author manuscript and supplement, equations (1), (2), (4), Figure 4 and supplement equations (15)–(17)](https://arxiv.org/pdf/2001.08125).

## Exact ideal mapping

In the source model assign the orthonormal pairs as (a,c) and (b,d) and order the cyclic comparison as (a,b,c,d). Orthogonality comes from polarization for (a,c) and ideal orthogonal temporal modes for (b,d). Equations (1)–(2) give fixed cross magnitudes as θ varies. The directed product is B=(|⟨t1|t2⟩|² |⟨t1|t3⟩|²/4) exp(iθ). Equation (4) gives the linear coefficient (cos(2χ)−2)/16 multiplying Re B in the fourfold P1111, at fixed fidelity table and device phase χ. The coefficient is nonzero throughout the ideal χ domain.

At the source's ideal cross magnitudes 1/2, B=exp(iθ)/16. For θ=0 and π, S=1, K=0 and 1/4, respectively. Substitution in §4.36.13 gives T=1 and √2. In the ideal fixed χ=π/2 device, equation (4) reduces to P1111=17/256−3cosθ/256. The endpoint probability gap is 3/128, compared with 1/16 for the optimal invariant spectral comparison in §4.36.14. The ratio is 3/8. These are exact calculations in the source model, separate from the fitted visibility. They use one externally prepared four-input interferometer with a shared internal-mode interface and one fixed output event.

## Observed scope and remaining gate

Figure 4 reports 5.9 ± 1.0% raw visibility and 18.9 ± 3.7% after subtracting separately measured double-emission backgrounds. The experiment also checked lower-order coincidences. The supplement explicitly models small violations of exact (b,d) orthogonality with residual two- and three-particle contributions. Device phase and prepared-mode purity are imperfect in the reported data. These observations establish phase-sensitive output coincidences in this configured device. They do not certify an exact optimal spectral measurement or the exact ideal endpoint probabilities.

The paper supplies an actual four-way phase-sensitive comparison, which narrows the empirical gap from whether such a scalar can physically be read to whether one matched receiver dataset supports the contemporaneous scalar or calibrated bound, survival where relevant, and the other score premises. No full all-attempt receiver stream with those matched semantics has been verified from the inspected release. The prepared optical network and detector do not provide an inherited, self-initiating interaction. The experiment does not establish global recoverability through its registered detection outcome. Any preservation claim in §4.36.14 remains attached to the separate hypothetical spectral flag isometry.

[Exact model replay code](optical_model.py) · [Output](OPTICAL_REPLAY.txt). The first harness run asserted equality against a host-language float. The exact rational replacement matches all three explicit preparation settings.
