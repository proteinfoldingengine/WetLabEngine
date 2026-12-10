# Retained outcome-copy capacity: conditional proof

## Status and source boundary

This note was derived analytically before the [prospective execution contract](CONTRACT.md), committed and read back at `54c7ba9a2625bd777fab1276873f14114834a2a5`. All constructions and quantitative predictions below were disclosed before execution. No scientific numerical or symbolic program was executed to obtain this paper analysis; any subsequent measured verification belongs to its separate execution artifacts. This is a candidate comparison, not a native Genesis producer or consumer.

The inspected archive is scientific source `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, especially `genesis_covariant_actualization/record_dilation.py`, blob `2b722dc944b0c36361265fcdc6e37bc2d841067b`. Its `dephase_pointer` returns `diag(diag(pointer))`. It does not return a retained environment. The dilation below therefore adds an explicitly stated **retained-and-accessible outcome-copy premise**; a mathematical dephasing dilation alone does not establish that premise.

The existing pair is R,C with three coordinates each. Define

\[
m_i=|i,i\rangle,\quad E=\sum_i|m_i\rangle\langle m_i|,\quad Q=I-E.
\]

The archived coherent isometry is

\[
V=\sum_i|i\rangle_R\otimes K_i,\qquad
K_i=(I-|i\rangle\langle i|)/\sqrt2.
\]

Its coherent source support S has rank three. The resolved unbiased pair state is Q/6. PR266 proves the existing-pair unital balance and distinguishes supplied auxiliary capacity from native availability.

## 1. Conditional retained-copy model

Let D be a retained qutrit outcome copy and use order R,C,D. The mathematical copying isometry is

\[
W|i,j\rangle=|i,j,i\rangle.
\]

Tracing D implements pointer dephasing. Define the quiet support and the matching inputs

\[
K=WQW^\dagger=\sum_{i\ne j}|i,j,i\rangle\langle i,j,i|,
\qquad a_i=|i,i,i\rangle,\qquad A=\sum_i|a_i\rangle\langle a_i|.
\]

K has rank six and A rank three. Protecting every K-supported joint density matrix includes both resolved classical-copy preparations and coherent joint states in this support. It is a statement about the accessible joint representation. On the pair alone, the copying/dephasing step has already removed cross-pointer coherences; it must not be described as preserving arbitrary coherent Q-supported pair states.

## 2. Orientation-free supplied repair

Let

\[
v_i=\frac1{\sqrt2}\sum_{j\ne i}|j\rangle,\qquad
f_i=|i\rangle_R\otimes v_i^C\otimes v_i^D.
\]

The three f_i are orthonormal, quiet on the pair, and orthogonal to K and A. Define

\[
F=\sum_i|f_i\rangle\langle a_i|,\qquad B=FF^\dagger,
\]

\[
U_g=I+(\sqrt{1-g}-1)(A+B)+\sqrt g(F-F^\dagger),\qquad 0\le g\le1.
\]

On each orthogonal two-dimensional plane it acts as

\[
U_ga_i=\sqrt{1-g}\,a_i+\sqrt g\,f_i,
\qquad U_gf_i=\sqrt{1-g}\,f_i-\sqrt g\,a_i.
\]

It is the identity on the complement, hence unitary. Since K is orthogonal to both active subspaces, U_g fixes every K-supported state exactly. It commutes with every original-pointer projector R_i. All coordinate permutations take a_i to a_{pi(i)} and f_i to f_{pi(i)}, so U_g commutes with simultaneous permutations of R,C,D. No cyclic ordering is used.

Each matched input is repaired with probability g. Its original R label survives with probability one. Its copied D label survives with probability 1-g. The copy is consumed as a stable historical label, while the original record R is retained. A repaired output has D outside i; it is not a new independently prepared blank. The construction uses only one target vector per original label, the minimum target rank for three fully repaired mutually orthogonal inputs, but no broader physical minimum is claimed.

At g=1, reapplying the same unitary sends f_i to -a_i. Repair is undone while the copied label is restored. No directed renewal mechanism follows.

## 3. Sharp cost of consuming the copied label

Suppose a unitary U preserves K as a subspace and preserves R=i on the matched input a_i. Let

\[
r_i=\langle Ua_i|(Q\otimes I_D)|Ua_i\rangle,
\qquad
d_{D,i}=1-\langle Ua_i|I_{RC}\otimes|i\rangle\langle i|_D|Ua_i\rangle.
\]

Then

\[
\boxed{d_{D,i}\ge r_i.}
\]

Proof: a_i is orthogonal to K. Unitary invariance of K implies Ua_i is orthogonal to K. Within the R=i sector, every quiet vector with D=i belongs to K. Therefore every repaired component of Ua_i must have D different from i. The repaired component is a subprojection of the D-label-loss sector, proving the inequality. The displayed U_g saturates it.

Thus preserving both original R and copied D labels on the matched inputs forbids positive repair under stable quiet-support preservation. Global conservation of both label-projector families is a stronger sufficient premise. If global R and D labels are preserved, merely keeping the quiet carrier subspace quiet in each R=D=i block also forces its orthogonal matching ray to remain invariant.

The result rules out counting the same copied label simultaneously as an unchanged historical record and as the capacity consumed by the repair.

## 4. Why a maximally mixed marginal does not refute PR266

The correlated matched state A/3 and quiet state K/6 both have D marginal I_D/3. Nevertheless the joint preparations occupy only R=D. The empty R!=D sectors supply capacity. This is outside PR266's **initially independent** full-rank ancillary hypothesis.

For the displayed U_g the correlated predictions are

\[
r=g,\qquad a=0,\qquad d_D=g.
\]

If only the correlation is removed, retaining the same D marginal and the same unitary, the preparations become

\[
\rho_m=(E/3)\otimes(I_D/3),\qquad
\rho_q=(Q/6)\otimes(I_D/3).
\]

The three active matching directions comprise three of the nine equally populated matching directions; the reverse target comprises three of the eighteen quiet directions. Hence

\[
r=g/3,\qquad a=g/6,\qquad r=2a.
\]

These are paper predictions for a possible frozen correlation-removal control, not measured results. They show exactly which resource an independent-marginal account would omit.

## 5. A virtual pure factor from inverse V is not an unchanged spare record

Because V is an isometry, some unitary extension T on the nine-dimensional pair can satisfy

\[
TV|\psi\rangle=|0\rangle_R\otimes|\psi\rangle_C.
\]

This exposes a pure factor for the coherent source family, but it changes the original record algebra. For example, the unbiased source S/3 has pointer marginal (I_R+|u><u|)/6 with u=(1,1,1)^T: its diagonal probabilities are all 1/3, and its off-diagonal entries are 1/6. The displayed decoded state instead has pointer |0><0|. These different label probabilities show that such a T cannot globally preserve the original pointer projectors. Treating the decoded factor as a free blank while continuing to interpret the same R projectors as the original record double-counts the resource.

Also, V-dagger by itself is not a deterministic square unitary on the entire pair: V-dagger V=I but VV-dagger=S, not I. An extension or channel must account for the complement, including matches. For the resolved Q/6 state, rank six cannot be unitarily compressed into a pure-R tensor factor whose available carrier dimension is three.

This does not forbid a useful native decoding operation if the archive provides one with the required transformed record and access rules. It establishes that a paper change of coordinates alone is not a new physical resource or a receiver call path.

## 6. Consequence and stopping boundary

A physically retained, accessible outcome copy could supply conditional capacity without adding a further independent qubit. The price in this construction is loss of the copied label exactly equal to repair probability; the original R label remains intact. The source still has to produce and expose D, authorize a joint R,C,D operation, and select/engage a nonzero response. The inspected dephasing helper establishes none of those operational links.

This note contains proofs and explicit supplied comparison objects only. It does not claim numerical verification, native occurrence, physical environment access, independent external review, or any CLOSED/CERTIFIED status.
