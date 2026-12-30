# Controls and reproduction

AI research. Working evidence for F16/Q02-R28-FOURTH-ROLE-IDENTITY. Base 834dc7b9bb5a0ea2d5cd2b744808e819b34e735b, scope 6dd140861f822c73e44cac5db86a80470282769b. The earlier stand-alone AI check is retained as seed.py. Its note about review describes the prior status of the extension. The new combined test was run after the scope commit. This is a conditional companion outside the numbered closure process.

Use Python 3 with SymPy 1.14.0 and assertions enabled, in this directory.

    python3 seed.py
    python3 verify.py

Compare the first output with SEED.txt and the second with REPLAY.txt. The combined run was executed twice with identical results. No failed scientific run occurred in this combined test. The preliminary calculations and exploratory status are disclosed in SCOPE.md.

- seed.py uses primitive Gaussian rays, merging row-phase components directly. It builds one solution per face, rephases each overlap and verifies the target magnitudes and complex ratios. Identity is literal operator equality in the construction. The paired row phases describe the equivalent choices left in the pair data.
- verify.py compares exhaustive partition keys against a separate enumeration of trees on the four faces. A choice of representatives giving all six edges is a sufficient rejection test. Passing that screen alone is not a feasibility test. Every surviving six-assignment pattern is constructed and checked. No feasibility claim is made at higher cost.
- Projector distances from the explicit matrices are matched to an independent Gram calculation with the four orientation pairs taken as inputs and separately checked against the phase solver. The 24 permutations reorder the two Grams and corresponding face bits, then map all 24 keys back. These are 576 comparisons of the Gram route, not 576 separate full constructions.
- All 16 constructions use unitary operators commuting with the exact density. The inverse on the full algebra follows from unitarity. Identity and diag(1,1,i,i) are tested separately. A uniform quotient in one orientation is compatible. A phase twist by i on edge 01 with inverse understood rejects face 012. No alternate density is introduced.
- Seven intentional validation failures cover a missing record, extra duplicate, equal-size substitution, unknown key, altered value, wrong parent string and false coverage. These check the verifier and supplied metadata. Actual commit parentage must be checked on GitHub.

The underlying pair classes omit mixed products of different contexts. Requiring identical copies or additional such products is a different constraint. The fixed assignment counts and distances are about this labeled example, with no physical initiation claim.
