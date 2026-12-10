# Petz recovery supplies the T-to-S return ingredient, but not the quiet law

## Finding

For the inherited record noise N=(id+Delta_R)/2 and reference sigma=S/3, the Petz map has an exact restriction

\[
\mathcal R(TYT)=V\operatorname{Tr}_R(TYT)V^\dagger.
\]

This identifies the basis-free return from the defective sector T with an existing quantum recovery recipe. The formula needs the fixed writer V and the fixed record/carrier tensor decomposition. It does not choose a new relative phase between arbitrary T and S basis vectors.

However, the complete Petz map is not quiet on the intact coherent family. It sends an intact encoded logical input rho to

\[
\mathcal R(V\rho V^\dagger)
=V\left(\frac56\rho+\frac16\Delta\rho\right)V^\dagger.
\]

Therefore an existing quantum recovery prescription supplies a useful part of the candidate. It does not by itself supply the required quiet-preserving full operation, its coupling to a live object, or an obligation to invoke it.

## Scope and exact verification

The notation V,J,S,T,Q and the noise N are the same inherited matrices used in the parent audit. The reference sigma=S/3 is stipulated here. It is the normalized identity on the three-dimensional writer image, and it is also the writer output for an unbiased logical input. Permutation covariance alone does not select this maximally mixed reference. The ordinary three-coordinate permutation representation is reducible, so other invariant logical states are available. Selecting a mathematical reference does not establish that an internal consumer possesses its operator description or can construct its recovery map from one physical copy.

This is a retrospective exact SymPy reconstruction. No original Genesis function constructing or invoking a Petz channel has been located or executed. The parent research is checking primary literature for the recovery definition. The result is a model-specific identity, rather than a claim to introduce Petz recovery.

Run `python petz_check.py` in this directory. It writes petz_results.json. The saved stdout and stderr are petz_check.log and petz_check.stderr.log. All 36 operator units supported on Q passed the map, Kraus, trace and return-identity checks. All nine quiet logical units passed the stated attenuation formula. The optional quiet-glued channels were checked at strengths 0, 1/4, 3/4 and 1 on every Q unit and every quiet logical unit. The orientation-generation source, result and logs were left unchanged.

## Reference state and inverse

Use record first and carrier second. Let V have symmetric exclusion columns and J their cyclic antisymmetric partners. Then

\[
S=VV^\dagger,\qquad T=JJ^\dagger,\qquad Q=S+T.
\]

Record-coordinate dephasing obeys Delta_R(S)=Q/2. For sigma=S/3,

\[
N(\sigma)=\frac{3S+T}{12}.
\]

Its inverse square root on Q, with zero action on E=I-Q, is

\[
D=2S+2\sqrt3 T.
\]

In particular D N(sigma) D=Q. The noise is self-adjoint for the trace pairing. Since sigma^(1/2)=S/sqrt(3), the Petz expression becomes

\[
\mathcal R(Y)=\frac13 S N(DYD)S.
\]

If the record noise Kraus operators are K_i=(I-R_i)/sqrt(2), with R_i=|i><i| tensor I, the recovery Kraus operators are

\[
L_i=\frac1{\sqrt3}SK_iD.
\]

They satisfy

\[
\sum_iL_i^\dagger L_i=Q.
\]

Thus the map is completely positive and trace preserving on Q-supported inputs. On the full nine-dimensional space it is trace decreasing and annihilates E. No full trace-preserving extension on E is chosen in this check.

The reference is recovered exactly, R(N(sigma))=sigma. This identity alone does not imply recovery or quietness for every encoded input.

## Exact restriction to T

For a logical operator tau, the existing writer geometry gives

\[
V^\dagger\Delta_R(J\tau J^\dagger)V
=\frac{3\Delta(\tau)-\tau}{4}.
\]

The direct term in N(J tau J†) has zero S block. The two inverse-square-root factors contribute 12, and the overall Petz factor is 1/3. Hence

\[
\mathcal R(J\tau J^\dagger)
=V\frac{3\Delta(\tau)-\tau}{2}V^\dagger.
\]

But the record trace of J tau J† is exactly (3 Delta(tau)-tau)/2. The advertised identity follows for every T-supported operator and, with the T sandwich, for every Y supported on Q.

This is the Schur return with common off-diagonal coefficient -1/2 in the logical J,V coordinates. The final formula V Tr_R(TYT) V† contains no J choice. Changing the phase convention for the antisymmetric basis has no effect on that physical map.

Operationally, the formula is a conditional discard-and-rewrite. It transfers the old record to the environment, retains its carrier marginal, and applies the existing writer to that carrier. The ordinary old record can carry the different antisymmetric conditional vectors. This does not require a prepopulated sign-representation reference. It does require a physical guard distinguishing T, the ability to replace or reuse the record interface, and an actual invocation.

## Why ordinary Petz recovery fails the quiet requirement

The other basic writer identity is

\[
V^\dagger\Delta_R(V\rho V^\dagger)V
=\frac{\rho+\Delta(\rho)}4.
\]

On an S-supported input the two D factors contribute 4. Substituting into the Petz formula gives

\[
\mathcal R(V\rho V^\dagger)
=\frac43 S N(V\rho V^\dagger)S
=V\frac{5\rho+\Delta(\rho)}6V^\dagger.
\]

Every logical diagonal matrix is fixed, but every nonzero off-diagonal matrix unit is multiplied by 5/6. Testing only the unbiased reference sigma would conceal this loss.

For the actual archived H, the intact quiet pair z=VHV† changes by exact joint trace distance 1/81. Thus the full Petz map cannot be inserted as the proposed operation while claiming every coherent quiet preparation remains unchanged.

## A separate quiet-preserving gluing

One can use only the recovered T-to-S ingredient and supply a different survival operation. For 0 <= g <= 1, define

\[
A_g=S+\sqrt{1-g}\,T,
\qquad
\Phi_g(Y)=A_gYA_g^\dagger+g\mathcal R(TYT).
\]

The corresponding Kraus family is A_g and sqrt(g) L_i T. Completeness is

\[
A_g^\dagger A_g+g\sum_iTL_i^\dagger L_iT=Q.
\]

Every state on S is fixed because A_g is identity there and every return branch annihilates it. The return has output supported on S, so for any input on Q,

\[
\operatorname{Tr}[T\Phi_g(Y)]
=(1-g)\operatorname{Tr}(TY).
\]

For the original disturbed pair Z=N(z), whose T weight is 1/4, the checked controls are

| Strength g | Every S-supported quiet state fixed | Final T weight | Return probability |
|---|---|---:|---:|
| 0 | Yes | 1/4 | 0 |
| 1/4 | Yes | 3/16 | 1/16 |
| 3/4 | Yes | 1/16 | 3/16 |
| 1 | Yes | 0 | 1/4 |

This operation is not the full Petz map. The choice to keep identity survival on S, preserve attenuated S/T coherences through A_g, and select g are additional decisions. In particular the family includes g=0, the idle map on Q. Petz recovery does not by itself exclude that choice or require an interaction to start.

## Implication for the research question

There is a precise bridge to an established quantum principle at the level of the return ingredient. Given N and the stipulated sigma, the Petz formula selects the same T-to-S map as the basis-free discard-and-rewrite candidate. This reduces an arbitrary basis-identification choice in the mathematical construction.

The gap persists at the level of operational access and the complete law. The ordinary recovery map fails the all-quiet requirement. Repairing that failure requires the separate sector guard and survival/return gluing. The source must still supply and execute those operations on the live provenance-bearing state. A formula for a recovery channel is not itself evidence that the necessary apparatus, coupling or caller has been generated.
