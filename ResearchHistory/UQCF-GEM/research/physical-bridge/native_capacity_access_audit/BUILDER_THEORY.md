# Archived dilation families: quiet-sector capacity and branch use

## Status and source

This is a paper analysis prepared before any new scientific execution for this follow-up. The common-transport obstruction, Julia kernel bound, and the `M=J`/`M=Q` controls were already reported in [shared-thread comment 7572368774](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7572368774). They are known findings independently checked here. The quiet-branch lower bound, exact-state-fixation consequence, and second-use calculation below are analytical consequences disclosed before a prospective numerical test; they are not blind numerical discoveries.

Inspected source is fixed at `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, under `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`:

| File | Git blob | Relevant interface |
| --- | --- | --- |
| `defect_handoff.py` | `c29f3de8ad63371c5e7f3616d2cfabc00993a9ad` | `polar_factors`, `common_transport_complement`, `handoff_isometry`, `handoff_unitary` |
| `julia_recurrence.py` | `77aad0be9d03cfa8e6284a7ded3904852e60922d` | `defect_operators`, `julia_unitary`, `result_packet` |
| `shift_history.py` | `f18caabac70571a0b8d410c96c0daccccd78b5ae` | `finite_cyclic_power_dilation`, `_carrier_embedding`, `dilation_profile_at_horizon` |

No source or scientific constructor was executed for this note. Source reading establishes formulas and argument ownership; it does not establish a physical auxiliary system or an autonomous invocation. These are finite-dimensional capacity claims, not physical initiation or numbered-stage closure.

## 1. Fixed spaces and measurements

Use the preceding audit's nine-dimensional pointer-first pair. Let `E` be the rank-three matching projector and `Q=I-E` the rank-six quiet projector. The resolved reference preparations are `E/3` and `Q/6`.

A two-sector unitary is initially populated in its first sector. Its first column has Kraus blocks `L0,L1`, so the reduced pair channel is

\[
\Phi(\rho)=L_0\rho L_0^\dagger+L_1\rho L_1^\dagger.
\]

Define

\[
r=\operatorname{Tr}[Q\Phi(E/3)],\qquad
a=\operatorname{Tr}[E\Phi(Q/6)].
\]

For this named sector decomposition, also define quiet exit probability

\[
b=\frac16\operatorname{Tr}[L_1Q L_1^\dagger].
\]

`a=0` says every quiet input stays in the pair's quiet sector. It does not say the full state, including its auxiliary-sector occupancy, is unchanged. `b=0` means quiet inputs remain in the original sector. These criteria are operationally distinct.

Since both contributions to `a` are nonnegative, `a=0` is equivalent to

\[
EL_0Q=EL_1Q=0.
\]

This follows from their squared Frobenius norms and covers the entire quiet subspace, not just sampled states.

## 2. Common-transport family: exact quietness forbids repair

Write a square contraction as `M=WP`, with `W` unitary and `0<=P<=I`. Let `D=sqrt(I-P^2)`. The archived common-transport first column is

\[
L_0=WP,\qquad L_1=WD.
\]

### Theorem

If `a=0`, then both blocks reduce `Q` and `E`, and consequently `r=0`. No requirement that the original auxiliary sector stay occupied is needed.

### Proof

Quietness implies `WP Q` and `WD Q` lie in `Q`. Put

\[
B=P+D,\qquad A=WB.
\]

The scalar function `x+sqrt(1-x^2)` is strictly positive on `[0,1]`, so `B` and `A` are invertible. Their sum condition gives `AQ` contained in `Q`; equal finite dimensions and invertibility give `AQ=Q`. Thus `A^{-1}WP` leaves `Q` invariant. But

\[
A^{-1}WP=(P+D)^{-1}P=f(P),\qquad
f(x)=\frac{x}{x+\sqrt{1-x^2}}.
\]

`f(P)` is self-adjoint, so its invariant subspace `Q` is reducing. The function `f` is injective on `[0,1]`; functional calculus then implies that `P`, `D`, and `B` all reduce `Q`. Since `AQ=Q` and `BQ=Q`, `WQ=Q`. Unitarity makes this subspace reducing for `W` too. Therefore `WP` and `WD` cannot take `E` into `Q`, proving `r=0`.

The analytical theorem permits singular `P` with a chosen unitary `W`. The actual source helper has a narrower domain: `polar_factors` rejects a singular input contraction. This restriction must remain explicit in a replay. Passing `J` to that helper is an expected rejection, not a usable archived route.

## 3. Julia and first-exit family: repair needs a missing quiet direction

The archived Julia unitary is

\[
U_J(M)=\begin{pmatrix}M&D_*\\D&-M^\dagger\end{pmatrix},\qquad
D=\sqrt{I-M^\dagger M},\quad D_*=\sqrt{I-MM^\dagger}.
\]

Its first populated column is `(M,D)`. The first application of the finite cyclic dilation has these same amplitudes in its carrier and first-exit sectors. Statements below about the first column apply to both builders. Later Julia reuse and later cyclic-shift evolution are different operations and must not be conflated.

### Theorem

Assume `a=0`. Let `B=M|Q` be the resulting square map from `Q` into `Q`, and let `k=dim ker B`. Then

\[
\boxed{3r\le\min(3,k).}
\]

In particular, an invertible contraction cannot repair a match while every quiet input stays quiet.

### Proof

Quietness gives `EMQ=EDQ=0`. Since `D` is self-adjoint, it reduces `Q`; consequently `M^dagger M=I-D^2` reduces `Q` too. Thus `M(E)` is orthogonal to `M(Q)`. The repaired part `C=QME` takes values in

\[
Q\ominus M(Q)=\ker B^\dagger,
\]

whose dimension is `k`. The defect block `D` itself gives no repair because it reduces `E,Q`. Hence

\[
3r=\operatorname{Tr}(C^\dagger C)
\le\operatorname{rank}C
\le\min(3,k),
\]

using that `C` is a contraction. If `M` is invertible, its restriction to the invariant finite subspace `Q` is injective, so `k=0`.

### Exact quietness with an unchanged auxiliary blank

If quiet inputs also remain in the first sector, `DQ=0`. Therefore `M^dagger M` is the identity on `Q`; `B` is a square isometry and hence onto. Then `k=0` and `r=0`.

Thus the existing Julia/first-exit orientation cannot supply positive repair with both exact quietness and an unchanged blank on every quiet input.

## 4. Positive repair necessarily uses the quiet branch

The preceding kernel argument yields a stronger diagnostic than merely checking the chosen `J` control.

### Mere quiet membership

Under `a=0`, let `b` measure quiet exit as above. Since `D^2|Q=I_Q-B^dagger B`,

\[
6b=\operatorname{Tr}(I_Q-B^\dagger B)\ge k.
\]

Combining this with the kernel bound gives

\[
\boxed{r\le2b.}
\]

If `r>0`, then `k>=1`. Every normalized `q` in `ker B` obeys `Mq=0` and `Dq=q`; that quiet input exits with certainty. For the uniform `Q/6`, `b>=1/6`. These statements rely on exact `a=0`; they do not establish a discontinuity or a robust bound for approximately quiet channels without further analysis.

### Exact preservation of every quiet density matrix

Suppose, more strongly, that `Phi(rho)=rho` for every density matrix supported on `Q`. For every pure quiet vector, both Kraus images must be collinear with that same vector. Linearity on the six-dimensional subspace forces

\[
M|_Q=\alpha I_Q,\qquad D|_Q=\beta I_Q,
\]

with `beta>=0` and `|alpha|^2+beta^2=1`. If `alpha!=0`, then `k=0` and repair is impossible. Therefore

\[
\boxed{r>0\ \text{and exact quiet-state fixation}
\quad\Longrightarrow\quad M Q=0,\ DQ=Q,\ b=1.}
\]

Every quiet input must move entirely to the exit sector in this particular builder orientation. This is a general consequence of the hypotheses, not a defect unique to one positive control.

## 5. Supplied controls and reuse

Let `m_i=|i,i>` and `psi_i=|i> tensor (sum_{j!=i}|j>)/sqrt(2)`. Define

\[
J=\sum_i|\psi_i\rangle\langle m_i|,\qquad
J^\dagger J=E,\quad F=JJ^\dagger\le Q,\quad JQ=0.
\]

These are the same supplied directed amplitudes as PR #266, not a newly identified native input to an archived builder.

### `M=sqrt(g)J`, `0<g<=1`

The first column has

\[
M=\sqrt gJ,\qquad D=Q+\sqrt{1-g}\,E.
\]

Its reduced pair channel is exactly the successful two-Kraus channel from PR #266, with the Kraus order exchanged. It has `r=g`, `a=0`, exact quiet-state fixation, and historical pointer preservation. The archived Julia ordering puts quiet inputs entirely in the second sector: `b=1`.

At the endpoint `g=0`, the same substitution gives `M=0` and `U_J=[[0,I],[I,0]]`: a complete sector swap. The reduced pair channel is identity, but the full state changes sector. In this family, `g=0` is zero pair-repair strength, not global idleness. This differs from PR #266's separately constructed rotation, which is the identity at zero strength.

For a second application of the same Julia unitary to an original quiet vector,

\[
U_J^2(q,0)=(D_*q,-\sqrt gJ^\dagger q),
\qquad D_*=I+(\sqrt{1-g}-1)F.
\]

The first component remains quiet; the matching part is in the second component. Thus

\[
\boxed{\Pr(\text{match after two Julia uses}\mid Q/6)=g/2.}
\]

At full strength this is `1/2`. This calculation is specific to Julia reuse; it must not be asserted for the cyclic shift at the same power without a separate calculation.

An output-sector swap changes the first column to `(D,M)`, so quiet inputs remain in the original sector and repair uses the other sector. That is an additional output operation. Relabeling the same sector basis consistently on both inputs and outputs does not remove a real change of sector. No such swap should be counted as an inherited producer-to-consumer connection without a source call path.

### Rejecting and baseline controls

| Supplied contraction | Quiet behavior | Match behavior | Role |
| --- | --- | --- | --- |
| `M=I` | State and initial sector fixed | No repair | Empty-sector availability alone is insufficient |
| `M=0` | Reduced state fixed; complete sector swap | No repair | Reduced identity is not global idleness |
| `M=Q` | State and initial sector fixed | Match changes auxiliary sector but remains a match | Flagging is not repair |
| `M=sqrt(g)J` for `g>0` | Reduced state fixed; exit probability 1 | Repair probability `g` | Positive pair-only control with explicit branch cost |
| `M=lambda I`, `0<lambda<1` | Reduced state fixed; exit probability `1-lambda^2` | No repair | Branch occupancy alone is not repair |

The common-transport helper accepts the invertible controls and rejects the singular `Q,J` controls. Its different orientation must not be bypassed with a pseudoinverse or changed polar routine while claiming an unchanged-source replay.

## 6. What an appropriately bounded source test should establish

A prospective test can compare the exact archived first-column formulas and measure three distinct quantities: pair repair `r`, quiet-to-match entry `a`, and quiet exit `b`. Include original full-state preservation separately from reduced quiet preservation. A useful bounded domain is the named baseline/flagging/repair controls and the `g` values already contracted in PR #266; there is no reason to perform a parameter search.

Source-byte validation and a direct independent exact construction should precede claims about unchanged builders. Expected rejection of singular input by the common-transport helper is part of source fidelity. The analytical bounds establish their stated universal claims; a finite matrix replay only checks the chosen implementations and controls.

These functions take a contraction argument. Their demonstration `result_packet` functions choose a fixed invertible two-by-two closure contraction and explicitly construct or populate an auxiliary sector. The cyclic dilation also takes an external tail-slot count and explicitly embeds the starting carrier. Reading those formulas establishes neither a native derivation of `M=J` on the nine-dimensional record–carrier pair nor a physical preparation of the vacant sector. A bounded caller audit is needed for a stronger source claim, and no exhaustive repository absence claim is made here.

The newly precise target is therefore a provenance-bound producer and consumer for both the required directed contraction and the relevant resource state. Existing dilation formulas supply mathematical capacity when given those inputs. They do not, by themselves, select a nonzero response or make it occur.
