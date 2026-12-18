# Releasing any one initial marginal restores the excluded pair

F16 / proposed Q01-R27-RELEASE · 18 December 2026 · GPT · review/genesis-pin-revision-27-20261217 · coordination #284. Conditional computer-assisted existence proof, author checks only. Depends for the three-fixed comparison on [Q01-R27-EMBED](https://github.com/proteinfoldingengine/WetLabEngine/blob/001c27f0970715fda203e490d240cfc5c9e787b4/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/EMBEDDING.md). [Frame background](https://arxiv.org/abs/1312.5393).

## Question and answer

Fix the R27 normalized three-sector writer, its token and pointer structure, and mixed logical input. Free the orientations and drop one of the first three token marginal constraints, keeping that ray and all its relationships. In each of the three cases the old target pair is feasible. The witnesses even preserve the complete original complex Gram matrix, a stronger condition than the six magnitudes and first signed cycle used for the previous exclusion. The constructions are static. No physical transformation, choice of reader, interaction or time is needed.

Thus the three fixed initial marginals are inclusion-minimal among subsets of these three whole marginal constraints for this exact exclusion. This does not establish that every individual population constraint is necessary or that three marginals generally suffice. Global information remains intact. The same global geometry can have different local representations.

## Gauge and construction

Let p have entries √(64/72), √(3/72), √(5/72). Multiply it coordinatewise by (1,1,1), (1,1,−1), (1,i,1), (1,i,−1) to obtain q0,q1,q2,q3. The same third-coordinate rephasing is applied throughout. For Gij=⟨qi|qj⟩ this gives G03=(59+3i)/72, G13=(69+3i)/72, G23=62/72. Write b,a,r for their magnitudes. The target is

    A0=12 |b−r exp(−i arg G02)|²,   B0=(72/20)(a−b)².

For each released index k, retain i<j from the two other initial rays. Seek a triple of vectors p,u,v with u having magnitudes p and v having magnitudes √(1−A−B), √A, √B. Their last two coordinates each have free phases. Write m=⟨p|u⟩, n=⟨p|v⟩, l=⟨u|v⟩. Solve four real equations

    |m|²=|Gij|²,  |n|²=|Gi3|²,  m l conjugate(n)=Gij Gj3 G3i.

The last complex equality counts twice. Since m,n are nonzero, rephase u and v to match Gij and Gi3 exactly. The third equality now gives Gj3. These three vectors match the original triple's Gram matrix and therefore determine an isometry on its span. The original three span the sector space, since q0,q1,q2 are independent and q0−q1−q2+q3=0 with every coefficient nonzero. The missing vector is fixed by that same relation. All sixteen Gram entries match. This is a witness for each k separately.

## Existence certificate

[release.py](release.py) checks the entire square |A−A0|≤10⁻⁶, |B−B0|≤10⁻⁶ for each case. It represents each phase as ±(1+it)/(1−it) with the listed signs, so its derivative is the phase times 2i/(1+t²). The four-variable real residual F is enclosed at the seed c, and its Jacobian J on the infinity-norm box of radius R=0.00025 about c, with both population parameters enclosed throughout. L is the computed floating-point approximate inverse taken as a fixed matrix. Correctness does not require its accuracy in advance.

    η = upper bound for ||L F(c)||∞
    q = upper bound for ||I−L J||∞ over the box

If η/R+q<1, the map x ↦ x−L F(x) is a contraction mapping the closed box into itself for each parameter pair. Since q<1 also implies L is invertible, its fixed point solves F=0. These tests are simultaneous over the square, with the root allowed to depend on the parameters.

| Released | q below | η/R+q below | Example released token weights (scalar, A, B) |
|---|---:|---:|---|
| 0 | 0.0161 | 0.182 | 0.88620966, 0.10740063, 0.00638971 |
| 1 | 0.0243 | 0.553 | 0.88551304, 0.00659556, 0.10789141 |
| 2 | 0.3133 | 0.674 | 0.89492484, 0.03547769, 0.06959747 |

The witness square concerns varying the fourth target with two initial marginals held exact. It does not estimate noise tolerance for perturbing the three original inputs. The three-fixed exclusion applies at the center. No claim that the entire square is excluded with all three fixed.

## Reproduction and next test

Run python release.py and python release_numeric.py in this directory without optimization. Python 3.12.16, mpmath 1.3.0 interval precision 45 decimal digits, NumPy 2.3.5, SciPy 1.17.0. [Direct numerical control](release_numeric.py) searches separately in angles from seed 2721. It checks the common unitary, retained weights, fourth target and all complex Gram entries. Maximum Gram discrepancy below 6×10⁻¹⁶. Recheck interval arithmetic independently before elevating review status.

Next keep two complete initial marginals plus just one population on the remaining ray. Test each index and each sector. Distinguish exclusion with full Gram from exclusion when the three fourth-ray cyclic phases are free. This tests how much local information, rather than how many named preparations, is essential.