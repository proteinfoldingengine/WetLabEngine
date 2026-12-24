# Exact attainment and the aligned lower bound

We use the [six-slot conventions](../silence_discrepancy/README.md). Write F = S/√3 and Z = V/√3. Use logical unit columns e₁,e₂ and pointer unit columns b₁,b₂,b₃. The silent plane has basis b₁,b₂ and orthogonal projector P. In this file **aligned** means P(3R/2 + F)e₂ = 0, the angle t = 0 in the general proof. Only the example is real. The bound includes complex rows.

## Which number is specified?

Let (x,y,j,w,h,d,q,l,c,B,α,u,r,L,m,n,τ) be the unique real zero of the 17 polynomials `f` in [root.py](root.py) in the closed infinity-norm box of radius 10⁻³⁵ around its listed rational center. Here τ = √15/7 and the scalar l denotes the entry of Z. The first seven equations give feasibility of the four rows below. The next nine specify null vectors of three quadratic forms. The last fixes τ² and the box selects the positive sign. Define

    k = (x+j)c − 7yd/2 + 3wq
    d★ = √2 k / τ.

The rational check gives 0.014280793882093905663343718312 < d★ < 0.014280793882093905663343718313. The defining equations specify the value exactly.

**Existence check.** For center v₀ and Jacobian J, take A = J(v₀)⁻¹ over the rationals. The map v ↦ v − A f(v) moves v₀ by less than 10⁻⁴⁶ in the infinity norm. Each polynomial has degree at most two. If M is the maximum sum of absolute Hessian entries of any one polynomial, the induced infinity norm of I − A J(v) on the box is at most ‖A‖∞ M 10⁻³⁵ < 10⁻²⁷. Thus the map sends the closed box into itself and is a contraction. Its unique fixed point is a zero since A is invertible. All subsequent strict sign checks use rational intervals containing that same zero. The null equalities are polynomial identities at the zero. No sign test is made on a numerical near-zero eigenvalue.

## A silent realization

Use these weighted rows, with each displayed pair denoting two columns.

    R = [ x b₁,          y b₂ ]
    F = [ j b₁, −3y b₂/2 + w b₃ ]
    U = [ h b₂,          c b₁ ]
    Z = [ d b₂ + q b₃,   l b₁ ].

Let a = 9/14, b = 5/14, D = diag(a,b) and η = 1/√3. Set J₂ = (η − 9√3/4)y and N₂ = 3√3 w/2. Take

    A₀ = √a b₂ e₂†
    A₃ = √b (N₂ b₂ − J₂ b₃) e₂† / √(N₂²+J₂²).

These rows satisfy both full nulls. The first harmonic 3R/2+F has only a b₁ component in the plane. The second harmonic 3S/2+ηR has columns along b₁ and J₂ b₂ + N₂ b₃. The rows A₀,R,U have no b₃ component, so the response vanishes.

The first three equations of `f` give ‖R‖² = a, ‖S‖² = b, and Tr(R†S) = 0. Equations four and five give ‖U‖² + ‖V‖² = 1 and Tr(U†V) = 0. The two anchor stocks have traces a,b. All seven Hermitian stock matrices are diagonal, so their swap traces vanish. The specified signed matrix is

    K = (R+F)†U + Z†(R+3F) = [[0,k],[−yh/2+(x+3j)l,0]].

Equation six says that the off-diagonal entries sum to τ. Thus both the trace and the swap trace of K − τ e₂ e₁† vanish, exactly as required by the original two real priors.

For W = 22R†R + 66F†F + 21(R†F+F†R) and G = U†U + 3Z†Z, the residual 24D − W − G is diagonal of trace one. Its first entry is 2a − 41y² − 66j² − h² − 3d² − 3q² = 0 by equation seven. The remaining e₂ e₂† equals A₀†A₀ + A₃†A₃. This verifies the full Gram and completes the silent realization with signed error d★. Its six flattened rows span five dimensions. In particular the attained example is admissible in the domain of §5.6.80.1, which allows deficient rank.

## An aligned certificate

Use 0 < B < 1 and r > 0 from the same root. In any aligned silent configuration consider the real expression

    L ‖R‖² + m ‖F‖² + 2n Re Tr(R†F)
      + α Tr G + 2u Re Tr(U†Z) + r (W+G)₁₁
      − 2 Re (K₂₁ + B K₁₂).

It is nonnegative. To see this, separate pointer coordinates. Inside the plane F₂ = −3R₂/2. For each such coordinate the respective columns of variables (R₁,F₁,U₂,Z₂) and (R₂,U₁,Z₁) have Hermitian forms with real matrices

    H₁ = [[L+22r, n+21r, −B, −1],
          [n+21r, m+66r, −B, −3],
          [−B,    −B,     α,  u],
          [−1,    −3,     u, 3α]]

    H₂ = [[L+9m/4−3n, 1/2, 7B/2],
          [1/2,       α+r, u],
          [7B/2,      u,   3(α+r)]].

Outside the plane R and U vanish. The forms on (F₂,Z₁) and (F₁,Z₂) are

    H₃ = [[m, −3B], [−3B, 3(α+r)]]
    H₄ = [[m+66r, −3], [−3, 3α]].

Equations eight through sixteen give H₁(x,j,c,l)ᵀ = 0, H₂(y,h,d)ᵀ = 0 and H₃(w,q)ᵀ = 0. In each case the first component is positive. The matrix after deletion of its first row and column is positive definite by exact interval checks on all leading minors. Thus each form is positive semidefinite with one-dimensional kernel, since any vector can be shifted by a kernel vector to make its first component zero. H₄ is positive definite by the same minor check. These statements hold for complex variables as well.

The stock constraints make both real cross traces zero. The positive anchor terms imply (W+G)₁₁ ≤ 24a. Consequently

    2 Re(K₂₁ + B K₁₂) ≤ L a + m b/3 + α + 24 a r.

The example saturates every inequality, including the Gram bound, so the right side equals 2τ − 2(1−B)k. The signed mean tests give K₂₁ + K₁₂ = τ as a complex equality. Hence Re K₁₂ ≥ k > 0. The two opposite off-diagonal errors alone contribute at least 2k² to the squared Frobenius norm. This proves the aligned lower bound d★, with equality at the example. The angular argument is needed to extend the claim to all silent configurations.

Run `python3 -B root.py` with assertions enabled. The check requires SymPy and uses rational arithmetic throughout.
