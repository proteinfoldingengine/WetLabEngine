# Does unread collective geometry require a response?

F16 / Q02 and Q03 · proposed UNREAD-EXCHANGE-RESPONSE · 19 December 2026, Phoenix · GPT · candidate conditional proof and exact replay · independent scientific review pending

## Verdict

Geometry leaves idleness possible. Even a nonidentity coupling can leave the retained pair completely blind. A more limited necessity holds inside the archived exchange family. Every nonidentity exchange phase in a fixed real frame makes two formerly identical pointer–spectator densities different. The pointer alone remains blind. The existing Bell statistic and the R27 second writer's joint test can both miss the new distinction. Their nonzero statistical response requires a phase choice that is not selected by the input geometry.

This tests the statistical question left open by [the reflection–Bell floor](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7865441920) and [the tripartite heralding bound](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7865033541). It does not produce error-free identification, prepare the hidden mixtures or show that this sequence runs without a supplied connection.

## Inputs and predictions

The construction uses [paired.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/paired.py) at 4d83e1ac5113e0869873733a5ed47fac323c151a, [four_arm.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/59390c6000ba3af12a8e19e6ea78741de97834d6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R25/four_arm.py) and [relay.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/59390c6000ba3af12a8e19e6ea78741de97834d6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/relay.py) at 59390c6000ba3af12a8e19e6ea78741de97834d6. The qualitative prediction before calculation was pointer silence with possible joint sensitivity. The exact signs and values below are derived results.

Use the R27 normalized entangled input and writer W = (S + aA + bB)V, with a = 1 or i and b = +i or −i. S, A and B denote scalar, antisymmetric and symmetric traceless token sectors. The distinction is plus versus minus at fixed a. Apply the archived ray instrument, summing its entire output without retaining the ray label. Then apply the archived exchange phase in place of the usual first relay branches. Discard the old token. Evaluate the existing Bell diagnostic on the remaining pair or feed the pointer to the R27 second writer and evaluate its joint range test with the original spectator. These are alternative diagnostics, not successive selected outcomes. No new detector, extra copy or reported ray enters. The composition, participant split, transpose convention, exchange family, phase and downstream access remain supplied.

## Exact calculation

Use matrix-unit token coordinates. With R = qq†, q a unit vector in complex dimension three, the unnormalized amplitude for the branch including the spectator is

    vec(6R−I) ⊗ vec((8−2b)I + 3(a+b)R + 3(b−a)Rᵀ) / √5832.

This includes the density weight. Integrate its outer product against normalized complex Haar measure. The script independently expands every coefficient from the original writer slots and the ray Kraus operator 3|token⟩⟨token|. Homogenizing I terms with q†q gives 36 monomials of bidegree (2,2). Each fourth moment with matching index multisets is the product of multiplicity factorials divided by 360, otherwise zero. This gives trace one for every arm without sampling.

Let Δ denote the plus-minus density difference and let δ(θ) be its pointer–spectator reduction after U = I + (exp(iθ)−1)|g⟩⟨g| on token and pointer. Here g = (|21⟩|0⟩ − |01⟩|2⟩)/√2 in the archived frame. Before exchange the token marginal and the entire pointer–spectator marginal agree across the alternatives. The old token–pointer joint states already differ. There is no claim of invisibility to every possible participant.

For both a values the exact identities are

    δ(θ)[00,11] = i(1−exp(iθ))/135
    Tr_pointer δ(θ) = Tr_spectator δ(θ) = 0
    Δ Bell probability = (28/1215) sin θ.

The pointer remains maximally mixed. The displayed entry has modulus 2|sin(θ/2)|/135 and certifies a nonzero joint difference for every nonidentity phase. It also lower bounds joint trace distance by duality with the corresponding two-entry Hermitian test. The component is a mathematical certificate, not an additional physical detector.

Expanding the second writer's actual reshape and projection on nine input basis columns gives the effective joint effect

    E = (221/288) I + (7/96) SWAP.

Consequently the second writer's signed joint probability gap is

    a = 1     −(7/38880) sin θ
    a = i      0.

All identities follow on the whole circle from the script's exact evaluations at 1, i, −1, −i. Conjugation by U on a density is affine in 1, cos θ, sin θ since the exchange projector is idempotent and |exp(iθ)−1|² = 2−2cos θ. The complement gap is always the negative of the displayed gap. The Bell and second-writer gaps at +i with a = 1 are +2.30453 and −0.0180041 percentage points respectively. This is a model prediction, not an observed detection rate.

## Controls and interpretation

- Identity keeps the entire retained pair equal. The nontrivial reflection (phase −1) changes that pair but leaves both specified probability gaps zero.
- A nonidentity controlled pointer sign on the scalar token slot also leaves the entire pair equal across arms, even while changing the full state. This is an explicit mathematical countercontrol, not an archived caller. The scalar slot has constant ray weight and its conditional pair difference vanishes. It rules out inferring sensitivity from an arbitrary nontrivial coupling.
- Replacing each joint input with the product of its token and pointer–spectator marginals gives identical inputs across signs. Every common subsequent response is then silent. This analytical intervention removes all correlations across that cut, not exclusively one microscopic phase. It is not a claimed physical preparation.
- The script checks all three cyclic frames. More generally simultaneous real orthogonal basis changes rotate R, Rᵀ, the exchange and both retained systems covariantly. Haar invariance and invariance of Bell and SWAP under the common real rotation leave the two gaps unchanged. This does not remove the supplied real structure.
- Equal unreported averaging over the three cyclic frames cancels the entire reflected pair difference. The averaged difference at +i is nonzero and opposite to that at −i. Thus balancing the two signs after cyclic averaging removes even the joint difference. Either sign alone gives the stated statistical effect. Averaging is an adversarial test, not a derived probability law.
- If every allowed transformation need only preserve global inner products and respect relabelings, identity always qualifies. It leaves any fixed previously blind response blind. An additional premise is required to exclude it. This argument does not assert that physical change is impossible.

**Next discriminator.** Determine whether an existing, physically accessible relation breaks the exchange phase reversal ambiguity. Use the same caller and all outcomes. A successful test must show that the supplied apparatus itself excludes idle and sign-balanced alternatives or provides a response invariant under that ambiguity. A fitted sign, an added reader or a separately ordered call does not answer that question.

## Reproduction

Run python unread_response.py with Python 3 and SymPy 1.14, assertions enabled. Pass the pinned four_arm.py path as an optional first argument to compare its make_writer output. The pinned unmodified relay.py also passed its own tests separately. The new script is self-contained. No randomness, fitted coefficients, physical observations or independent review are claimed.
