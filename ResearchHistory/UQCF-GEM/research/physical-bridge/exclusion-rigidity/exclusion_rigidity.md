# Outside possibilities as constraints on existing quantum relationships

F16 / Q02–Q03 · 19 December 2026 Phoenix · Analytical deduction and exact controls · Independent review pending

## Scope

Continue [PR 414](https://github.com/proteinfoldingengine/WetLabEngine/pull/414) at 183ca7d795e4ea3957aac3280a01d8475370ca5d. A possible profile means trace pairings of a density matrix with all existing state differences. Outside means beyond the convex hull of the listed profiles. Unlisted does not mean proven physically absent. Positivity of a candidate state σ is equivalent to Tr(Xσ) ≥ 0 for every density X. Rank-one X suffice. This is a mathematical consistency condition. No X needs to be prepared, measured, independently instantiated or coupled. The constraint comes from the quantum positive cone, not from a causal influence of unrealized entities.

## Exact finite-family criterion

Take at least two distinct finite-dimensional states ρᵢ. Ask whether other normalized states on the same space can have differences α(ρᵢ−ρⱼ) for one common α>0. These are static comparisons of matrix families with identified coordinates. They do not hold just the scalar distances fixed. Define

    ε = min Σᵢ Tr(Eᵢρᵢ) over Eᵢ ≥ 0 with Σᵢ Eᵢ = I.

This is the standard state-exclusion semidefinite program with the equal-prior factor omitted. See [Bandyopadhyay et al.](https://doi.org/10.1103/PhysRevA.89.022336). Its dual is max Tr Y subject to Y ≤ ρᵢ for every i, with Y Hermitian and not required to be positive. Strong duality holds by strict feasibility (Eᵢ = I/n and Y = −I). Both optima are attained in finite dimensions. The positive common weight of PR 404 is a different optimization.

**The largest feasible scale is 1/(1−ε).** Indeed all candidates have the form σᵢ = α(ρᵢ−Y) with a common Hermitian Y and Tr Y = 1−1/α. Conversely the dual optimum yields such a family. The optimum is below one since trace one would force all ρᵢ to equal Y. It is nonnegative by Y=0.

Three statements are equivalent.

1. The only normalized positive family with exactly the same operator differences is the original one.
2. No common expansion α>1 is possible.
3. Positive matrices Eᵢ summing to I exist with Eᵢρᵢ=0 for every i.

For (3) write σᵢ=αρᵢ+H. Then ΣᵢTr(Eᵢσᵢ)=Tr H=1−α. Positivity gives α≤1. At equality each nonnegative trace vanishes, so Eᵢσᵢ=0 by positivity and EᵢH=0. Summing gives H=0. If (3) fails, ε>0 by compactness, and the dual supplies an expansion. Taking σᵢ/α+(1−1/α)τ for different densities τ then supplies distinct families with the original differences. This proves the equivalence. Zero common support is necessary for (3) but insufficient, as two distinct nonorthogonal pure states illustrate.

## Six-state calculation

The six normalized columns are (1,a,b)/√3 with a in {1,i,(3+4i)/5} and b in {i,−i}. Use the first four labels for the certificate and take the remaining E matrices zero. With X,Y the usual two-dimensional Pauli matrices, take T₁=I/2−(X−Y)/4 and Tᵢ=I/2+(X−Y)/4 where the subscript denotes the value of a. For each of those four columns write v=(1,a)ᵀ, stack I₂ above −v†/conjugate(b) to obtain L, and take E=L Tₐ L†/2. The replay verifies positivity, annihilation and ΣE=I exactly. The four normalized E profiles project to (−1/3,1/3) twice and (1/3,−1/3) twice in the coordinates of PR 414. Every original mixture has both coordinates nonnegative. All four witnesses therefore lie outside the original mixture profiles.

The same proof works for the mixed copies Mᵢ=ρᵢ⊗I₂/2 using Fᵢ=Eᵢ⊗I₂. These copies exclude a trivial explanation based only on purity. Their profile axes are the original axes tensored with I₂. Each pair separately admits a scale up to the reciprocal of its trace distance. For a traceless difference D with half trace norm d, use αD₊ and αD₋ and add the same positive remainder of trace 1−αd to both. The smallest pairwise scale ceiling is 3√2/4 ≈ 1.06066. Jointly it is exactly 1.

At α=101/100 try σᵢ=αMᵢ+(1−α)I₆/6. All have trace one and squared trace norm in the Hilbert–Schmidt sense Tr(σᵢ²)<1. Testing with any original mixture gives values in [49/900,151/300]. Each of the four matched normalized F witnesses gives −1/600. No other common offset can rescue this scale by the summed inequality. This is stronger than finding a defect in a particular proposal.

At α=1 a separate example subtracts diag(1,−1,0)⊗I₂/100 from every Mᵢ. It leaves all operator differences and all pairings against original mixtures unchanged. The unlisted direction (1,−1/2,−i/2), normalized as a projector and tensored with I₂/2, has projected coordinates (−2/3,0) and gives −1/200 on the first candidate. Thus the original mixture checks alone would miss the failure.

## Interpretation

For this family exact difference data determine the states uniquely by positivity. Consequently all pair commutators, participation patterns and nested contrasts are fixed under that condition. No principle requiring preservation of those data or exclusion of the identity transformation has been derived. The graphical projection locates witnesses, while the inequalities use full matrices. The result is not a claim about arbitrary increases of scalar distances, nor a general claim that all unlisted profiles are necessary tests. No priority claim is made.

Run python exclusion_rigidity.py with Python 3 and SymPy, assertions enabled. See exclusion_rigidity.txt. Run python exclusion_plot.py with Matplotlib and NumPy for the diagram.
