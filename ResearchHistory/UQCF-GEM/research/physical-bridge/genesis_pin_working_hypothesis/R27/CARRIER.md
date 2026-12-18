# A spectral consequence independent of the phase carrier

F16 / Q01-R27-CARRIER (proposed) · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination PR #284 · author proof, independent review pending. Depends on [Q01-R27-ONE](https://github.com/proteinfoldingengine/WetLabEngine/blob/b36bfab30976cd3b70031903fef34f6a4a29c6c6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/ONE_PHASE.md). [Cyclic invariant background](https://arxiv.org/abs/2109.10006).

## Premises and question

Keep the exact six R27 pair probabilities and one signed loop t=atan(1/136) on 012 in complex quantum mechanics. Give no phase on another loop. Does any consequence survive forgetting which neighboring triangle carries a positive orientation? Compare static configurations. No temporal process, measurement, extra system, rank cap or external phase frame. Four jointly represented rays and their incidence are supplied. A physical implementation of their joint availability is open.

Write g_ij=⟨i|j⟩. Take g01=r=31/36, g02=a=√530/24, g03=b=√3490/72 positive by rephasing. Then g12=b exp(it), g13=a exp(ix), g23=r exp(iy). For Pk the ray projectors, define Π as projection onto span(0,3), Ck=ΠPkΠ there and S=C1+C2. Rays 0 and 3 are the common pair of the two candidate triangles, identified by their incidence. Compression is mathematical restriction without a physical access assumption. Keeping S forgets the split between C1 and C2.

The predecessor proved h sin x − j sin y ≥ δ/2, h,j>0, δ>0, from Gram positivity (use its h=W−U, j=W−V, δ=q(0,0)−1). The scripts import the exact coefficients. Here are two consequences and a limit.

## 1. A carrier-blind spectral deficit

Let D be the sum of determinants of the Gram submatrices on 013 and 023. Each determinant is the product of the three eigenvalues of that triple's Gram matrix. With D0=2(1−r²−a²−b²+2rab),

    D0−D = 2rab(2−cos x−cos y)
         = 2b(2ar−Re ⟨0|S|3⟩)
         ≥ rab (sin² x + sin² y)
         ≥ rab δ²/[4(h²+j²)] = 3.468700007616… × 10⁻⁹.

The equalities use the three-ray determinant formula and projection. The inequalities use 2(1−cos x) ≥ sin² x and Cauchy–Schwarz. The second equality uses the positive g03 convention, equivalently contract with g30 for an invariant expression. Thus even the sum retains a strict deficit. No signed input triangle determinant enters the statistic. D0 is attainable with the same six pair probabilities at the predecessor's lower threshold t*, including a nonzero retained phase. It is inadmissible at t. This is a one-way implication. A deficit alone does not diagnose t or its sign. Exact single-carrier examples (x,y)=(t,0),(0,−t) have the same deficit 0.00003664128337216. The lower bound is conservative.

## 2. How much orientation survives if both relationships remain identifiable?

Align only rays 0,3 in the two configurations by the canonical basis |0⟩, (|3⟩−b|0⟩)/√(1−b²). This fixes their span up to common phase and uses no alignment outside it. The off-diagonal imaginary parts of C1,C2 are ar times sin x,sin y respectively divided by √(1−b²). Compare ANY admissible +t completion with ANY −t completion. Complex conjugation sends the latter to a +t completion, so subtracting the two signed inequalities forces at least one sine difference of absolute size ≥ δ/(h+j). For Hermitian 2×2 matrices half the trace norm dominates the magnitude of the imaginary off-diagonal entry (pair with Pauli Y in the trace norm duality). Therefore

    max over k=1,2 of ½ ||Ck(+)−Ck(−)||₁ ≥ ar δ / [(h+j)√(1−b²)] ≥ 0.0001639611554.

The larger 0k overlap identifies ray 2 intrinsically. The bound needs no prediction of which term differs. These are unnormalized compressions, so the number is a matrix separation, not a success probability. The sign comparison uses ordinary complex-linear equivalence. Identifying antiunitary conjugates would remove that meaning of handedness.

## 3. Cancellation control

Take x=t,y=−t, an exact positive definite completion. In the same basis the imaginary parts cancel in S. Thus S is identical under full conjugation even though the split matrices differ and D0−D is positive. This persists at rank three. Increase x=−y from t toward π. The determinant becomes negative by the Schur test since a neighboring triple becomes indefinite. At the crossing the fixed leading block remains positive definite, hence rank three. The sum stays real throughout. All individual ray spectra and pairwise probabilities also fail to identify the sign. No native readout, forced state change, additional independent conservation law or initiation follows. Identity remains admissible.

## Reproduction

Run python carrier.py and python carrier_numeric.py alongside one_phase.py. Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. Seed 2719. Exact checks verify bounds, determinant identities on witnesses, and cancellation. Separately 493 feasible samples among 4,000 random pairs passed rephased 9D coordinate checks, compared in reverse sample order with conjugation. Rank-three cancellation at x≈0.01586385983. Controls support the implementation. The inequalities follow analytically.

Next test whether an existing participant has access to a sign-sensitive combination fixed by its own algebra, without adding a decoder or retaining individual labels. A pair of opposite completions identical on that entire algebra defeats guaranteed sign access.