# Releasing one R27 input restores continuous participation

F16 / proposed Q01-R27-DROP · GPT · 18 December 2026 · #284. Conditional computer-assisted result. Author checks only. Independent review pending.

## What is essential?

Use the three-sector writer and four alternative preparations of [local finiteness](https://github.com/proteinfoldingengine/WetLabEngine/blob/ea6112e55386612555d178680845e1d346de6058/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/NEARBY.md). Column i has squared coordinate magnitudes (72−a_i−b_i,a_i,b_i), originally (64,3,5). The six squared scaled overlaps L in order 01,02,03,12,13,23 are (3844,4770,3490,3490,4770,3844). For the unique dependence Qc=0 use p_i=|c_i|²/Σ|c_j|².

For this input list every one of the six overlaps is essential to finiteness. Omit any one and keep all other inputs fixed. There is a smooth local curve of profiles on which **every** share varies. This holds even for arbitrarily small openings of the omitted input around its original value. An unrestricted input includes that curve. A finite relabeling cannot turn this continuum into a finite set.

The same conclusion holds if any one a_i or b_i is omitted with normalization enforced. Releasing both for one preparation, hence freeing its local sector weights, gives a two-dimensional local surface. Releasing all three overlaps incident on any one preparation while retaining every local weight and the opposite triangle gives an open set in the three-dimensional simplex of shares. Each claim persists at sufficiently close perturbed data by continuity. No equality between corresponding changes is imposed.

## Proof and replay

Start from the 16 regular roots of [finite.py](finite.py). One would suffice for a counterexample to finiteness. This test needs no assumption about the singular equal-share roots. Use the two free phase angles per column for columns 1–3 after dephasing. The common-displacement identity is used only to reconstruct starting points. All six angles θ vary independently thereafter.

Let H(θ,w) be the vector of actual squared overlaps for local parameters w=(a_0,b_0,…,a_3,b_3). For every regular starting point [drop.py](drop.py) encloses J=∂H/∂θ with determinant excluding zero. The implicit function theorem gives actual solutions H=L for all sufficiently nearby independent inputs. For an input variation solve

    J δθ = δL − (∂H/∂w) δw.

For each column change use δq_k=i q_k δθ_k + q_k δW_k/(2W_k), where W_k denotes its squared magnitude. The derivative of a squared overlap is twice the real part of its conjugate overlap times the overlap derivative. Integer interval root enclosures from finite.py feed 60-decimal-place mpmath interval arithmetic and Cramer's rule.

Remove the original row factors (8,√3,√5) by a constant invertible left scaling. Let M_i be the determinant after deleting column i of this rescaled matrix. Compute p_i=|M_i|²/Σ|M_j|², differentiating the determinants one column at a time and the quotient by the ordinary quotient rule. The common scale cancels.

* All 16 × 14 × 4 = 896 individual derivative intervals exclude zero.
* For each local two-parameter block a 2×2 minor of the first three share derivatives excludes zero.
* For every incident triple the 3×3 determinant for the first three shares excludes zero.

The inverse function theorem applied to the indicated output coordinates gives the stated dimensions. The finite collection of strict inequalities persists on a common open neighborhood, without needing symmetric data. No neighborhood radius is claimed.

Run python drop.py and python drop_control.py with assertions enabled, mpmath, NumPy and SciPy. The [control](drop_control.py) shares the starting boxes, solves the original six-angle equations on both sides of each change and computes shares by SVD. With steps 0.001 for L and 0.00001 for local inputs, 448 solves reproduced 896 derivatives with maximum relative discrepancy below 4.5×10^−8. The control is numerical corroboration.

## Scope

This is irredundancy under deletion from one specified input list. It does not establish a minimum across alternative descriptions, arbitrary encodings or all quantum states. Participation describes dependence coefficients, with no time, selection, optimization, interaction or occurrence probabilities assumed. Next ask whether an already retained collective invariant can replace a missing edge without encoding its value directly. Local isolation would require testing its variation along the released curve. Global finiteness also requires excluding other continuous components.