# Which fixed chart readers survive every legal correction?

A terminal chart has four basis states 11,12,21,22. Let O be any Hermitian observable on this four-dimensional space. An isometry V sends the nine input charts into terminals and an auxiliary record. The same chart reader works identically across candidate corrections if

    V† (O ⊗ I) V

is the same operator on all nine inputs for every candidate. Equality on arbitrary coherent inputs is essential. We allow complex amplitudes. Each singleton stays in place, each duplicated leaf c = 3 becomes a singleton, and terminal blanks stay fixed. The two exchanges act as in the [archived model](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L15-L55), except where a different tag action is expressly tested.

| Allowed family | Universal terminal observables | Real dimension |
|---|---|---:|
| Holder exchange fixes every tag | I and F and their real linear combinations | 2 |
| Same, with all balanced chart probabilities fixed | Span of I, F, D as proved in [the balanced analysis](BALANCED.md) | 3 |
| One fixed five-tag permutation action below, even at balance | Scalars | 1 |

F flips holder names on both output leaves. In all three cases the only universal observables diagonal in the ordinary terminal chart basis are scalars. A universal effect gives the same probability for each fixed input as the implementation varies. The result also applies effect by effect to a measurement with several outcomes. Particular inputs, including the fixed terminal blanks, can have more invariants.

## Fixed holder action, variable probabilities

Write J for the input holder exchange, flipping 1 and 2 and fixing c at each site. If the tag is unchanged by holder exchange, covariance gives (F ⊗ I)V = VJ and hence V†(F ⊗ I)V = J. This nonconstant invariant measures the product of the two local exchange signs. It requires coherent access to the singleton alternatives. It follows from the supplied representation of the symmetry. Isometry alone gives V†V = I.

**Necessity.** Three tags already suffice to rule out every additional invariant. Use 0 for blank and x,y for the tags interchanged by leaf exchange. For complex m,n with squared moduli summing to one send

    c1 → (m 11 + n 21) x
    c2 → (m 22 + n 12) x
    1c → (m 11 + n 12) y
    2c → (m 22 + n 21) y
    cc → [−conj(n)(11+22) + conj(m)(12+21)] (x+y)/2.

All four terminal inputs keep tag 0. Different single-duplicate columns have disjoint chart support or orthogonal tags. In the last column the two overlaps with each singly duplicated input cancel. Each map respects both exchanges. With real m = v, n = −u this is the archived lift. The complex witnesses test the broader symmetry and support assumptions.

Constancy of the c1 diagonal expectation as m,n vary requires the compression of O to span{11,21} to be scalar, since every unit vector in that subspace is tested. The other three single-duplicate columns give the other three edges of the square. Thus all four diagonals coincide and all one-leaf off-diagonal entries vanish. Only the opposite-corner entries z = O(11,22) and w = O(12,21), and their conjugates, remain. Compare the c1,c2 matrix element at (m,n) = (1,0) and (0,1). This forces z = conj(w). The 1c,2c comparison forces z = w. Hence only a real multiple of F can be added to the identity term.

## If the record itself can carry the holder sign

Set h = (1+2)/√2 and f = (1−2)/√2 in ket notation. Let A be the previous map at m = n = 1/√2. In a second map B the nonblank tags both acquire a minus sign under holder exchange while the blank is invariant. Leaf exchange still interchanges x and y. Take

    c1 → h1 x       c2 → −h2 x
    1c → 1h y       2c → −2h y
    cc → (fh x + hf y)/√2.

Orthogonality to the double-duplicate column follows from h orthogonal to f, separately in each tag. The sign acquired by each nonblank tag implements covariance. A and B agree on all 81 ordinary chart probabilities, counting impossible outcomes as zeros. The expectation of F on cc is +1 for A and −1 for B. The **joint** holder exchange still has expectation +1 in both. These examples change the tag action. The following construction keeps even that action fixed.

### One fixed permutation representation

Use five tags 0, xA, xB, yA, yB. Holder exchange H swaps A with B, leaf exchange L swaps x with y, and both fix the blank. Embed the two nonblank tags of A into the normalized sums of xA,xB and yA,yB. Embed those of B into the corresponding differences. Write A₊, B₋ for these embeddings. Keep all four terminal blanks fixed. On each nonterminal input define

    Vₚ = √(1−p) A₊ + √p B₋,     0 ≤ p ≤ 1.

The two nonterminal images occupy orthogonal tag subspaces. This proves isometry and preserves the ordinary probability table. Each map satisfies both fixed exchange symmetries and has a unitary extension exchanging its damaged blank inputs with their orthogonal images. On cc the chart expectation of F ranges over the entire interval [−1,1] as 1−2p. The joint reader is exactly conserved on every input since Vₚ†(F ⊗ H)Vₚ = J.

Even at fixed balance the [three candidates](BALANCED.md) reduce to scalars. Write D as the difference of the projectors onto (11−22)/√2 and (12−21)/√2. The cc diagonal of D vanishes at both endpoints, while F reverses. Thus any universally fixed combination aI+bF+dD has b = 0. Its c1,cc entry for D changes from 0 at A₊ to 1/2 at B₋, so d = 0 too. The five-tag class contains every three-tag holder-inert test by the same even embedding. This completes the necessity argument.

**Minimality for literal permutations fixing the blank.** For two commuting involutions on at most three nonblank labels, if H is nontrivial then L is the identity or H itself. The inputs c1 and 1c share only terminal 11. When L is identity their tag vectors there coincide. Orthogonality forbids a positive probability for that shared terminal. Similarly c1 and 2c share only 21, which rules out HL equal to identity. Both probabilities are positive at balance. Thus five is the smallest number of tags permitting a nontrivial holder permutation under these balanced conditions. This restriction concerns permutations. The sign action in B uses only three tags.

## Reproduction

[Script](invariants.py) · [Recorded results](invariants.txt). The script builds the 16-dimensional real Hermitian basis, stacks the real and imaginary parts of differences of pulled-back observables and computes rank at tolerance 10⁻¹⁰. The four probes (m,n) = (1,0), (0,1), (1,1)/√2 and (1,i)/√2 already give rank 14. The script verifies the ranks, the common fixed permutation action, the sign scan, unitarity of each extension and the permutation obstruction. The universal claims use the algebra above.
