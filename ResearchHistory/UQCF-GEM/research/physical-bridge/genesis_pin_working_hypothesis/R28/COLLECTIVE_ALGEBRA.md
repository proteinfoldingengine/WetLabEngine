# Does one smaller structure suffice for every distinction?

F16 / Q02-R28-COLLECTIVE-ALGEBRA · [Initial triangle scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/54660b0bdb9bc4e0de8bab5a936a29799763f70f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/COLLECTIVE_ALGEBRA_SCOPE.md) · [Archived pointer Λ and coordinates](https://github.com/proteinfoldingengine/WetLabEngine/blob/0eae550d1856e73fbb347e1e0a2d50fb13bb2e0a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SILENT_RETENTION.md) · [Triangle checks](collective_algebra.py) · [Replay](COLLECTIVE_ALGEBRA_REPLAY.txt) · [Linear extension checks](collective_linear.py) · [Replay](COLLECTIVE_LINEAR_REPLAY.txt)

## Quantifiers

For a difference D of two normalized pointer states and a real subspace S of Hermitian 3 by 3 matrices containing I, define T_S(D)=max Tr(ED) over E in S with 0≤E≤I. This is a static comparison of restricted distinguishability. No implementation or specific measurement is required. T denotes full trace distance. A unital complex *-subalgebra uses its Hermitian part. We compare all such structures, including every change of basis. The archived family and the meaning of smaller are premises.

Every individual D attains T in the span of I and its positive spectral projector, even a commutative algebra. Thus no single pair beats every smaller structure. We prove instead that every fixed proper structure in the specified class loses on some pair. For the linear class we even give a finite certificate without product closure. Arbitrary subsets with full span remain outside this conclusion. For instance the set of all projections suffices for every pair. This is neither a comparison of one collective measurement with local measurements nor a demand that any measurement occur.

If D is invertible with positive projector P and least absolute eigenvalue m, every effect E loses at least m‖P−E‖²_HS. Indeed the loss is at least m Tr(P(I−E)+(I−P)E), and E²≤E. This is the equal-prior spectral test argument. For background compare [Jenčová on sufficient subalgebras](https://arxiv.org/abs/0810.4045), which studies different testing quantifiers.

## Three states intrinsic to the existing labels

Each rank-one label effect Fᵢ=U†[i]U has a unique normalized logical state I₂−Fᵢ/Tr Fᵢ making that label impossible. Their pointer images ρ₁,ρ₂,ρ₃ have one zero row and column each. The remaining principal blocks in increasing coordinate order are respectively

    (3 −1 / −1 1)/4,   (2 −1 / −1 1)/3,   (2 −2 / −2 3)/5.

These possibilities belong to the mathematical input family. No new preparation is inferred. Set A=ρ₃−ρ₁, B=ρ₃−ρ₂, C=ρ₂−ρ₁. A and B each have one positive eigenvalue and absolute gaps above 0.07. Write P,Q for their positive projectors. C has eigenvalues ±7/√72 and zero. Write H,K for its positive and negative projectors.

The triangle verifier certifies

    0.57 < Tr(PQ) < 0.60,
    P+Q+H > 0.006 I,    P+Q+K > 0.0008 I.

It brackets the roots of the characteristic cubics and uses rational unit-ray projectors with residual norm below 10⁻⁹ at spectral parameters above 0.6. Since other eigenvalues are nonpositive, projection onto the other eigenspaces has norm below 10⁻⁸. This also bounds rank-one projector operator-norm error. The rational trace overlap is between 0.58 and 0.59. Sylvester minors include 3×10⁻⁸ slack for the frame bounds.

Every proper unital complex *-subalgebra on three dimensions has a common reducing ray h by [Burnside's theorem](https://joelshapiro.org/Pubvit/Downloads/BurnsideThm/burnside.html) and adjoint closure. Write R=[h]. Suppose every edge loses at most 10⁻⁶. For p=Tr(RP), any admissible E commutes with R, so ‖P−E‖²_HS≥2p(1−p) from the off-block entries. Thus p or 1−p is below 1/50000, and likewise for Q. Neither can be near one, since then R is within √(1/50000) in operator norm of that projector and the other overlap is near Tr(PQ). Hence both are below 1/50000.

Now Tr(RH)>0.006−2/50000 and Tr(RK)>0.0008−2/50000. For unit eigenvectors h₊,h₋ of C set a=1−⟨h₊|E|h₊⟩, b=⟨h₋|E|h₋⟩. Insert I=(I−E)+E in ⟨h₊|R|h₋⟩ and commute E past R. Its modulus is at most √a+√b. Thus the C loss is at least (7/√72) Tr(RH)Tr(RK)/2 >10⁻⁶. This contradicts the assumption even allowing arbitrary kernel decisions.

Any two qutrit comparisons fit a proper algebra. Orient each nonzero difference to have a rank-one positive projector, then use a common ray perpendicular to both and its block algebra. The triangle is minimal for this class. Its three effects and I alone do fit a proper linear space.

## Extension found after the triangle test, without product closure

In [232] coordinates choose eight witnesses (a,b,h) listed in collective_linear.py. Form M with diagonal h,−h and upper entry √11(a+ib). Put N²=h²+11(a²+b²). The states (I₂±M/N)/2 are orthogonal logical alternatives. Their pointer difference is D/N with D=Λ(M), reversing signs when necessary for positive determinant. These witnesses were selected by numerical rank exploration within the full input family. The exact proof does not require a preferred set of tests.

The normalized differences have operator norm at most one and absolute determinant above 1/200, so all absolute eigenvalues exceed 1/200. Their rank-one positive projectors Pᵢ give eight traceless matrices Pᵢ−I/3. The second verifier constructs rational complex ray approximants by an adjugate column with residual norm below 10⁻¹⁰ at a parameter above 1/2 for D. All other eigenvalues are negative. Each projector has Hilbert-Schmidt error below 10⁻⁹ by the preceding projection estimate with factor √2. Each centered Gram entry changes by less than 10⁻⁸. The rational Gram matrix exceeds I₈/5000 by leading principal minors. Hence its exact counterpart exceeds (1/5000−8×10⁻⁸) I₈.

For any proper S take a unit Hermitian Hilbert-Schmidt normal Z. It is traceless. The centered projectors span the eight-dimensional traceless space. The frame operator and Gram matrix have the same eigenvalues there, so Σ |Tr(ZPᵢ)|² > 1/5000−8×10⁻⁸. At least one term exceeds this divided by eight. That term lower bounds ‖Pᵢ−E‖²_HS for any E in S. Thus some loss exceeds 10⁻⁷. With seven or fewer comparisons the span of I and one optimizer per pair is always proper. Eight is minimal in number of comparisons for this class. The loss bounds are conservative.

## Boundary for the thesis

Both obstructions persist on the pointer of [232]'s silent product realization. In the larger pointer-carrier space the pointer alone then retains all distances. Consequently internal irreducibility of the pointer family does not imply any joint advantage over that pointer, select a physical partition, or force participation. No priority or experimental claim.
