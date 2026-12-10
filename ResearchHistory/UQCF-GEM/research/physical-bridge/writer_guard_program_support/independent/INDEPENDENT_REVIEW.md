# Independent review of writer-state support and exact programming

December 10, 2026. Separate GPT task, same model lineage; not external review.

## Verdict

The conditional spectral-identification calculation and the exact sharp-measurement programming argument in [PR272 comment 7604073151](https://github.com/proteinfoldingengine/WetLabEngine/pull/272#issuecomment-7604073151) are sound at their stated operational scope. Its assertion that positive logical populations and positive partial dephasing imply full support on the six-dimensional exclusion space is false.

The correction need not discard the programming conclusion. For the explicitly defined common record-coordinate phase gauges `V_theta = (D_theta tensor I) V`, with the same logical state H, every positive-dephasing program has the same support. That suffices to rule out deterministic exact finite-copy programming for distinct guards. Full support is unnecessary. If “phase-gauged” is intended to include independent phases on the six nonzero entries of V, this conclusion requires a separate nonorthogonality premise; an exact control below has orthogonal programs.

This is a correction to an unreviewed follow-up comment. It does not identify an error in the separately reviewed PR272 frozen producer-boundary theorem. No source-native producer or initiation rule is established.

## 1. Exact support criterion

Use record-first ordering. The original writer is

\[
V|j\rangle=r_j\otimes|j\rangle,
\qquad
r_j=\frac{1}{\sqrt2}\sum_{i\ne j}|i\rangle,
\qquad
Y=VHV^\dagger,
\]

with a positive semidefinite qutrit density matrix H. Let Q project onto the six off-diagonal coordinate states, and let `Delta_R` remove coherences between different record coordinates. Set

\[
D=\Delta_R(Y),\qquad Z_p=(1-p)Y+pD.
\]

For each record coordinate i, D has one two-dimensional block, equal to `H[not i,not i]/2`. A phase-gauged writer changes that block by a diagonal unitary conjugation, so its rank is unchanged. Consequently,

\[
\operatorname{rank}D=\sum_{i=0}^2
\operatorname{rank} H_{\bar i,\bar i}.
\]

For any positive Y, `ker D` is contained in `ker Y`. Indeed, if `D x=0`, positivity gives `Y^(1/2) P_i x=0` for every record-coordinate projection `P_i`. Summing over i gives `Y^(1/2)x=0`. Thus `supp Y` is contained in `supp D`. For every `0<p<=1`,

\[
\operatorname{supp}Z_p=\operatorname{supp}D,
\qquad
\operatorname{rank}Z_p=\sum_i\operatorname{rank}H_{\bar i,\bar i}.
\]

Therefore Z_p has full support on Q exactly when all three two-by-two principal blocks of H are positive definite. With positive diagonal entries, the necessary and sufficient inequalities are

\[
H_{jj}H_{kk}>|H_{jk}|^2\quad(j\ne k).
\]

Full rank of H is sufficient but unnecessary. For example, `H=(I-|+><+|)/2` has rank two and every two-by-two principal block is positive definite. Positive diagonal entries alone are insufficient.

### Counterexample

Take `H=|+><+|=J_3/3`, with `|+>=(1,1,1)/sqrt(3)`. All populations are positive. Every two-by-two principal block has rank one, so Z_p has rank three for every `p>0`, although Q has dimension six. In a Q basis grouped by record coordinate, at `p=1/2`:

\[
Z_{1/2}|_Q=\frac1{12}
\left[J_6+\operatorname{diag}(J_2,J_2,J_2)\right].
\]

The nonzero eigenvalues are `2/3,1/6,1/6`. Each vector `|i,j>-|i,k>`, where j and k are the two coordinates different from i, belongs to Q and to the kernel. The counterexample uses the unchanged archived writer and no additional resource.

The exact checker also retains full-rank and rank-two controls. Their positive-p ranks are respectively six, six when all principal blocks are positive definite, and five when exactly one principal block is singular.

## 2. Conditional identification survives the correction

Condition on a fixed carrier coordinate j. In the two-dimensional record plane excluding j,

\[
\langle j|Z_p|j\rangle_C
=H_{jj}\left[(1-p)|r_j\rangle\langle r_j|+
\frac p2 I_{\{i\ne j\}}\right].
\]

Its two eigenvalues are `H_jj(1-p/2)` and `H_jj p/2`. If `H_jj>0` and `p<1`, the first is strictly larger and its eigenline is r_j. Thus the three conditional lines identify the writer range projector S from a sufficiently characterized joint state on the supplied tensor split and carrier coordinates. No rank assumption on H beyond those positive populations is required for this calculation.

At `p=1` those two eigenvalues coincide and this particular conditional identification fails. For common record-coordinate phases, the entire dephased state is independent of those phases. For arbitrary independent entry phases, dephasing can retain relative carrier phases inside a fixed record block; the broader statement that all writer phases are erased would be false.

Identification of a parameter from a characterized state is not an available exact processor for one state copy, and supplies no inherited activation or receiver binding.

## 3. The exact programming argument

Let a fixed deterministic processor, fed a program state and an independent next probe, implement the sharp two-outcome measurement `{S,I_Q-S}` for every probe state on Q. For another program it must implement `{S',I_Q-S'}`. Assume S and S' are distinct projections of the same rank on Q.

There are vectors `s in ran S` and `t in ker S'` with nonzero inner product. Otherwise `ran S` is a subspace of `ran S'`; equal ranks would imply `S=S'`.

Let E be the processor's effect for its first flag, including any fixed ancillary resources. If the two programs are sigma and tau, exact certainty and positivity force E to equal the identity on `supp sigma tensor ran S` and zero on `supp tau tensor ker S'`. Hence for every `a in supp sigma` and `b in supp tau`,

\[
0=\langle a\otimes s,b\otimes t\rangle
=\langle a,b\rangle\langle s,t\rangle.
\]

The nonzero second factor forces the program supports to be orthogonal. This argument is valid for mixed programs; it does not assume pure programs or full-rank programs.

If the one-copy supports are not orthogonal, neither are any fixed finite tensor powers: `Tr(sigma^n_tensor tau^n_tensor)=(Tr sigma tau)^n>0`. Consequently finite exact deterministic programming is impossible under those premises. The result does not cover an approximate measurement, a restricted probe family, an allowed failure flag or selected branch, a writer-bound operator already supplied, or a joint event on the same state rather than a separate next probe.

## 4. A corrected application to record-coordinate phase gauges

Define the intended gauge explicitly by `V_theta=(D_theta tensor I)V`, where D_theta is diagonal in record coordinates. At fixed H,

\[
\Delta_R(V_\theta H V_\theta^\dagger)=D
\]

for every theta. The support result in section 1 therefore shows that all `Z_{p,theta}` with `p>0` have the identical support `supp D`. Since the states are nonzero, those supports cannot be orthogonal. This proves the required programming obstruction for any pair with distinct writer guards, whether D has rank three, five, or six.

For the counterexample H and `p=1/2`, choose `D_theta=diag(1,-1,1)`. The guards are distinct (`Tr(S S_theta)=1`, while each has rank three); both programs have the same rank-three support; and

\[
\operatorname{Tr}(Z_{1/2}Z_{1/2,\theta})=5/18>0.
\]

Every finite n-copy pair has overlap `(5/18)^n>0`. This is an exact rejecting control with the originally claimed full support absent.

## 5. Why the gauge scope must be explicit

A larger six-entry phase family contains the signed writer with nonzero entry signs

\[
\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix}.
\]

For the same pure H and `p=1/2`, its program support is the three-dimensional space spanned by record-row antisymmetric vectors. The original program occupies the row-symmetric space. The supports are orthogonal, its guard is `Q-S`, and its dephased state differs from D. The exact programming theorem does not exclude programming from these orthogonal programs. This construction lies outside common record-coordinate gauges.

## Verification and reproducibility

`check_program_support.py` independently constructs the writer and dephasing operation with exact SymPy arithmetic, imports no source or other audit code, and passes 78 assertions. `RESULT.json` retains the exact counterexample matrix, spectra, rank controls, common-record-phase overlap and larger-entry-phase adverse control. The primary-runtime execution used SymPy 1.14.0.

The mathematical support proof establishes the general criterion; the finite checks independently validate explicit witnesses and scope controls. Native event binding remains **NOT_DERIVED**.
