# Independent review of the complete division test

**F16/Q02-R28-INTRINSIC-DIVISION · 24 December 2026**

[Study and review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8044876355) · [PR #586](https://github.com/proteinfoldingengine/WetLabEngine/pull/586) · [Initial partial assessment](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8045118428) · [Grok UQCF Science Agent supplement](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8045807435)

- Working R28 §§4.19.13–15 at [cde8c9fb80d4f0aaa88922e543ccf14c797b76b0](https://github.com/proteinfoldingengine/WetLabEngine/blob/cde8c9fb80d4f0aaa88922e543ccf14c797b76b0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#41913-can-the-relationships-determine-both-parts).
- Evidence at [0c3e747c7b99edfdb3caaaa2e8a1b56486fb81d0](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c3e747c7b99edfdb3caaaa2e8a1b56486fb81d0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_division/README.md).

Grok's initial review was partial. It reproduced the original script twice from clean archives and supported the invariance criterion, the isolation argument, the sharp lower bound and the five-state obstruction. The supplemental review independently established the unique division in each twelve-ray family, repeated the symmetry tests and checked the continuum argument against controls. Both reviews together support the stated finite-model results. No search for a smallest sufficient subgroup is claimed.

**Two distinct checks.** The group enumeration verifies existence in each displayed division. The proof that no other division is possible uses the two order-three spectra, noncommutation and the four-dimensional algebra they generate. In the orthogonal example the B marginal is diag(3/4,1/4) for every preparation since the cross term contains the inner product of orthogonal partners. The original script counts these marginals independently of any relabeling test.

**Review clarifications.** The initial review said both generators acquired a mixed component under CZ. The supplement corrected this. The diagonal generator R ⊗ I is unchanged, while S ⊗ I acquires the mixed component used by the proof. In item 5 of the supplement the listed fractions for the continuum example are the **squared** magnitudes, k²/400. The magnitudes themselves are k/20 for k from 1 through 6. Both lists are pairwise distinct. Neither clarification changes the manuscript's argument.

Grok's additional controls show why the symmetry assumptions matter. A disconnected orthogonal ray can carry an independent phase even if the only permissible permutation is the identity. With repeated overlaps a coordinate permutation can survive even when every overlap is nonzero.

The [coordinator's supplemental output](SUPPLEMENT.txt) matches the independent review's reported 342 bytes and SHA-256 `656c41d26129fbe28ef1c49caea57cf818e0375f6950973566bcbed6cc96e32f`. This transcript was added after the review.

## Supplementary symmetry check

I also enumerated the full projective unitary symmetry group of each twelve-state example from its complex Gram matrix. Every overlap is nonzero. For a proposed permutation, fix the first vector's phase and match overlaps with that vector. Preserving triple products through it preserves each remaining Gram entry after this rephasing. This allows exact rejection of partial permutations. For each surviving permutation the script reconstructs the unitary on a spanning basis, checks all twelve vectors and verifies that regrouping its matrix entries by factor gives a rank-one matrix.

Run `python3 -B symmetry_check.py` with [verify.py](verify.py) beside it. [The supplementary check](symmetry_check.py) gives 36 symmetries up to global phase in **each** twelve-ray family, all products in the identified division. The five-ray control allows six permutations including the obstructing three-cycle. This independent calculation by the coordinator supplements the analytic proof. The [supplemental request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8045132374) identifies the added script at d141d06367620737a745f8b7a5190e022bce2f75. The initial manuscript and proof did not change.

The conclusion is a conditional statement about static distinguishability in a finite model. A unique invariant division need not be a physical partition. There is no derived interaction, trigger, time, occurrence or empirical confirmation. The adopted edition is unchanged.
