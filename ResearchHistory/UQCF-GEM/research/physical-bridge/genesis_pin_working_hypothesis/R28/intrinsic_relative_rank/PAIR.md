# Same designated readings with different relative ranks

The following two configurations have identical five other coefficient rows, identical individual anchor Grams, and identical amplitudes along the same designated normal. Their first harmonics have different ranks. This example uses the full model. It does not keep the four spectator rows at their identity values relative to the prescribed normal as in §5.6.80.7.

Use §5.6.80.6's constants and auxiliary pointer basis z,x,u. Write k²=243/20, α=1+k² and define

    e±=(x∓ku)/√α,   m=(kx+u)/√α,   δ=e+†e−=−223/263,
    c=−1/9,   B=√(1−c²),   L=δ B,   s*=2cL/(c²+L²).

In these auxiliary coordinates take R,U,V,S at the identity values and A₃=√b z eₓ. Give A₀ the following columns in the logical X eigenbasis, multiplied by √(a/2). For the real parameter 0≤s≤s* set

    C=√(1−s²),   θ=arccos(s/s*),   λ=(c−s exp(−iθ)L)/C,
    w+=C z+s exp(iθ)e+,     w−=λ z+B e−.

The actual coefficients in the physical z,x,u basis are the six rows expressed by the same fixed unitary with successive rows m†,z†,e+†. Thus the designated physical normal z reads the auxiliary m component. This defines a static family.

Because cos θ=s/s*, expansion gives |λ|²=c², so both columns w± have norm one and w+†w−=c. The resulting A₀†A₀=diag(a−b,b) in the original logical basis is independent of s. Hence the stock, Gram and signed conditions remain exact, as does the second complete null. The first harmonic N is off-diagonal in the X eigenbasis, since e± is perpendicular to H|±⟩ and both H columns are perpendicular to the auxiliary z. For the 15 effects indexed from zero, all entries with index 0 are diagonal except in effects 3 through 6, where only E₀₁ and E₀₅ contribute to its off-diagonal row and 2η E₀₁=3 E₀₅. Thus the 30 comparisons use A₀ only through its unchanged diagonal stock expectations and the vanishing two prior means of N. All 30 remain exact.

At s=0 only one of N's two off-diagonal entries is nonzero. Both are nonzero for every 0<s≤s*. The rank of A₀ is two throughout. The four spectator rows span the x,u pointer components, and in the auxiliary z component A₃ has two equal absolute column entries whereas A₀ has unequal ones since C≥(L²−c²)/(L²+c²)>|λ|. The full coefficient stack therefore has rank six throughout.

Finally m†w+=0 and m†w−=B m†e− independently of s. Thus the entire designated amplitude row is unchanged. Both diagnostic values coincide between configurations with and without relative rank loss. Their common values are positive and unequal between priors. The real endpoints λ=c and λ=−c are checked directly by `matched.py` using the inherited 27-dimensional embedding.
