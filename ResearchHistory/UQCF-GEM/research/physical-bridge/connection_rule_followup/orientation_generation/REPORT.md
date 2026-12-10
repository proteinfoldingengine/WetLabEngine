# Noncommuting interposition can populate the two-record sign sector

## Result and scope

The existing rank-two uniform-axis event, placed between two calls of the existing coordinate writer, gives a positive population in the two-record sign sector. Both outcomes of the middle event are included. The exact probability is 1/54 on I/3 and 29/1458 on the archived prepared state H.

This is a conditional source-composition result. The test supplies the sequence, the placement of the middle event on the carrier, retention of two record slots, and all calls. No archived caller selecting or invoking this sequence is established. A sign-sector population is also not a native sign-sector reader or the missing absorber connection.

There is a concrete cost. The middle operation breaks the first record's exclusion relation with the carrier, although the second record's freshly written exclusion remains exact. If preservation of the original exclusion is a gate for the candidate, this sequence fails that gate.

The calculation addresses the proposed re-entry in [PR268 comment 7588488975](https://github.com/proteinfoldingengine/WetLabEngine/pull/268#issuecomment-7588488975). Two consecutive stock writers populate no sign direction because their carrier Kraus operators commute. The result below identifies a specific existing intervening event that changes that conclusion.

## Source and execution

The frozen source is commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, directory `ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/`.

| Module | Verified Git blob | Original functions executed |
|---|---|---|
| record_dilation.py | 2b722dc944b0c36361265fcdc6e37bc2d841067b | coordinate_plane_instrument, isometry_from_kraus |
| predictive_consumer.py | 9ecbd92ccde7c8e60b245d5939551ed02e384ae0 | active_event_projectors |

The original modules are bundled byte for byte and hash-checked before import results are used. The composition is a new diagnostic harness. An independent exact SymPy construction is compared with original NumPy source outputs on all nine input matrix units for each of P0, P1 and P2, including both binary outcomes. Maximum absolute entry error of the full 27-dimensional outputs is at most 1.11e-16. Exact completeness and all-six-label covariance checks also pass.

Run `python check_orientation.py` in this directory. The result is written to results.json. The retained stdout and stderr are check_orientation.log and check_orientation.stderr.log. This is a retrospective calculation, not prospectively registered or independently externally reviewed.

## Construction and exact sign amplitude

Write E_i=|i><i| and K_i=(I-E_i)/sqrt(2). The writer is V=sum_i |i> tensor K_i. The output convention is first record R1, second record R2, carrier C.

For a middle amplitude U, the composed amplitude is

\[
W_U=(I\otimes V)(I\otimes U)V
=\sum_{i,k}|i,k\rangle\otimes K_k U K_i.
\]

Let

\[
C=\begin{pmatrix}0&1&-1\\-1&0&1\\1&-1&0\end{pmatrix},
\qquad
|a\rangle=\frac1{\sqrt6}\sum_{i,k}C_{ik}|i,k\rangle.
\]

This normalized record-pair vector is the sign representation under simultaneous relabeling. It changes by the parity of the permutation. Its projector is invariant.

The amplitude into that direction is

\[
F_U=(\langle a|\otimes I)W_U
=\frac1{2\sqrt6}\sum_{i,k}C_{ik} E_k U E_i.
\]

The terms containing U, E_k U or U E_i alone vanish because every row and column sum of C is zero. Thus F_I=0. Directly, K_k K_i=K_i K_k also makes W_I symmetric under exchange of the two record slots.

For the original uniform vector u=(1,1,1)/sqrt(3), put A=|u><u| and P2=I-A. Then

\[
F_A=\frac{C^T}{6\sqrt6},
\qquad F_{P2}=-F_A,
\qquad F_A^\dagger F_A=\frac{P2}{72}.
\]

The complete unread binary event has the sign effect

\[
F_A^\dagger F_A+F_{P2}^\dagger F_{P2}=\frac{P2}{36}.
\]

Consequently the sign-sector probability for every input density operator rho is

\[
p_a(\rho)=\frac{1-\langle u|\rho|u\rangle}{36}.
\]

Both middle outcomes contribute equally before normalization. No favorable middle result is selected.

## Actual prepared-state values and controls

The archived input is

\[
H=\frac1{108}\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix},
\qquad \langle u|H|u\rangle=\frac{23}{81}.
\]

| Middle binary event | Sign probability on I/3 | Sign probability on H | First record/carrier match on I/3 | First record/carrier match on H |
|---|---:|---:|---:|---:|
| P0, I-P0 | 0 | 0 | 0 | 0 |
| P1, I-P1 | 1/72 | 23/1296 | 1/6 | 23/108 |
| P2, I-P2 | 1/54 | 29/1458 | 2/9 | 50/243 |

P0 removes the original coordinate e0. P1 removes (e0+e1)/sqrt(2). P2 removes u. Omitting the middle event gives zero sign probability for every input, not just these two states. The second record/carrier matching weight is exactly zero in every row because the second stock writer enforces its own exclusion.

For the H/P2 positive case, the two middle branch weights are 56/81 and 25/81. Each branch has unnormalized sign weight 29/2916, summing to 29/1458. The global all-outcome state has trace one. The sign population is about 1.989%, and it is not a probability that the operation starts.

The first exclusion failure follows directly from the middle carrier operation. The later coordinate writer preserves carrier coordinate populations and therefore does not remove it. For P2, the first matching weight is

\[
\frac19\left(2\operatorname{Tr}\rho+\sum_{j\ne k}\rho_{jk}\right).
\]

It is 2/9 on I/3 and 50/243 on H. The new sign-sector route therefore cannot be presented as a quiet-preserving continuation of the original R1-C exclusion relation.

## General rank-one middle axis

For a normalized vector n, write A_n=|n><n|, P_n=I-A_n and D_n=diag(n). The same algebra gives

\[
F_{A_n}=\frac1{2\sqrt6}D_n C^T D_n^\dagger,
\qquad F_{P_n}=-F_{A_n}.
\]

The amplitude vanishes exactly when n has only one nonzero coordinate. If at least two coordinates are nonzero, it has rank two. Thus a coordinate-axis middle event cannot generate the sign sector, while every genuinely noncoordinate rank-one axis gives a nonzero amplitude for suitable inputs.

On the unbiased input,

\[
p_a(I/3)=\frac{1-\sum_i|n_i|^4}{36}.
\]

Its maximum is 1/54, attained by equal coordinate magnitudes. The uniform-axis P2 is one such event and already belongs to the archive. For a particular input rho, nonzero F does not imply a positive probability if rho is entirely supported in its kernel. For P2, the uniform input ray is the exact dark control.

The operator formula was checked on all nine matrix units. The general-axis expression was additionally checked on two real and two complex examples, including coordinate, two-coordinate and full-support axes. The formula and rank classification are analytical statements; the examples are supplementary checks.

## Permutation and representation interpretation

For each permutation pi of the three labels, let U_pi be its ordinary qutrit matrix. Then

\[
(U_\pi\otimes U_\pi)|a\rangle=\operatorname{sgn}(\pi)|a\rangle.
\]

The coordinate writer is an intertwiner, (U_pi tensor U_pi)V=V U_pi. P2 and A are invariant under all six permutations. Therefore

\[
U_\pi^{\otimes3}W_b=W_b U_\pi,
\qquad b\in\{P2,A\}.
\]

These exact amplitude identities are checked for every permutation and imply covariance of the complete 27-dimensional output channel on all states. P0 and P1 are checked with their chosen axes transported by the permutation. They are not falsely claimed to be invariant fixed-axis events.

The sign projector is invariant even though a representative ket changes sign. In particular, the unbiased input and the complete process may be permutation invariant while the output has positive sign-sector population. This does not demonstrate a prepared asymmetric orientation reference. Nor does an equivariant dilation generally require a sign output to be populated before the interaction. A coupling can transfer representation content from its input into its output environment. Capacity, preparation, coupling and actual invocation remain separate questions.

## Consequence for the connection target

The strict obstruction for two consecutive commuting writer calls has a concrete boundary. An original noncommuting event placed between them populates the available sign sector with all outcomes retained. That is a genuine positive source-composition control, and it prevents extending the consecutive-writer no-go to every composition of inherited primitives.

It does not supply the missing native absorber binding. The sequence is still scheduled by the harness, the first exclusion relation is disturbed, and the archive does not provide a live path that collects this sign sector and connects it to the original quiet-preserving return. A positive sign population is not a complete, deterministic, quiet-preserving environment supply.

No extra orientation register was introduced into the calculation, but two ordinary output record slots were explicitly retained and addressed. Their physical creation and access must be counted. No physical law or autonomous initial event is claimed.
