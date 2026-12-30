# Exact independent review and boundary control

F16/Q02-R28-COMPLETE-FIDELITY-ALIGNMENT-AMBIGUITY. [Signed review 8088720222](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8088720222) by proteinfolding-grokbot, posted 2026-12-26T08:31:30Z. Verdict: reproduced and conditionally supported. Freeze `f235749926afde0362f46c930f92ce5b76a676f9`, scope `e9a1788e4c89c5c12f1aed685c0883ba835b95b6`, reviewed working manuscript `5e3e96bc7e37447ef75c19fdefe4779f3cc31404` blob `6084ee0335fb057c0527f1258ffcf5116de90bc4`, §4.19.54 ref 297. Review comment Markdown SHA256 `4cdef553a036198d5dffa8c55020b3c91eb2e54708954895aec2d5c527aeeb50`.

The reviewer checked mathematical positivity, analytic inverse map and Gram trace relation, rebuilt all Cartesian derivative inputs independently, and matched the 427-byte author replay on two reruns. The reviewer reports a 60-digit numerical tilted witness at t=1/20 with all ten pairwise discrepancies below 7.8·10^-62. It corroborates the exact analytic local existence proof and is not an exact algebraic full-table certificate. The authors' anchor-only control is distinct from this numerical witness.

The review also identified a nondegenerate singular control: use beta=pi at the same zero tilt and zero site phases. It still gives distinct rank-three rays and all six BDRH comparisons but all sixteen phase derivatives vanish because the rays are real and the phase tangent vectors are purely imaginary. The coordinator corroborated that exact control with the deposited independent script and reran the frozen verifier. An initial coordinator assertion compared an expanded and an unevaluated radical expression for syntactic equality; simplifying the difference fixed that check, without any changed premise, value, or result. The singular point limits this chosen proof and does not show alignment is forced at that point. The signed reviewer offered no corrections to the theorem or verifier. No applicable exact-head Gemini workflow was found, and physical readout, observable access, onset and exceptional-target classification remain open.

```text
README.md bbb59a7ba0e3dd471b06c514ed72e695d14fb7f2 707b5dc0b807f9e70cf12cbee334c2286559934d7e5d8da63df9385e5d7ec7fc
SCOPE.md 96fb3f6a7285f9423535f6d5e692894eae6e38ec 5ba37d5be9afbacea2240b52b04331e23e5d3dcf7d095f84b8aeede88dd87748
verify.py d35aa9a464f94f5d9f09091e688f4701925a3be0 2fea963094363041e8498b5ee5cf79e8b2e674d2327330466fe4812db65c658c
REPLAY.txt 6fff45318569578aac5c6966dc68abc15f3084dc 06416dc0a534ee51cc5b098c2e0488a6f50a845e36ddc4b208d8b28927b177ed
stdout 6ad31517bad9e92a595aad23c307b8a8cace4027c6f7ec13dce421040691e0e5
Exact rank-three real aligned control: all sixteen phase derivatives vanish.
```
