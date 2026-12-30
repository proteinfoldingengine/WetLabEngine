# Batch 53 · Can one face distinguish two response laws?

[Sources and immutable identities](sources.json) · [Screening](status.json) · [Fresh calculation](check.py) · [Expected output](check.txt)

See the [independent review](GROK_REVIEW.md) for the final scope. Five previously unmatched documents enter screening. Six already indexed texts provide context only. Rows 3259 and 3260 describe the same audit and provide one line of mathematical evidence.

## Did the archive use the full work matrix?

Yes, with a qualification. The v15.41 [input adapter](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.41-formal-connection-curvature-source-correspondence/response_inputs.py) carries all entries. The [operational construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.41-formal-connection-curvature-source-correspondence/operational_complex.py) checks radial minima, finds opposite neighbors by maximum work within each star, and tests work preservation by candidate symmetries. v15.43 [projection](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.43-certified-response-geometry/projection.py) retains exact work entries and [carrier construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.43-certified-response-geometry/carriers.py) checks the minimum pairs. These uses differ from solving the inverse problem by double centering. A changed raw matrix is detectable by direct comparison or a fixed byte receipt.

For the Batch 52 perturbation on odd sides at least five, every radial minimum stays fixed. Any two distinct neighbors of one vertex are non-neighbors of each other. All six comparisons therefore gain the same 1/1024, retaining the two opposite pairs. A graph automorphism preserves adjacency and hence preserves this additive correction. Within graph automorphisms the full-work symmetry test accepts exactly the same maps. This argument concerns these predicates only. It does not claim a modified input would pass provenance checks.

## Historical sequence

The corrected v15.41 experiment stopped at a protocol defect. Its earlier zero-curvature calculation does not adjudicate the repaired protocol. v15.42 checked manufactured controls. v15.43 found nonflat responses for all five families. In v15.44 the identity terms of the four edge variations telescope, leaving a signed rotational coefficient. Row 3254 derives the complete linear map on the four archived carriers. Row 3256 records the prior exposure of sides 6 and 8 and the limited scope of Task 3. These even sides are mathematical controls. The [original visualization guide](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.45-curvature-factorization-spectral-boundary/VISUALIZATION.md) distinguishes display amplitude from physical interpretation.

Row 3258 gives C = (I+X)(I+Y)D/8 on periodic squares, with X and Y forward shifts, A = X+Xᵀ+Y+Yᵀ and D = 4I−A. A constant always vanishes. The other zero modes require either shift eigenvalue to equal −1, impossible on odd sides. Even sides have two lines of L modes with one intersection, giving 2L−1 centered invisible directions. On odd sides a complete signed output determines the centered input. Therefore the 592 nonproportional outputs in rows 3259 and 3260 follow from the nonproportional centered inputs. The normalized squared profiles require separate analysis. The condition numbers near 2.618 and 5.049 describe two sizes only.

## New comparison constructed during recovery

Use a unit centered source at the origin and the positive orientation of row 3258. Let G invert D on centered fields and T = G + (I+A)/2048 there. For side L at least five, the face based at the source reads (1−4/L²)/8 under G. Its change under T is the sum over the four corners of D(I+A) applied to a point source, divided by 16384. Constant offsets vanish. Since D(I+A) = 4I+3A−A², the four values are 0, 3, 3 and −2. Thus the signed coefficient increases by **1/4096**. Orientation reversal reverses the sign. Both original values are positive in the chosen orientation, so their squares differ too.

One calibrated face separates these two specified alternatives. It does not reconstruct an unrestricted law. Even a full signed output can miss other changes on even periods. Set z(x,y) = (−1)^x. Then G + zzᵀ/L² has the same curvature map as G because Cz = 0, while work between opposite parities increases by 4/L². This is an algebraic ambiguity without any assertion that the altered law passes the original metric or balance requirements.

Run `python check.py` with SymPy and assertions enabled. The script rebuilds the five families from the v15.40 formulas, two scales and all source positions on 5 and 7. It checks ranks on 5 through 8, the signed one-face contrast, work recovery and the alternating control. This is a fresh formula calculation, not a rerun of the archived certification suites. No empirical curvature or physical selection principle follows.

## Review request

Challenge the star and symmetry argument, the coefficient and orientation, the even-size exception and the evidence count. Report direct support separately for 3254, 3256, 3258, 3259 and 3260. Separate fresh calculations from reruns. Do not infer historical testing of the new comparison.

## Direct check of the archived construction

Place [operational_complex.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.41-formal-connection-curvature-source-correspondence/operational_complex.py) and exact_algebra.py from that directory beside [compare_complex.py](compare_complex.py). Run `python compare_complex.py` with SymPy. Every returned field except the raw work matrix agrees in the paired constructions, including 25 cycles and 200 metric automorphisms at side 5 and 49 cycles and 392 metric automorphisms at side 7. This exercises the original constructor only. The protocol erratum remains in force.
