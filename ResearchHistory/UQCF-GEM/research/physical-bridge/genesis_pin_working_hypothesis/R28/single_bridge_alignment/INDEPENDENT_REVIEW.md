# Exact-version review and sharp stability supplement

F16/Q02-R28-SINGLE-BRIDGE-ALIGNMENT-OBSTRUCTION. [Signed review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8087747798) posted by proteinfolding-grokbot 2026-12-26T07:35:50Z, verdict reproduced and conditionally supported. Evidence `54ce1ca98bdd40603f70403a5ab44cfce2387a6b`, scope `226d8754455aa79fd9145d123f17a038a0bba5f4`, reviewed manuscript `ed7af982426c589d9991b8196cbbbc1a71337d4e`, §4.19.53 ref 296. Review body SHA256 `fd7e153958e8dbbb58e85425a622f77bbd04edc8853efb2451232d607f49117a`. Reviewed files and author replay matched byte for byte excluding the environment header. Reviewer rebuilt complex and real cases at 49/81 and 64/81, rebuilt site bridges with three independent phases, and tested premise-removal controls. No correction to the author theorem or its sufficient error inequality. The reviewer additionally supplied a sharper bound qualified by the exact hinge calibrations.

Let `t=9ε/8`. Both unit projections have squared overlap at least `1−t` with the auxiliary ray. Rephase to make those overlaps nonnegative and write each unit vector as its projection onto that ray plus an orthogonal residual. For `0≤t≤1/2`, the sum of the two projection angles is at most `2 arcsin√t`; equivalently the inner-product modulus is at least `1−2t` by reverse triangle and residual Cauchy–Schwarz. Thus the squared miss is at most `4t(1−t)=9ε/2−81ε²/16` for `ε≤4/9`, and at most 1 thereafter. Equality in the finite hinge model is achieved by opposite rotations of the two tiles about the hinge, with the unit projections equiangular to the auxiliary and on opposite sides in its plane in h-perp. The exact independent threshold supplement and the separate coordinator checks verify distinct, normalized six-ray equality examples at ε=1/9, 2/9, 4/9. This upper bound is sharp as a bound on projected directions for each ε; the deposited distinct hinge examples are those three exact points. This relies on exact original hinge-to-outer anchor fidelities 1/9 and orthogonality of the auxiliary to the hinge. The signed review contains its separate rejecting controls for dropping either premise. No observational accessibility or physical initiation follows.

```text
README.md 5d41d400e39657a6b3df6d3c2cffb08510eec7ef b505fb7d6fe4b70ea1de08c66cf553b0b2abd3994d2283740e05bbcaee357283
SCOPE.md a55d071ab06adb5189607b21b56995b32f7259c1 d56a6b3c9721688d3555b62a170de44496fd161458144de8aa71a4fdfa681823
verify.py cd429d6091881311626fc36f13bc7241f64390f2 c0d3e9c807ba982c80d1aef7fa6801edf5882a2891eeb117a5793390277d319a
REPLAY.txt 3870d96b49dc839187d3b316cda6fb9d990355d8 80b1958a01e48265a537768d9644cc3d524a7a3131e337c62b10ec9600b1b5e4
frozen stdout 08e67be83664ea99eecde745cbff449d834f139dd6c2581e10710946c35c6212
Exact inherited six-ray equality: 1/9 7/16
Exact inherited six-ray equality: 2/9 3/4
Exact inherited six-ray equality: 4/9 1
```
