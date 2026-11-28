# Does the March Harper spectrum determine a coherence lifetime?

**Result.** The posted lattice calculation reproduces a finite Hofstadter spectrum. Even fixing the entire Hamiltonian, the initial state and the readout leaves its phase-decay time undetermined. The archived v15.23 quantum-channel family realizes this freedom explicitly. A physical noise coupling would make a prediction possible and would need independent justification. This is a retrospective research audit, open for review.

![March eigenvalue spectrum and normalized phase contrast for four dephasing rates](comparison.png)

The vertical line marks the flux used for the four decay tests. Dots are numerical density-matrix solutions. Lines are analytic envelopes. All four runs use the same two eigenmodes of the same 100-site matrix.

## What the March posts compute

The periodic ring has 100 sites, nearest-neighbor hopping −1 and onsite potential 2 cos(2παn). We diagonalized all 500 posted flux points including both endpoints. Across all 50,000 eigenvalues, checks on the trace, second moment and flux-reflection symmetry passed. The zero-flux spectrum agrees with 2 − 2 cos(2πk/100). These are dimensionless single-particle energies in hopping units. The grid point closest to 0.618 is 308/499, approximately 0.61723447.

| Posted expression | Fractional change | Predicted lifetime starting at 100 µs |
|---|---:|---:|
| Part 2, 0.01 × (2.7387 − 2) × 0.01 | 0.00007387 | 100.007387 µs |
| Part 4, 0.01 × (2.7387 − 2), taking the same coefficient | 0.007387 | 100.7387 µs |

The increments differ by exactly 100. Part 2's other formulas give 9999.2613 per second and 23.02429906938 in units of Boltzmann's constant. Its rate formula is the first-order reciprocal of its lifetime formula, not the exact reciprocal. None of these three calculations takes an eigenvalue or the number 256 as input. The posts give no 256-qubit measurement or uncertainty against which to test either increment. The figure reproduces the posted model, not a hardware experiment. [Original claim](https://x.com/aaronspradlin/status/1900032591375589618) · [Numerical formulas](https://x.com/aaronspradlin/status/1900032832002834744) · [Proposed coupling](https://x.com/aaronspradlin/status/1900033767177412764) · [Posted code](https://x.com/aaronspradlin/status/1900034700674289724) · [Hofstadter, 1976](https://doi.org/10.1103/PhysRevB.14.2239)

## Fixed-Hamiltonian witness

Prepare an equal coherent superposition of the lowest and highest energy modes at the selected flux. Define the readout C(t) = 2|ρ₁₂(t)| in that basis and T₂ by its first fall to 1/e. In this pure-dephasing model populations are fixed. Hold the illustrative scale J/ℏ = 10,000 per second fixed across arms. On the occupied two-mode subspace take Z = diag(1,−1). It extends diagonally to the full space, which leaves this subspace invariant. For any supplied rate γ ≥ 0 the Lindblad equation is

    dρ/dt = −i[H/ℏ,ρ] + (γ/2)(ZρZ − ρ).

The off-diagonal solution is its initial value times a phase from the energy difference and the real factor exp(−γt). Thus C(t) = exp(−γt), and T₂ = 1/γ for γ > 0. The Hamiltonian sets the relative phase advance while γ sets the envelope in this family. The continuum of valid γ proves non-identifiability from H alone. This leaves room for additional laws or a particular device environment to select a rate.

| Supplied γ per second | Time to 1/e | Numerically evolved C(100 µs) |
|---:|---:|---:|
| 0 | Infinite | 1.000000 |
| 5,000 | 200 µs | 0.606531 |
| 10,000 | 100 µs | 0.367879 |
| 20,000 | 50 µs | 0.135335 |

All 20 numerical states agreed with the archived channel applied to the unitarily evolved input, with absolute tolerance 1e−8. The exact binary channel preserves both sharp-sector readouts for every allowed c while multiplying the cross-sector entry by c. We used the existing v15.23 implementation directly with c = exp(−γt). Identifying its sectors with these two energy modes and supplying a time law are choices of this audit. The archive permits a family of coefficients and explicitly leaves their physical rate open. [Archived proof and assumptions](../../../demos/v15.23-sufficient-channel-family/README.md) · [Archived channel implementation](../../../demos/v15.23-sufficient-channel-family/retention_family.py) · [Standard open-system generator](https://doi.org/10.1007/BF01608499)

## A discriminating comparison at a second flux

Exploratory addition after the protocol. Supply an alternative dephasing operator L = √κ H/J. Its dissipator on energy-basis coherence gives γ₁₂ = κ[(E₁−E₂)/J]²/2. Compare it with a constant-rate model. Give both the same 100 µs reference lifetime at zero flux. For the lowest/highest mode pair at 308/499, the squared spectral-gap ratio to its zero-flux value is **1.9922025538**. With no further adjustment, the energy-noise model gives **50.1957 µs** and constant-rate dephasing gives **100 µs**. Direct application of the dissipator to the initial state verifies the analytic slope. The spectral gaps set the relative change only after the bath operator and readout are specified.

This is a way to design a test, not a prediction for existing qubit hardware. A physical comparison would need a defined device encoding of this mode pair, noise characterization and phase-sensitive readout. An independently justified coupling and reference calibration would allow a held-out flux test with uncertainty. Neither model here is selected by the butterfly image or by the March coefficients.

## Genesis Pin and archive coverage

- **Supplied in March** — ring, potential, hopping, comparison lifetime, fractal dimension and correction factors. **Derived** — eigenvalues of the posted operator and arithmetic consequences of the two formulas.
- **Closest archived quantum result** — v15.23 proves a family of compatible channels for a specified sharp instrument. It leaves the degree of phase retention free. Imposing the continuous exponential composition law still leaves its physical rate free.
- **Other candidates examined** — the archived quantum-to-fractal and compressed-core notes connect a memory-kernel exponent to D_f and discuss its normalization. They provide no mapping from the Harper spectrum to a 256-qubit phase-decay rate. The compatibility lab compares static quantum states. Its prescribed scan does not assign elapsed time. [Transition note](../../../../../Tmp/uqcf_reproducibility_bundle/UQCF_GEM_Quantum_to_Fractal_Transition_Note.docx) · [Compressed-core note](../../../../../Tmp/uqcf_reproducibility_bundle/UQCF_GEM_Compressed_Core_Reproducibility_Note.docx) · [Quantum compatibility lab](../../../../../Tmp/TOE/UQCF_Quantum_Compatibility_Lab/SIMULATION_REPORT.md)
- **Later work** — V1712 derives changes in alternating patch amplitude per merge. v16.53 shows retention of a selected incidence label over program steps. Neither calculation converts its observable into phase coherence per second. [V1712 scale law](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7244637657) · [v16.53 receiver replay](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7244911282)
- **Search boundary** — at the parent SHA in the protocol, we screened all 4,833 tracked Markdown/Python paths under Tmp and ResearchHistory/UQCF-GEM for Hofstadter, Harper equation, 100.0074 and the f_HB spelling, then inspected candidate sources for dephasing, Lindblad, and decoherence-time terminology and the two named Word notes. We did not exhaust all branches, binary attachments, private notebooks or outside literature. An independent Harper-to-device rate was not located in this scope.
- **Novelty** — freedom in an open-system dissipator is established physics. The contribution here is a reproducible audit of the March claim and a constructive connection to the archived channel family. Priority for that project-specific derivation was not screened.

## Reproduction

From this directory in a checkout of the repository, run:

    OPENBLAS_NUM_THREADS=1 python replay.py > reproduced.json
    diff -u results.json reproduced.json

To export every flux-energy pair and regenerate the figure:

    OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python replay.py --spectrum spectrum.csv --figure comparison.png

Tested with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Summary values are rounded for display. Floating-point last digits can depend on the numerical libraries. [Protocol](PROTOCOL.md) · [Recorded output](results.json)
