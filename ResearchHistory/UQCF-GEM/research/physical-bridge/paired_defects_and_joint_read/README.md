# Reproducing the two follow-up investigations

Read [the result](RESULT.md) for the distinctions between an input change, a conditional prediction and the effect of an unread measurement. [The record analysis](RELATIONAL_PROOF.md) gives exact formulas. [The source audit](SOURCE.md) distinguishes existing functions from supplied calls. [The numerical comparison](A_RESULTS.md) separately evaluates error in the Julia and cyclic shift implementations.

This is a draft research contribution on the [prospective contract](https://github.com/proteinfoldingengine/WetLabEngine/commit/2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef). It retains prior failures. No historical executable or caller was replaced.

## Run the evidence checks

Use a clean checkout of this branch with Python 3.12.16. From this directory, in an isolated environment, run

```bash
python -m pip install -r requirements.txt
python independent_A.py --output /tmp/genesis_review_A.json
python crosscheck_B.py --output /tmp/genesis_review_B.json
```

These read the committed snapshots. The first reconstructs the 36 numerical cases from declared strengths, decimal square roots, a separate eigendecomposition for the 2 by 2 example, and independent block and subspace checks. It rejects missing or incorrect cases and compares per-row classifications. A successful check confirms the reported mixed statuses, including the failures. The second compares both implementations of the joint test, including states, conditional matrices, measurement tables, control data and source identities.

## Recreate the experiments

Run in a disposable checkout of the same commit if you want to replace the JSON outputs before comparing them. The default source directory is the sibling genesis_covariant_actualization directory and the pinned input index comes from the sibling native_capacity_access_audit directory. Both are present on the stated base branch.

```bash
python regression.py
python independent_A.py
python joint.py
python joint_exact.py
python crosscheck_B.py
```

The tests do not require any AI service. Use standard Python with assertions enabled. Floating results can vary by numerical library and platform. The archived singular case and the plain NumPy SVD both fail at least one operator check in the recorded environment. The 80-digit variant passes the operational checks but misses two strict ideal comparisons. The structured solver accepts a declared strength in the designated family only. Individual rows and method summaries retain those distinctions even when the comparison process exits normally.

## Evidence and review

- [Numerical regression](regression.json), [log](regression.log), [independent verification](independent_A.json), [verification log](independent_A.log)
- [Source replay](joint.json), [log](joint.log), [exact output](joint_exact.json), [exact log](joint_exact.log), [optimized execution rejection](joint_exact_O.log)
- [Independent comparison](crosscheck_B.json), [comparison log](crosscheck_B.log), [independent joint-state review](REVIEW_B.md)
- [Checksum manifest](ARTIFACTS.json)

Part A's numerical regression and candidate implementation have a different author from the independent verifier. Part B's source replay, exact verifier and comparison each have different authors within this research session. The source reviewer supplied the supplemental carrier-only argument. The exact-verifier author separately checked its proof. The supplemental argument, spectral calibration and record-only match calculation are analytical deductions outside the numeric case count. The H input, the statistical controls and the original PR 267 failures were disclosed in the contract before the new executions.

No physical sample was measured. No verified caller selects the test sequence on its own. The branch remains a draft pending external checks, review, merge and post-merge audit.
