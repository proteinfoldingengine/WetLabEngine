# Can one quantum structure force an information order?

F16/Q02-R28-INTERNAL-INFORMATION-ORDER · RAOP 1.2 · 27 December 2026 Phoenix · proposed §5.10.7 companion to [195]

Parent 03b4776f172057e0e50c0392608ae087f6326929, working manuscript blob ccae3250e946def45137d0bddeb11fd169b030aa. Reuse §5.10.6. Compare the seven nonempty restrictions of the same pair σ=R/2, ρ=(I−R)/6 on three factorized qubits. R runs over rank-two orthogonal projectors. The factorization and binary distinction are inputs. No selected receiver, history, physical channel, readout or time. The order is a definition to test, not a dynamical assumption.

Analytical leads and exact example candidates were identified before running the programs. Compare every nonnegative relative weight by trace norm, equivalently compare sorted prefix sums after lifting marginal spectra to common dimension. Test exact postprocessing of both alternatives. A spin-flip purity bound suggests at least one genuine pair and three strict levels, except a Bell pair with a mixed spectator. In the earlier fixed-AB interior family expect three to five totally ordered levels modulo ties. Check an example with amplitudes (3,2,1) and its bit flip giving incomparable reductions, and a tie at equal weights hiding a strict comparison. Test stationary identity, global refactorization, and what fails with different rank. No ordering of histories presumed.

Computational checks planned before execution

- Exact symbolic arithmetic on constructed projectors, the two-level exception, a sharp three-level control, incomparable and equal-distance examples, fixed-AB silent and polarized examples, and wrong-rank control. Check actual reductions and sorted spectra. Preserve any failed first run and disclose corrections.
- Independent numerical construction with seed 2026122707. Use at least 200 random rank-two subspaces on three qubits and at least 100 in the prior fixed-AB family, including complex basis rotations. Compare prefix sums against trace-norm tests at all breakpoints, tensor projections, purity and ordering with absolute tolerance 10⁻⁹. Samples check formulas, not universality.
- Freeze verifier sources before execution, repeat twice and compare fresh repository retrieval. Seek independent Grok review on PR #284. No numbered closure or adoption. Distinct from Observer66 and geometry [351].
