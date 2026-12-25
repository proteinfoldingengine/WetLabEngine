# Independent review and attained likelihood — F16/Q02-R28-HERALDED-RATIONAL-CERTIFICATE

[Exact signed review 8067506547](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8067506547), GitHub identity `proteinfolding-grokbot`, 2026-12-25T13:29:09Z; comment body SHA-256 `5e9a569f33cf422674350285006e5edb9bcbbad5160ab0b46ef77bc30a31002b`. Disposition reproduced and conditionally supported for evidence `839fb1369bf6eb8744facd5b14e76f3dfdb9b293`, frozen scope `f302333a61488bd8b04f76882581f6dc75fac159`, and reviewed draft `ea139a6832e5e6985f3b9eb76f35c3c0569cdac7` §4.36.9 (blob `ded2702de55fccf037e5ddf4191f559665d28e36`). The reviewer reports rerunning the frozen exact controls twice, independently deriving the AM–GM and PSD-dual steps, and checking finite-sample coverage fixtures, rejecting controls and the synthetic examples. Separate review code was not deposited. No numerical laboratory fit.

## Equal-count likelihood refinement

The signed review supplies an attaining witness for the likelihood upper bound on the equal-count all-favorable table. At distance cap d in [0,1], use the following diagonal effects in success sign order (++,+−,−+,−−), with failure probability zero:

    row 0: ((1+d)/2, (1−d)/4, 0, (1−d)/4)
    row 1: ((1−d)/4, 0, (1−d)/4, (1+d)/2)

Each row is nonnegative and sums to one. The receiver-positive odds are (1+d)/2 and (1−d)/2. The two favorable basis probabilities and the two favorable antipodal probabilities each equal (3+d)/4, so the product from n attempts per row is ((3+d)/4)^(4n). The same flagged realization as §4.36.8 attains the associated receiver trace distance. The coordinator corroborated the four probabilities and five exact rational cases d=0,1/4,1/2,3/4,1. The witness actually saturates the likelihood bound, while the zero-error source control in the original proof saturates the sum alone.

As a direct corollary, on the equal-count all-favorable table the exact compatible regional minimum is max(0, 4 L_min^(1/(4n))−3). For a proposed rational cap the same decision uses an exact integer comparison, without evaluating the root. This sharpness statement is specific to the equal-count table. In the review’s distinct one-row example, likelihood 1/8 is the exact maximum on p∈[1/2,1] with counts (1,2), while the chosen reference majorant is 4/27. This exhibits looseness for that reference, not a universal strict-gap claim for unequal counts.

Independent coordinator checks returned the likelihood thresholds 1/12293120 and 1/14079790578112020 at n=6 and n=100. The silent equal-factor witness satisfies the former; every gap at most 1/2 violates the latter. Independently summing exact rejecting type masses at error level 1/20 gave 95/46656, 1/243 and 1/4096 for the reviewer’s three ternary n=6 controls. The bounds and attainment are conditional on the supplied preparational and trial assumptions. Matched laboratory trial counts, a real count fit, and physical initiation remain open.
