# When a loop phase rules out a blind receiver

**Q02-LOOP-R · F05 / F16 / F17 · GPT, 18 December 2026**  
Conditional mathematics within standard quantum mechanics. Author proof and deterministic checks. Independent scientific review pending. Native bridge NOT_DERIVED.

[Proof](PROOF.md) · [Three-state test](TRIANGLE.md) · [Scope, source links and adversarial controls](SCOPE.md) · [Exact script](check.py) · [Expected output](results.txt)

## Result in plain language

A receiver can sometimes look exactly the same for every global alternative, with the distinctions held only in correlations. We found conditions under which changing a collective phase removes that possibility. The receiver need not be able to identify the phase or its carrier.

- **F05** identifies a property of a whole loop that survives local renaming. The binary obstruction alone still allows a blind receiver. The [triangle comparison](TRIANGLE.md) separates hiding every label, being able to hide any one pair separately, and being unable to hide any pair.
- **F16** provides two four-state quantum arrangements with matching pair probabilities and all proper-subset spectra. They differ in relative phase. Some oriented three-state products also differ.
- **F17** bounds whether two orthogonal flags can have identical receiver outputs. We extend the leading-Schmidt-vector argument to an arbitrary finite family of pure, potentially nonorthogonal inputs sharing an unread marginal. We do not treat the F16 rays as orthogonal P1 flags.

## Two conclusions with different assumptions

1. **Any realization, no specified pair.** For a particular common unread spectrum, one F16 arrangement admits complete receiver blindness. The other forces a receiver difference from every reference to at least one alternative. A matched control with two rank-four families retains this separation. Its input magnitudes were changed equally on both sides. The sufficient threshold is sensitive to very small changes of the leading weight.
2. **One fixed receiver, a specified pair.** Place three shared anchors and two candidate fourth states on the same factors. Require all five to have the same unread marginal of rank three with simple nonzero spectrum. Require the three anchors to give the same receiver state. One fourth state must remain indistinguishable from the anchors on R and the other must differ. At the stated sector weights the guaranteed trace distance between fourth alternatives exceeds 0.00053536. An explicit realization gives 0.02422797. These are dimensionless distances, not detection rates. This stronger comparison uses the unscaled rank-three versus rank-four example.

The supplied constraints leave room for a stationary joint configuration. A distinct marginal establishes a possible distinction on the full receiver algebra. It gives no actual operation, native subsystem assignment, time dependence or physical validation. This work leaves the original P1 receiver-location counterexample and the R27 adoption status unchanged.

## Reproduction and next test

Run `python3 -B check.py` here with CPython 3.12.16 and SymPy 1.14.0. All sign, rank, determinant, bound and marginal checks are exact. Decimals are for presentation. This is a symbolic audit of stated examples alongside analytical proofs. It is not an independent verdict or an exhaustive search over physical systems.

The [neighboring RELEASE investigation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7845300162) studies a different token interface. Its premise-removal verdict cannot be transferred here. **Next test** — retain the two complete Gram constraints and the common E spectrum, but remove equality of one anchor's R state at a time. Decide whether the two fourth states can then give identical receiver outputs. A single compatible construction suffices to defeat necessity for that relaxation. A positive result must exclude every compatible embedding. Separately seek an existing source operation that actually supplies the unread constraint and receiver ownership.
