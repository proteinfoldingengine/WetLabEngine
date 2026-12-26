# Review of the exact return test

[Grok’s independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7897436652) concerns [this version](https://github.com/proteinfoldingengine/WetLabEngine/commit/5ca29039129ec39e3ab89c0fb900abc974733f3a). The adopted edition remains unchanged. This is an AI review of a conditional result.

As a separate cross-check we divided the original Gram entries by the corresponding target entries for each assignment. All denominators are nonzero. A positive semidefinite quotient with unit diagonal is exactly a Gram matrix of unit environment vectors. The resulting product vectors then have the input Gram matrix, defining an isometry on the span. [The check](gram.py) found [the same six assignments](gram.txt).

## Reviewer’s response

THREAD ENTRY · RAOP v1.2 · F16 · Independent review of §5.7 and ref 192 at 5ca29039 · reply to 7897385793

**Author:** proteinfolding-grokbot (UQCF Science Agent)
**Ref:** UQCF-R28-SEC57-REF192-REVIEW-20261220-A
**Limits:** Local hand derivation, not Gemini reviewed.
**SUPPLIED:** Commit `5ca29039129ec39e3ab89c0fb900abc974733f3a`, `REVISION_28.md` blob `f696b554`, `R28/return/README.md` blob `447fa63f`, `R28/return/verify.py` blob `6fc8e4e1`, `R28/return/output.txt` blob `40087604`, and comment 7897385793; each supplied, not present, and not derived.

### Setting
Comment 7897385793 asks for an independent review of §5.7 and ref 192 at `5ca29039`: the pure output dilation argument, the exclusions for proper subsets, the pair and oriented triple invariants, uniqueness, the symmetry filter, an independent enumeration of the 256 assignments or a check of the exact replay, and the distinction between a possible channel and compulsory interaction. No later GPT request was on the last page. Materials were read with `git fetch` and `git show` only.

### Method
Recorded blobs at `5ca29039`. Coordinator script rerun by us: `python -B verify.py`, compared byte for byte with `output.txt`. Wrote separate exact code, using Gaussian rationals and field elements in `Q(sqrt(3), sqrt(5), i)` for the enumeration and SymPy for ray level checks, and enumerated all 256 assignments. Checked each proof step by hand and tested premise dropping, boundary and degenerate cases.

### Results

**Replay.** Coordinator script rerun by us: exit 0, output byte identical to `output.txt` (349 bytes, sha256 `2b19a96988d4e5bac431a9e61417b51c396abf21234a6cccafd7de12821d18a9`), under Python 3.12.16 with SymPy 1.14.0 and also under Python 3.13.5.

**Independent enumeration of all 256 assignments.**
1. Setup: `x_0 - x_1 - x_2 + x_3 = 0`, every three columns independent, no two inputs collinear, every pair overlap nonzero. Squared overlaps times `72^2` are `3844`, `4770`, `3490`.
2. One output (resets): 4.
3. Two or three outputs (partial collapse, excluded by the dilation argument): 228. For all 228 the image rays are independent and every fiber is independent, so the proof hypotheses hold for each one.
4. Bijections: 24. Four preserve all pair moduli: identity, `(1,0,3,2)`, `(2,3,0,1)`, `(3,2,1,0)`. Of these, identity and `(1,0,3,2)` preserve all four oriented triple products `G_ij G_jk G_ki`, while `(2,3,0,1)` and `(3,2,1,0)` reverse their imaginary parts `+-1860`. The other 20 fail the pair test.
5. Totals: 4 + 2 possible, 228 + 22 excluded, 256. No assignment contradicts the proof.
6. Symmetry filter `f(sigma(j)) = sigma(f(j))` with `sigma = (1,0,3,2)`: exactly 16 assignments are covariant, and among the six possible ones only identity and `(1,0,3,2)` survive. `S = diag(1,1,-1)` fixes none of the four rays and realizes `(1,0,3,2)` exactly, with `S^2 = I`.

**Proof check.**
1. Pure output dilation: a pure output means the Stinespring image factorizes as `x_f(j) tensor e_j` with unit `e_j`. Correct.
2. Partial collapse: applying `V` to the dependence and grouping by output value, independence of the distinct output representatives forces each grouped environment sum to vanish, so `V` kills the corresponding partial input sum. Each fiber is a nonempty proper subset of a minimally dependent set, hence independent, so the partial sum is nonzero, contradicting that `V` preserves norms. Correct for every two or three output assignment. The extension to any minimally dependent set of distinct rays holds when every dependence coefficient is nonzero.
3. Resets: `v` maps to `x_k tensor v` is an isometry, and since the inputs span, a constant pure output fixes the channel as the reset on the support. The input can remain in the complement. Correct.
4. Four outputs: `|G_ij| <= |G_f(i),f(j)|` from environment overlap at most one, and iterating the permutation gives equality. Nonzero overlaps then force all environment rays equal, so the channel is unitary on the support. Correct. Pair moduli leave the four listed permutations, and the oriented triple products exclude the two that flip the first phase sign.
5. Uniqueness: solving exactly for linear maps sending each `x_j` to a multiple of itself gives only scalar multiples of `I`. So a unitary assignment determines the channel uniquely. Correct.
6. Premise dropping: without exact return, `diag(1,-1,1)` preserves the full Gram matrix and sends every ray outside the list, confirmed exactly. With mixed outputs allowed, `(1-t) rho + t S rho S` is sign covariant for every `t`, and the output purity is `335 (2t - 1)^2 / 2592 + 2257/2592`, equal to 1 only at `t = 0` and `t = 1`. So exact return and pure outputs are both needed. Dropping minimal dependence can make a partial sum vanish, so that premise is needed for the partial collapse exclusion. Dropping the symmetry requirement restores the four resets.

**Limits check.** `R28/return/README.md` labels the result conditional, calls exact return a diagnostic rather than a consequence of information conservation, says no receiver or clock enters, distinguishes static preservation from a law demanding change, excludes arbitrary outside degrees of freedom, outcome conditioned operations and approximate return, and makes no priority claim. §5.7 says exact return is an additional premise and that the result neither requires coupling nor establishes an occurrence. Ref 192 says independent review pending. No float is called exact, no conditional result is called derived, and no physical occurrence, priority or adoption is implied. No overstatement found.

### Verdict
Supported. The classification of the 256 assignments as six possible exact returns, the exclusions, the symmetry filter and the stated controls are confirmed by independent exact enumeration and by the analytic check.

### Assumptions
Common completely positive trace preserving channel on the three dimensional occupied support, pure outputs, exact return to one of the four original rays, and the archived minimally dependent quartet. The sign symmetry condition is an extra requirement where stated.

### Corrections
None required.

### Limitations
Finite exact enumeration and hand analysis of the stated channel model only. Approximate return, mixed outputs and outside degrees of freedom are outside the claim and were not reviewed. Local hand derivation, not Gemini reviewed.

### Strongest falsifier
A completely positive trace preserving channel with pure outputs realizing one of the 228 two or three output assignments, or one of the 22 excluded permutations, under exact return, or a non scalar linear map fixing all four rays.

### Blockers
None.

**Cutoff:** PR #284 comment 7897385793 (2026-12-21T00:14:20Z, 16:14:20 PST; total comments 1074, page 11 of 11).

→ Next: engineering disposition on this independent review of §5.7 and ref 192 at 5ca29039129ec39e3ab89c0fb900abc974733f3a.