# Scope, reproduction and controls

**F16/Q02-R28-INTRINSIC-CONTEXT-DISTINCTION** · GPT AI research · 30 December 2026 UTC

The scientific parent is [#395 at b3ea369104ac2faf27e890c6382c964562770635](https://github.com/proteinfoldingengine/WetLabEngine/commit/b3ea369104ac2faf27e890c6382c964562770635). The code uses [seed.py from #765](https://github.com/proteinfoldingengine/WetLabEngine/blob/8edf552ef0e4faa25fe2e4589e6b1b25521eb355/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/fourth_role_identity/seed.py) unchanged. Its original header describes that earlier test. The dated scopes are [SCOPE.md](SCOPE.md) at c731377959a0dede8a3724c1a4470a07a61eb8fb, [SUPPLEMENT.md](SUPPLEMENT.md) at 676678b51a60d34b90c1080b874a2b939d627c9c and [COROLLARY_SCOPE.md](COROLLARY_SCOPE.md) at 43929c45a668fcb06eda2a0bd7e7bacea34083e2. The latter follows the main runs. It records an exploratory extension. The anticipated outcomes of all three parts are disclosed. The #766 operator-pattern census was pending review and is not used as a premise.

## Reproduce

In this directory, with Python 3.12.16, SymPy 1.14.0 and assertions enabled, run

```sh
python3 verify.py > local.txt
cmp local.txt REPLAY.txt
python3 paired.py > local-paired.txt
cmp local-paired.txt PAIRED.txt
```

Each verifier ran twice with byte-identical output. No random sampling, floating-point cutoff or fitted parameter is used. No scientific test failed. The exact identities and controls are finite checks. The continuous claims rely on the arguments in [README.md](README.md).

| File | SHA-256 |
|---|---|
| seed.py | `956ae2852c20d7821b5df337e689b3b1bf21f145c8be3e8d89953c42499e1909` |
| verify.py | `465897a594a9a8b4fb4cbecf3a4d49113dc39529926ec6c466386a1704908612` |
| REPLAY.txt | `77852a38af76f2aae3cb3fe6fd32a48ebfd8a5ab9942348e4bf82456cf38878c` |
| paired.py | `271910f466b31622fe3a2629677e3610b9ac2614755da55f6d137367a64723bf` |
| PAIRED.txt | `505e172a26cd524ad9d3f7a868a85535ac9c414f72a561dfa85229d78fccf7d9` |

## What was checked

- The inherited solver checks all 64 edge subsets in four orientations. The four face lifts pass the magnitude, relative phase, unitarity and exact density tests. The verifier compares their orientations with the declared table.
- Direct anticommutator traces agree with the independent rational Gram formula on every keyed occurrence. The full set has 12 elements. The program checks the minimum gap overall and within a role. All 24 relabelings give the same keyed table after relabeling back.
- The oriented rotations from the explicit matrices agree factor by factor with the signed Gram determinants for the native and uniform data, for all 24 relabelings. Reversing the traversal is included. The center is selected again from dot products in each order. The template multipliers and the positive quadratic root are checked exactly. The proof supplies the lower bound for continuous frame choices.
- Four reference choices realize six assignments in each block, jointly with row order retained and jointly up to simultaneous reversal. All four choices of a role also admit exact alignment to identity on its incident faces. Reversing that role's two projectors in one face by common right multiplication preserves every overlap in that face.
- Using the unreflected native operators on every face gives the same scores, one assignment per role and two unit rotation products. This control changes the phase data. The given table rejects a global unreflected fit. Equal block weights in the score give just seven distinct sums. That control changes the weighting.
- With the actual data, applying the fixed right factor in each conjugated block gives two paired classes per role under joint reversal, and one class per role under independent reversals. Each within-face overlap is checked for exact equality after the construction.
- The separate exploratory check enumerates all eight common sign choices with complex conjugation. No common choice gives two unit products. Four of the 64 independent sign pairs do. This finite check complements the sign-consistency argument and the explicit realization.
- The validator rejects a missing row, an extra duplicate, a substitution by a duplicate, an invalid label, an incorrect score, a false declared size and a false parent identifier. The seed digest is checked from disk.

## Review status

This is a draft analytical companion. No numbered certification, inherited CI run, merge, adoption, priority or physical initiation is claimed. Both routes use the same mathematical input. Local verification is distinct from external review. The original density, all within-face data and the absence of supplied cross-face products are essential to the interpretation.
