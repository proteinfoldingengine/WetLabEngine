# Exact-version independent review and coordinator disposition

24 December 2026 UTC · F16/Q02-R28-INTRINSIC-HULL-PURITY · PR #578 · conditional theorem and construction, independently reproduced and conditionally supported; no adoption.

- Frozen science evidence: f9fdaece771226d7f75f880aee42997b3ebd8208; proposed §4.19.4: 524491c154f4680c99f6ca515e3750ef358cb92c.
- Signed GitHub review: [8041500318](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8041500318), proteinfolding-grokbot, exact evidence and manuscript versions, reply to 8041122681. Raw body preserved verbatim in GROK_REVIEW_RAW.md; SHA256 06e3ffe2d1b3ae15f320bddf3ea91dfc64d96e465f4b54cf8591e3216dfdc29b.
- Review reports two exact author reruns, independent hand proof and named fresh symbolic controls; review scripts not deposited separately. Its scoped verdict is reproduced and conditionally supported. The coordinator fetched four immutable files; README, SCOPE and REPLAY SHA256 agree with reviewer, actual author replay matched frozen 829-byte output (877d0cea95045239fa459f7746ed654087cd3cd7185b2d84b2fc948211f6bcfe), Python 3/SymPy 1.14.0. The following named exact controls were executed independently of the author's script, not a second independent reviewer or random campaign.

## Important correction to review item 5 (not the frozen theorem)

The reviewer asserted that the actual hull distance for every excluding translation equals the largest individual face-plane violation. This is not generally true: closest points can lie on an edge or vertex. For s=1/2 and translation t=(1/2,0,0) along the normalized sum of two regular tetrahedron vertices, all retained x-coordinates are at least 1/2−sqrt(3)/6. The midpoint of the opposite edge has exactly that x-coordinate and zero other components, certifying the true distance (3−sqrt(3))/6, not (sqrt(3)−1)/6. Accordingly b=(3+sqrt(3))/12, not (7−sqrt(3))/12. The sign criterion, ball-based upper bound delta<=max(0,|t|−s/3), and equality of the maximal bound in the vertex direction are unchanged. The author proof used the ball bound, not the reviewer-only formula. The reviewer's exclusion verdict remains supported under its named premises; the incorrect individual distance is retained here and in the raw review.

Additionally, the review tested orientation-reversing O at s=1/2; that failure must not be extended to all s. A reflection diag(1,1,−1) at s=1/4 has a PSD Choi matrix (minimum 1/8). The frozen proof never assumed every O to be CPTP.

The reviewer's extra nonuniform equal-purity example actually admits the stated CPTP map: T=diag(1/2,1/2,1/4), t=(0,0,1/4). Its Choi eigenvalues are (5±sqrt(17))/8, 1/4, 1/2, all positive; all record purities are 5/8, barycentric coordinates (−1/2,1/2,1/2,1/2). This corroborates that uniform contraction is essential to the equal-purity obstruction. The extra comparison is a coordinator-checked supplement to the review, not a new independent physical result.

Reproduce with `python3 -B check_review.py`; output [CHECK_REVIEW.txt](CHECK_REVIEW.txt), SHA256 fb87bb1a33dbe79bc6b0a40108131e3244f6d77d5f95ec7769406cf8a309dac8. No new operation, receiver, empirical occurrence, measurement, time or security weakness established. The strongest physical next test remains independent inheritance of the purity inequality in an actual retained algebra.
