# Can an additional state relationship force partial loss?

In the calibrated six-slot model, **one additional ordinary state cannot force two directions down to one by fixing a complex cross mean**. This holds at every prescribed value with a nonempty set of rank-two anchor completions. Even many states cannot do it unless their off-diagonal coefficients determine the entire comparison. A different conclusion is possible for a particular directed complex functional. Its coefficient can be computed from the individual Grams, but requiring its extremal value would introduce a further premise.

## Domain and coordinates

Use the [anchor completion conditions](../intrinsic_relative_rank/README.md). Fix the other five rows and P=A†A of rank two, with A the first weighted anchor. Allow either choice regarding the second full null. The existing probabilities constrain N=H†A by Tr N=Tr(XN)=0 for H=3R/2+S/√3. The stock tests give equal diagonal entries of P and G=H†H in the eigenbasis of X. The calibrated model has rank H=2. The proof below only needs these facts, an ambient complex dimension of three, and the freedom to replace A subject to the two traces and P. It works with the optional requirement that the six flattened rows be independent whenever the specified set is nonempty.

Index the eigenvectors by 1,2. Write

    p=a/2,   g=Tr(G)/2,   c=P₁₂/p,   γ=G₁₂/g,   |c|,|γ|<1,
    N=[[0,n],[m,0]],   μ²=p det(G)/g,   R★²=μ²(1−|c|²)=det(P) det(G)/(p g).

Let hᵢ be the columns of H, z a unit vector spanning ker H†, and e₁,e₂ the unit vectors along h₂−γ h₁ and h₁−conj(γ) h₂ respectively. Their inner product is δ=−conj(γ). The columns wᵢ of A/√p have unit length, w₁†w₂=c, and hᵢ†wᵢ=0. Thus for real t,s in [0,1],

    w₁ = λ₁ z + t exp(iβ)e₁,      w₂ = λ₂ z + s exp(iα)e₂,
    |λ₁|²=1−t²,    |λ₂|²=1−s²,    φ=α−β,
    m=μ t exp(iβ),    n=μ s exp(iα).
    |c−δ t s exp(iφ)|² = (1−t²)(1−s²).                         (1)

The last equation suffices, since the phases of the two λ coefficients can realize any complex product of the given magnitude. N=0 is impossible as both wᵢ would lie on the same line. Thus partial loss is exactly one vanishing entry. The other entry then has magnitude R★.

## Ordinary state means

By a complex mean we mean Tr(BN), retaining both real components. A physical logical state after congruence by the inverse weight is Hermitian. Conversely every positive B can be congruenced back to a state up to known normalization. In this basis a Hermitian B has

    Tr(BN)=conj(b)n+b m,    b=B₁₂.

Every partial-loss completion has |Tr(BN)|=|b|R★. If b is nonzero, imposing a **vanishing** complex mean excludes partial loss. A tolerance below |b|R★ excludes it too. When b=0 the mean is identically zero. A single real quadrature is weaker and a zero value of that quadrature alone need not exclude loss.

Even prescribing a nonzero complex mean cannot force partial loss for one Hermitian B. The next section proves the stronger local assertion that every compatible partial-loss completion can be approached arbitrarily closely by rank-equal completions at that **same** complex mean. In particular the optional full-stack independence holds by continuity whenever it held at the starting point.

Any family of fixed Hermitian means reduces to the real span of the b coefficients. Dimension zero gives no restriction. Dimension one reduces to one mean. In dimension two, the two rows (conj(b),b) for independent b are invertible over the complex numbers, so the means recover both n and m. In this last case testing for partial loss is direct reconstruction of N. No new state comparison is implied by the original two priors.

## Why the coefficient matters

Consider any complex functional Fᵣ=n+r m. Start with a completion where m=0, n=n₀, |n₀|=R★. The opposite case follows on exchanging indices. Using (1) gives the exact identity

    (|Fᵣ|²−R★²)/μ² =
       (|r|²−1)t² + (1−|δ|²)t²s² + 2ts Re[(conj(r)+conj(c)δ) exp(iφ)].   (2)

If r differs from cγ, the complex coefficient in the last term is nonzero. Near t=0 solve (1) together with the right side of (2) divided by t set to zero, using the continuous polynomial extension of that quotient. At t=0 put s=√(1−|c|²)>0 and choose φ so the real part in (2) vanishes. For the difference of the two sides in (1) the s derivative is 2s and the φ derivative is zero. For the divided equation the φ derivative is nonzero at this simple zero. The implicit function theorem supplies real s(t),φ(t) at small positive t. Equation (1) itself ensures s≤1.

Choose the common phase by exp(iβ)=n₀/[μ(s exp(iφ)+rt)]. This has unit modulus and gives exactly Fᵣ=n₀. Choose λ₁ with its starting phase and modulus √(1−t²), then λ₂=(c−δts exp(iφ))/conj(λ₁). These completions converge to the chosen starting one, and n,m are both nonzero. This covers every Hermitian mean with b≠0 because r=b/conj(b) has unit modulus. When b=0 one may fix any extra Hermitian mean at its value on the starting completion and use the same path.

At the unique exceptional coefficient r=cγ, (2) yields

    R★²−|n+cγ m|² =
       |m|² [(1−|γ|²)(1−|n|²/μ²)+|γ|²(1−|c|²)].                   (3)

If γ≠0 the bracket is positive. If γ=0 and c≠0, (1) precludes |n|=μ, again giving positivity. Thus unless c=γ=0, equality in (3) forces m=0 and is attained by every such completion. At c=γ=0, keeping s=1 and increasing t from zero preserves n and the fixed Grams, so the exception no longer selects loss. The degenerate case is a statement about the coordinate argument and need not be realized in the calibrated model.

The remaining functional with zero coefficient of n is proportional to m itself. Setting a nontrivial such functional to zero directly supplies the vanished entry. More generally, for a nonempty set with rank-two A, a family of **homogeneous** complex equations Tr(CN)=0 forces loss exactly when the projected coefficient span of (C₂₁,C₁₂) is one coordinate axis. A zero span leaves both statuses available. A line with both entries nonzero excludes loss. A two-dimensional span makes the set empty. A family closed under adjoints cannot single out one axis by homogeneous equations.

Under a phase change of the basis vectors, c,γ,n acquire the same phase and m the inverse. Thus the modulus in (3) is independent of the basis phases. Exchanging the two directions supplies the complementary bound. The coefficients come from the given relationships. Their values do not require the bound to be attained. These algebraic alternatives describe static configurations, without an operation or temporal process.

## Exact control with one additional state and both readings fixed

[check_means.py](check_means.py) uses the [earlier full-rank pair](../intrinsic_relative_rank/PAIR.md). In that pair n is the same positive number and m is respectively zero or a positive multiple v of n, with 0<v<2. Choose a unit complex number b₀ with Re(b₀²)=−v/2. The Hermitian projector with diagonal 1/2 and upper entry b₀/2 is a pure logical state in these coordinates. Undoing the weighting and normalizing gives a physical logical state. Multiplying the second candidate’s first anchor by conj(1+v b₀²), which has unit modulus, matches this state's **nonzero full complex cross mean** exactly. It preserves the common Gram, all 30 original probabilities, all five other rows, both original designated responses and stack rank six. This tests only one added cross mean. Other observables on the new state are unrestricted.

Run python3 -B check_means.py with SymPy from this directory. The sibling matched.py and inherited.py verifiers report their original cases before the new phase-adjusted checks. The [output](REPLAY.txt) gives R★²=900/12887 and cγ=−223/2367, with strict gap in (3) for the rank-equal case. The proof for arbitrary phases and all compatible fixed rows is analytical.
