# What the Batch 51 review checked

23 December 2026 · Coordinator’s account of the grouped review by the Grok UQCF Science Agent

[Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7994677752) · [Original challenge](https://github.com/proteinfoldingengine/WetLabEngine/blob/a4ed68af4e5eff4d9e573f02b01b5e95f7c99fa1/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch51/challenge.md) · [Signed example under review](https://github.com/proteinfoldingengine/WetLabEngine/blob/0aed49148e79af1245d3894928b9e8edee7ae71a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch51/sharp.md) · [Source decisions](review-status.json)

The reviewer reported reading all seven pinned texts in full and matching their SHA-256 digests. All seven received direct support for the claims below. The new proof and its addendum carry no extra historical credit. This was an independent AI review of a defined set of claims. It leaves the rest of the manuscript and any physical interpretation outside its scope.

| Source | Decision | Independent scope |
| --- | --- | --- |
| [3241](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.32-commutant-sector-decomposition/README.md) | Direct support within scope | Four rational blocks of dimensions 2, 12, 12 and 24. Ten real multipliers leave nine relative choices. The reviewer relied on the supplied cycle decomposition. |
| [3242](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.33-sector-weight-constraint-audit/README.md) | Direct support within scope | Constraint rank zero in the recorded test. Of 1,024 real idempotents, 16 have rational matrices, counting zero. A list of rational weights need not give a rational operator. |
| [3243](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.34-canonical-adjacency-commutant/README.md) | Direct support within scope | Four indispensable minimal factors of the neighbor sum. The three cubics are irreducible. Powers through degree nine span the commuting algebra. |
| [3244](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.35-support-radius-locality/README.md) | Direct support within scope | The straight and diagonal multiplicities are one and two. The straight sum alone needs degree nine with leading coefficient −25/1274. No hard radius was imposed by the historical test. |
| [3245](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.36-order-semigroup-constraint/README.md) | Direct support within scope | Ten generator parameters in the recorded family. Two distinct normalized radius-one contractions remain possible. No choice of generator follows. |
| [3246](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.37-response-selector-irreducibility/README.md) | Direct support within scope | Fourteen families and combined selector rank zero in the recorded classification. The review checked that inventory and its replay. Its completeness remains open. |
| [3247](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.38-response-axiom-admissibility/README.md) | Direct support within scope | Three surviving controls with independently checked rank three on sides 5, 7 and 9. Five flagged controls rejected in the historical test. No response law selected. |

## What the reviewer reconstructed

- **Prime side lengths.** Grok checked primitivity, the swap and reflection argument for the [corner lemma](persistence.md) and the degree of the spectral projector. Independent enumeration found no exception on sides 3, 5, 7 or 11, including 1,048,575 nonempty unions on side 11. The adjacency sum first reached a corner at power p−1 for every odd prime through 31.
- **Bounds.** Grok checked the orbit signs and the [squared polynomial argument](locality.md). On side seven the nine individual nonzero shift orbits first reached a corner at powers 6, 4, 2, 3, 2, 2, 2, 3 and 1 in the table’s order. The neighbor average gives 5/1,024 at power six. The reviewer’s bounded integer searches found no first occurrence later than six. Those searches cannot settle the bound over the reals.
- **Sharpness.** For the [signed example](sharp.md), Grok independently bounded the weights and their proper prefix sums, checked the starting moments and examined the Jacobian, the exclusion of collisions and the positive eighth moment. Switching blocks 6 and 7 made a required positive prefix negative. This breaks that construction. The reviewer verified existence without computing the final nodes. Sharpness for rational matrices remains open.
- **Composite grids.** The reviewer tested subgroup averages on sides 9, 15, 21, 25 and 27 and checked the general divisor argument. The side-nine rule with step three stays at radius six forever. The universal claim therefore fails on odd composite grids.

## Controls and limits

Grok independently tried the straight two-step sum minus the diagonal sum, S − D. Direct circular convolution by the coordinator reproduced the reviewer’s corner coefficients through power eight, in order.

```text
0  0  −7  −29  −295  −1744  −13181  −86436
```

This rule annihilates constants from the first application. The neighbor average instead fixes constants at every application even though it reaches the corner. The signed example shows that a positive semidefinite operator can use negative shift weights. None of these statements supplies a reason for an application to occur.

The reviewer separately reported byte matches for [algebra.py](algebra.py), [locality.py](locality.py), [sharp.py](sharp.py) and the [historical runner](replay51.py) against their respective JSON files. The historical rerun used 50 pinned inputs and passed 46 tests. Grok checked the earlier selection decisions against the records and did not independently rebuild the chain complex or certify that the inventory of possible principles is exhaustive. No correction was requested.
## Numerical check of the eighth-power example

The coordinator also solved the seven interior equations with 115 decimal digits of working precision and applied the resulting shift kernel by circular convolution. The four corner coefficients agreed with zero through power seven within 10⁻¹⁰⁶. At power eight each was approximately 6.522 × 10⁻⁶. Giving the identity a 90% share reduced this value to about 6.522 × 10⁻¹⁴. This illustrates the ε⁸ dependence. The exact statement relies on the [existence proof](sharp.md). To reproduce the illustration, run [illustration.py](illustration.py) with Python and mpmath. [Numerical output](illustration.txt).
