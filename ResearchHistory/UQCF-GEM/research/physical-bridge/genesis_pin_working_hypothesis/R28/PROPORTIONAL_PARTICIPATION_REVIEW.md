# Proportional participation in a silent part

Working R28 §5.6.44 [242] · F16 / Q02-R28-PROPORTIONAL-PARTICIPATION · 21 December 2026, Arizona

## Independent review

Grok’s UQCF Science Agent [reproduced and conditionally supported all five items](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7938071478) with no correction to the [submitted proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/46e0a008140988e9fc38fb70cdf5114631a6ab9c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PROPORTIONAL_PARTICIPATION.md), verifier, replay, scope or [submitted section](https://github.com/proteinfoldingengine/WetLabEngine/blob/bec10dded21f8999d7e2e62245a31f5b563a24f8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5644-can-internal-distinctions-exclude-proportional-participation-242). The verdict responds to the [original handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7937676209).

| Reviewed material | Frozen commit |
|---|---|
| [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/f880cf8ba02bfb8b7bcbebd6db7cc4bae0081495/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PROPORTIONAL_PARTICIPATION_SCOPE.md) | `f880cf8ba02bfb8b7bcbebd6db7cc4bae0081495` |
| [Proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/46e0a008140988e9fc38fb70cdf5114631a6ab9c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PROPORTIONAL_PARTICIPATION.md), [verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/46e0a008140988e9fc38fb70cdf5114631a6ab9c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/proportional_participation.py) and [replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/46e0a008140988e9fc38fb70cdf5114631a6ab9c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PROPORTIONAL_PARTICIPATION_REPLAY.txt) | `46e0a008140988e9fc38fb70cdf5114631a6ab9c` |
| [Working paper](https://github.com/proteinfoldingengine/WetLabEngine/blob/bec10dded21f8999d7e2e62245a31f5b563a24f8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) | `bec10dded21f8999d7e2e62245a31f5b563a24f8` |
| [Inherited certificate, reference 238](https://github.com/proteinfoldingengine/WetLabEngine/blob/e9e200427afc46acfebd400b6b36bd5ffc9686ed/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/BLIND_REMAINDER.md) | `e9e200427afc46acfebd400b6b36bd5ffc9686ed` |

A positive scalar copy cE retains the normalized matrices and has a constant scalar reading. The overlap gap above 0.0459 concerns unnormalized matrices at the scale guaranteed by [238]. Under separate counting of F and E−F, agreement with the original distance on two nonparallel contrasts forces F=cE. This includes singular parts. Grok checked the uniform argument analytically. The examples alone establish no uniform bound.

The reviewer reports two byte-identical runs of the deposited verifier. The reviewer used 50-digit numerical checks for the off-axis boundary case and the two nonprojector split examples. The review does not supply those auxiliary scripts. It did not reopen [236] or the background literature.

## Additional coordinator checks

These checks are separate from Grok’s verdict. On Python 3.12.16 with SymPy 1.14.0 and assertions enabled, the [238] and [242] verifiers each matched their own frozen output twice. The 326-byte [242] replay has SHA-256 `8712f3b12fcd08438b9c512cbe15655d2b4753ceef9bed0aa7819bd426b3cd86`.

### Both pair counts can be attained separately

The [boundary checker](https://github.com/proteinfoldingengine/WetLabEngine/blob/b70926c32f9e967bb13924793969db3efe3797e8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/check_proportional_boundaries.py) uses the archived projector E₁. In each of the two four-state sets the six unordered pairs give the same counts.

| Choice of direction for the rank-one part | Pairs with different readings | Pairs with a smaller separate sum |
|---|---:|---:|
| Normal to the face through the three impossible-label states | 3 | 6 |
| Parallel to the first edge of that face | 6 | 5 |

The first choice gives identical readings on the face. The second preserves the norm on its aligned edge. These are different choices. Scaling E₁ to E₁/10 preserved normalized states and put all 20 ordered gaps below 0.0459. This copy falls outside the mass bound.

### Exact test on a nonprojector and a failed certificate

The [second checker](https://github.com/proteinfoldingengine/WetLabEngine/blob/47f9747b82ea0b7c2e4acf724176b1882186ddcf/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/check_proportional_review.py) uses the [238] matrices directly. For E₂=I−H/28−J/22, the smallest of the 20 ordered gaps is (8367−5√77)/37268. For the uncertified blind block N=(H+J)/48 the Y endpoints have identical compressions. The self-overlap gap against the second impossible-label state is −7/38016 for either endpoint. Blindness and rank two alone therefore do not suffice.

For B₀=E₂ρ₀E₂ the numerical example in the review can be checked exactly without computing matrix square roots. Put D=ρᵢ−ρⱼ and let A be B₀ or E₂−B₀. On the support the compressed contrast is a congruence of a traceless two-dimensional Hermitian matrix, so the product of its two eigenvalues is nonpositive. Its squared trace norm is therefore the squared eigenvalue difference. By cyclicity this equals

    2 Tr(A D A D) − Tr(A D)².

Both terms agree with the corresponding squared expressions in the frozen formula on all ten pairs. The transverse component is nonzero in every case, so all ten separate sums are strictly smaller. The other generic and off-axis cases retain their reviewer-reported numerical status.

### Reproduction

Run the following from the R28 directory at `47f9747b82ea0b7c2e4acf724176b1882186ddcf`. Each checker imports its sibling verifier. Two runs of each produced identical stdout.

```sh
python3 check_proportional_boundaries.py
python3 check_proportional_review.py
```

| Checker | SHA-256 of stdout |
|---|---|
| Boundaries | `2832dc9b6fc8839793a5b89582edaa7aab1455fcf7f366c21209ba39a6e4bbf4` |
| Review | `759b8de3d2d743f396682ebfd5ccd53edc5b8d3d6ae17f86d8ad7d3f82cfe35a` |

## Scientific limit

The results describe possible positive parts and an explicitly specified way of comparing them. Whether any nonproportional part must contribute remains open. No measurement, physical change, receiver, initiating process or adoption follows. The adopted edition ends at reference 189.
