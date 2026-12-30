# Verification and scope

F16/Q02-R28-STATIONARY-UNALIGNED-MATCHING · RAOP v1.2 · draft conditional result

[Prospective computational scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/24d3780fb8e7e1ae09d36f632659fed9f44dddbc) · [Working evidence parent](https://github.com/proteinfoldingengine/WetLabEngine/blob/e59528e7ec106cf155712c65f99b078adf8445ca/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [#284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284)

The derivation was exploratory before the executable plan was committed. Run `python verify.py` with Python 3.12.16 and SymPy 1.14.0, assertions enabled. Compare stdout to REPLAY.txt. No external packages beyond SymPy, random numbers, files or numerical tolerances are used.

The matrix identity is tested on the actual four density matrices. The recovery calculation solves two separate affine linear systems in unrelated rational orthogonal coordinates. It uses no common axis and no given ordering. For each of three unequal strengths, 576 pairs of input permutations are tested against all 24 candidate matches. The returned pairing must equal the actual permutation of labels. The integer proof is checked separately against all 23 wrong vector sums. At balance all first-side descriptions coincide. A regular tetrahedron is an independent control for loss of discrimination when weights repeat. No failure occurred in the finite checks.

The shared center constraint is derived from the original four inputs. It is weaker than retaining the whole tuple, yet it couples different inputs. It is absent when testing individual pairs in isolation. Neither loss of full rank nor a repeated coefficient implies a physical event. The result uses a known identity state in each matrix algebra and a common source tuple, without claiming that the weights are physical frequencies. No physical pairing over time was inferred.

The nested scientific instructions were consulted. The routing lookup was unavailable, so the current #284 thread is used. No checkout, Actions closure, adoption or review claim is made by the draft.
