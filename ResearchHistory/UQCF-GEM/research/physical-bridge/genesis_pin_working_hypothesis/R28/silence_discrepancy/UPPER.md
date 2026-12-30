# A silent configuration with more than 97.97% of the signed contrast

This is an explicit upper bound for the minimum discrepancy in the inherited model. All fifteen probabilities on each of the two actual real priors, the logical Gram and both zero harmonics are exact. The only relaxed matrix condition is the signed contrast between the last two logical directions. Its failure is quantified below. The construction provides no positive lower bound in the unrestricted problem.

## Coordinates

Use the weighted rows of working R28 [276–278]. Each row is a three-by-two matrix, obtained from the unweighted row by multiplying on the right by the positive square root of D = diag(a,b). Write R,S,U,V for rows 1,5,2,4 respectively. The silent plane is the span of the first two pointer coordinates. The third coordinate is the designated silent direction, which can be named z by one common pointer permutation.

Set a = 9/14, b = 5/14, η = 1/√3, k = 3/(2η), τ = 2η√(ab). The target K has only its lower-left entry nonzero, equal to τ.

## Exact construction

Take the positive square roots in the following definitions.

    z = 2677/100000      h = −123/1000
    s = √z               r = √(a−z)
    t = kz/r             w = √(b−k²z−t²)
    e = t+ηr             T = τ+sh/2
    d = e²+w²            p = √(d(1−h²)−T²)
    q = (wT−ep)/d        l = (T−wq)/e = (eT+wp)/d

Here z is a scalar parameter. The four weighted rows are

    R = [[r,0],[0,s],[0,0]]       S = [[t,0],[0,−ks],[0,w]]
    U = [[0,0],[h,0],[0,0]]       V = [[0,l],[0,0],[q,0]].

The companion rational interval check certifies real radicands, positive denominators, 0.410 < w < 0.411, 0.013 < q < 0.014 and 0.992 < l < 0.993.

## Why the real tests agree

The squared Frobenius norms of R and S are a and b. Their cross trace is rt−ks² = 0. Also U†V = 0 and h²+l²+q² = 1 since l²+q² = (T²+p²)/d. Every Hermitian mean matrix in these four checks is diagonal. Thus its trace against σₓ is zero. Together with the trace values, these are the five required means on both priors after undoing the weights.

The projected harmonic (3R/2+ηS) has only the first row nonzero in the plane, since ηk = 3/2. Its rank there is exactly one. The signed matrix is

    K' = (R+ηS)†U + V†(S+ηR)
       = [[0,wq],[−sh/2+el,0]]
       = [[0,wq],[τ−wq,0]].

The error K'−K is real antisymmetric. Right and left unweighting scale it by 1/√(ab), preserving antisymmetry. Its trace against either symmetric real prior is zero. Hence the signed expectations also match on these priors, including the imaginary differences. This argument uses the effect decomposition in [272] and [276]. The full signed matrices still disagree.

## Remaining rows, null harmonics and logical Gram

Define the remaining weighted Gram by

    Q = 24D − 22(R†R+S†S) − 21η(R†S+S†R) − U†U − V†V.

This diagonal matrix has trace 1 and Q₁₁ = f = 2a−41z−22t²−h²−q², using 42ηrt = 63z. The rational interval check gives 0.00009351 < f < 0.00009352. Thus Q = diag(f,1−f) is positive, and its largest eigenvalue exceeds a.

Here is an explicit lift from [276]. Write b₁,b₂,b₃ for the pointer unit columns. Put

    c = √((a−f)/(1−2f))        m = √((b−f)/(1−2f))
    v₀ = (i√f m, √(1−f)c)ᵀ     v₃ = (i√f c, −√(1−f)m)ᵀ
    n = (3/2)w                 j = (η−3k/2)s
    R₀ = b₂ v₀†                R₃ = (n b₂−j b₃) v₃† / √(n²+j²).

Both rows are weighted. Since c²+m² = 1, the two squared lengths are a,b and the outer products sum to Q. Their purely imaginary off-diagonal entries have zero σₓ trace. The second row of 3R/2+ηS vanishes. The columns of 3S/2+ηR lie along b₁ and j b₂+n b₃. Hence (3R/2+ηS)†R₀ and (3S/2+ηR)†R₃ are both zero. The Gram now sums to 24D, and unweighting gives the original 24I. The rows R₀,R,U all lie in the silent plane, so the selected response is exactly zero. This supplies the remaining two means and the null harmonics used in the fifteen-probability reconstruction. No invertibility condition on the six-by-six coefficient matrix is assumed.

## Discrepancy

Let δ = wq/τ. The antisymmetric contrast ratio is 1−2δ, strictly between 0.97973096 and 0.97973097. The normalized squared Frobenius discrepancy is 2δ², strictly between 0.0002054169 and 0.0002054170. The unsquared ratio is √2 δ. These ratios agree for weighted and unweighted coordinates in this example because only the two off-diagonal entries occur. The contrast fraction is a signed-matrix comparison. The designated response itself stays zero.

The six rows even give an invertible coefficient matrix. In weighted coordinates U and R₀ span the two b₂ components. R then supplies b₁x and S supplies b₃u. Since j, c and f are nonzero, R₃ adds b₃x, and V adds b₁u. Right unweighting preserves rank. The independent numerical cross-check in crosscheck.py uses NumPy to reconstruct the 27-dimensional arrays. It supplements the exact proof.
