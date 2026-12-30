# What can two ordinary row overlaps force?

**In a calibrated sector, two existing scalar overlap magnitudes can force partial rank loss. No individual one can.** Both signs of the surviving response order agree on all fifteen pairwise overlap magnitudes. These statements concern the specified six weighted rows and the data class below.

## Which relationships are fixed?

Use the [complex six-slot conventions](../intrinsic_relative_rank/README.md) and write A,R,U,C,V,S for its weighted rows, with C=A₃. Keep the 30 real-prior comparisons, seven scalar stocks, exact weighted Gram and exact signed K. Use logical coordinate rows e₁,e₂, a=9/14, b=5/14, g=a−b, D=diag(a,b), η=1/√3. Specify the following four full stocks, which are stronger than the scalar data.

    R†R = a e₁†e₁,    S†S = b e₂†e₂,    C†C = b e₁†e₁,    U†U + V†V = D.

No null matrix, designated normal or individual coefficient row is imposed. Source directions in these matrices are the eigendirections of D. Write H=3R/2+ηS and N=H†A.

First R=√a x e₁ and S=√b u e₂ with unit x,u. The signed equality

    K₂₁ = η(√b u†U₁ + √a V₂†x) = 2η√(ab)

uses the logical columns U₁,V₂. The stock D gives ‖U₁‖≤√a and ‖V₂‖≤√b. Both terms must reach their positive maxima. Thus U=√a u e₁ and V=√b x e₂, with phases fixed by K₂₁. Now K₁₁=a x†u=0, so x⊥u and both cross stocks vanish as matrices. The second prior harmonic (3S/2+ηR)†C has zero second column and zero traces against I,X, hence vanishes by the [effect differences](../sharp_silent_discrepancy/RIGIDITY.md). Therefore C=√b z e₁ for a unit z orthogonal to x,u. The logical Gram now gives P=A†A=diag(g,b), so A carries two independent directions in every admissible case.

## A criterion using only two ordinary magnitudes

For any other row T define O(T)=|Tr(T†A)|²/‖T‖², using the Frobenius norm. This squared projection of the flattened anchor onto a single existing row needs no phase. Put k=3√a/(2η√b), k²=243/20. The two zero traces of N against I,X give

    B has rows x†A and u†A, so B = [[p,q],[−kq,−kp]],
    N = (3√a/2) [[p,q],[−q,−p]].

Let r=O(R)=|p|² and t=O(V)=|q|². Then O(S)=k²r, O(U)=k²t, and O(C)=g−r−k²t. Because P−B†B=(z†A)†(z†A) has determinant zero, expansion gives

    L r + M t = gb + k² |p²−q²|²,     L=b+gk²,    M=g+bk².

It follows that Lr+Mt ≥ gb. Equality forces q=±p and r=t=v=gb/(L+M)=200/16569>0, hence rank N=1. Conversely rank N=1 gives equality. Thus the observed pair of squared projections r=t=v forces the rank pair (2,1). The same is true for the corresponding values of any two projections from different groups {R,S}, {U,V}, {C}, since they recover r,t. This classifies all the admissible data in this sector, including complex coefficients and arbitrary common pointer orientations.

This is a criterion from two separate row relationships. Imposing the minimum of their weighted sum would encode the desired conclusion. Neither the nominal stocks nor the real-prior tests alone require the two observed values.

## Attainment and the missing sign

For ε=±1 take p=√v, q=ε√v and z†A=(g,−ε b)/√a. One checks A†A=P. The other five rows span the two x components, the two u components and z e₁. Since z†A has nonzero second component, the stack has rank six. Both realizations give the same fifteen pairwise magnitudes among the six flattened rows, including exactly the same five O(T). Yet they lose opposite logical X eigenvectors. For a common designated normal z, the two readings J₀,J₁ are positive and the sign of J₁−J₀ is ε, by the opposite signs of the product of the two z amplitudes and the larger negative off-diagonal of the second real prior. This final check uses the diagnostic only for comparison.

## Why no single magnitude suffices

The only possible loss values are the ones just found. For each group one can preserve its loss value and realize rank equality at full stack rank. Set e=1/10000 and choose

| Group kept at its loss value | r | t |
|---|---:|---:|
| R,S | v | v+e |
| U,V | v+e | v |
| C | v+e | v−e/k² |

Each surplus F=Lr+Mt−gb is positive. Set p=√r and q=√(t−d)+i√d with d=[F/k²−(r−t)²]/(4r). Then k²|p²−q²|²=F. The second control equivalently puts the phase on p and exchanges r,t in the construction of d. In every case 0<d<t in the displayed convention. The residual Q=P−B†B has determinant zero and positive diagonal, so choose z†A=(√Q₁₁,Q₁₂/√Q₁₁). This completes the construction and gives rank six. The three examples can even match the corresponding individual complex scalar overlap up to a global phase on A. A global phase can always be chosen to match that one overlap exactly.

Run [overlaps.py](overlaps.py) with python3 -B and SymPy. It uses the sibling intrinsic_relative_rank/inherited.py. The [output](REPLAY.txt) includes its earlier controls. The five new cases each check all 30 original probabilities on the direct 27-dimensional effects, seven full stocks, exact Gram and K, second null, both anchor and comparison ranks, and full stack rank. The two loss cases also check all fifteen equal magnitudes and opposite strict response orderings.
