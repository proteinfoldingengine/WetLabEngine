# When do existing relationships force relative rank loss?

**F16/Q02-R28-INTRINSIC-RELATIVE-RANK · working R28 §5.6.80.8 · 24 December 2026 UTC.** Conditional finite-dimensional mathematics. See the [scope record](SCOPE.md). The review record is separate.

The 30 comparisons alone leave the answer open even after fixing the full signed target and global preservation. With the five other rows and the entire first anchor Gram also fixed, there is a sharp answer. **Among nonempty sets of completions, loss is forced exactly when that anchor Gram has rank one.** Every rank-two case permits both statuses. This concerns what follows from these data, without treating the missing cross relation itself as supplied.

The [three examples](TRIPLET.md) agree on all seven full stock matrices. One gives silence and the other two give opposite positive response orderings. The [continuous example](PAIR.md) keeps even the two designated readings fixed while the relative ranks differ.

## 1. Domain and what the original comparisons actually retain

Use the [weighted six-slot conventions](../silence_discrepancy/README.md) of [276–278] and working §§5.6.80.1–7, with complex 3 by 2 rows A=A₀,R,U,A₃,V,S, a=9/14, b=5/14, D=diag(a,b), η=1/√3, X the logical swap. Retain the 30 real-prior probabilities, scalar stock tests, exact signed K and weighted Gram T=24D. Drop the first full null. One may keep the second full null or omit it. Fix R,U,A₃,V,S and P=A†A to their values in any compatible realization. These are stronger data than the original scalar tests. Do not constrain the diagnostic, unknown cross matrix, or any additional operation.

Set H=3R/2+ηS and N=H†A. The question is whether rank N < rank A in **every** allowed completion. The whitened priors are I−2X/√15 and I−2X/√5. In the [direct 27D embedding](inherited.py) each of the fifteen effects E has E₀₂=E₀₃=E₀₄=0 and 2η E₀₁=3 E₀₅. The only nonzero E₀₁ are 3/4 times 1,−1,i,−i for indices 3–6 (zero based). Subtracting each opposite pair isolates the real or imaginary part of the first harmonic mean. The identity means vanish. Thus all dependence on A beyond P is exactly

    Tr N = Tr(XN) = 0.

The Gram has no mixed terms involving A. The other tests are fixed by P and the five rows. This also proves sufficiency of the two trace equations for replacements in a nonempty set. The [verifier](verify.py) checks the coefficients and both opposite pairs.

## 2. An intrinsic criterion and a uniform consequence

Let v± be the X eigenvectors, determined up to labeling and phase by the two whitened priors. Write h±=Hv±. Both diagonal entries of N vanish in this basis, so h±†Av±=0. Moreover Tr P=a and Tr(XP)=0 give **‖Av±‖²=a/2=9/28**. A singular off-diagonal two by two matrix kills one of the coordinate vectors. Its image under A is nonzero. Conversely rank loss implies singularity. We have proved

    rank N < rank A   iff   det N=0   iff   Tr M + |Tr(XM)| = a,
    M=A†Y A,   Y the projector onto ker H†.

The last expression on the left of the equality is twice the larger of ‖YAv±‖² and never exceeds a. No designated pointer normal occurs. This saturation describes a particular configuration. Assuming saturation without deriving it would already select loss.

**Correction to an open possibility.** In every loss case, β=‖A restricted to ker N‖op ≥ √(9/28)>1/2. For nonzero singular N equality holds. Hence cβ=1 in the [relative rank estimate](../relative_anchor_rank/README.md). The suspected β→0 limit cannot occur under these stock and comparison constraints, even when all five other rows vary. At exact Gram, s>1/3000 and J_B>17/233280000000 for each supplied prior. Here s is the norm of the components of A,R,U outside the specified plane. The J bound is a conservative probability floor. The sharper fixed-identity-spectator s²≥41/126 in [§5.6.80.7](../fixed_spectator_sharp_floor/README.md) has extra hypotheses. No extension of that sharp constant is claimed.

## 3. Why the harmonic H must have two columns of independent information

Use the [five rational certificates](../silence_discrepancy/README.md) of §5.6.80.1, §§2–4 of that proof. Their rank argument only needs a logical unit p with (3R/2+ηS)p=0 when the projection there is taken to be the identity. If rank H≤1, take such a p and use all three pointer coordinates as the retained space. No physical silent configuration is being assumed. For clarity, put F=ηS and choose the other logical vector h as in that proof. Fp=−3Rp/2 on **every** coordinate. For v=‖Rp‖² the zero cross trace gives Re⟨Rh,Fh⟩=3v/2. With W=22R†R+66F†F+21(R†F+F†R), the exact Gram gives

    24 h†D h ≥ h†W h = 22a + 41v + 66‖Fh‖².

Thus the same angular parameter satisfies 0≤t≤√(3/13)<1/2, with arbitrary complex phase. Use C=R+F and E=(R+3F)/√3, so K=C†U+V†E. Each of the three pointer coordinates obeys the certificate's retained-coordinate matrix inequality on (R_h,F_h,R_p). Sum those three inequalities with the same multipliers. There is no discarded coordinate term. The square completions use only Tr(U†U+V†V)=1 and W+U†U+V†V≤24D in the original coordinates. No dimension factor enters the trace constraints. At K=K★ the resulting inequality requires the old gap polynomial g(t)≤0 (even using the smaller τ₀). [certificate.py](certificate.py) proves g>0 on the entire interval using exact rational arithmetic. Contradiction. This application uses none of the old rank hypothesis on A or the full null. A singular H would itself force loss by §2, but is excluded here.

## 4. Classification of all anchor completions

If rank P=1 then rank A=1 and N is singular, so §2 forces loss, in fact N=0. The inherited identity is a realized example. Rank zero contradicts Tr P=a. For rank P=2 set c=2v+†Pv−/a, so |c|<1. The normalized columns w±=Av±/√(a/2) must be unit vectors with w+†w−=c and h±†w±=0. These are all the requirements on A.

Choose unit z in ker H†, and unit e± in ran H orthogonal to h± respectively. Each e± has nonzero pairing with the opposite h because H has rank two. Let δ=e+†e−. For real 0≤t<√(1−|c|²), put C=√(1−t²) and

    w+=Cz+t e+,       w−=λz+ρ e−,       λ=(c−tδρ)/C,
    (C²+t²|δ|²)ρ² − 2t Re(conj(c)δ)ρ + |c|²−C² = 0.

Take the positive root, which exists uniquely and continuously since the constant is negative. These columns have exactly the required norms, overlap and orthogonalities. At t=0 only one off-diagonal entry of N survives. At every t>0 both survive. Thus the same P and five rows permit loss and equality arbitrarily close together. The parameter indexes static alternatives.

**If the six flattened rows must be independent**, suppose one such completion exists. The five fixed rows span a five-dimensional complex subspace. The four loss pairs

    (z,cz ± √(1−|c|²)e−),     (conj(c)z ± √(1−|c|²)e+,z)

span the four-dimensional linear space of pairs satisfying the two orthogonalities. Differences give the two e directions, and the two z coefficient pairs have determinant 1−|c|². At least one pair lies outside the five-row span because an admissible independent completion exists. Apply the construction there, adjusting the sign of e or exchanging the columns and conjugating c. Independence persists in a neighborhood. This proves the classification also within the full-stack domain. Both P and H†H are determined by the seven full stock matrices, and replacing A alone fixes all seven.

## 5. Tests, limitations and next question

Run `python3 -B verify.py` here with assertions enabled (Python 3.12.16, SymPy 1.14.0). [Output](REPLAY.txt) includes the earlier embedded controls, [triplet](triplet.py), [same readings](matched.py) and a rejected anchor phase flip. Files inherited.py and certificate.py are byte copies of the [direct tests](../fixed_spectator_sharp_floor/inherited.py) and [lower certificate](../silence_discrepancy/lower.py) at parent c80b1a35c212d9d915b468b3f944d2a69dc5f8d1. The analytic arguments cover arbitrary complex completions. The replay checks particular cases and the certificate polynomials.

An admissible rank-two P with only one possible rank status, or a loss case with β²<9/28, would refute the corresponding claim. The scalar observations alone do not force a pure anchor. No selected transformation, receiver, temporal step, causal signal or empirical occurrence follows. The remaining question is whether some independently justified existing relation fixes an anchor's support or excludes the second completion without inserting the overlap equality itself.
