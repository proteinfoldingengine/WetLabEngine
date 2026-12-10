# Ordinary-pointer return and the missing physical connection

## Scope and result

This is an in-session retrospective mathematical audit. The c=-1/2 return family was already identified in PR268 comment 7586028725. The additional result here is an orientation-independent formula for that return, together with a precise resource premise that selects its return sector. It is a new composition of existing mathematical constructors, not an inherited execution path or a derived physical obligation to act.

Under an equivariant physical dilation, one ordinary three-coordinate pointer with an invariant pure quiet state can implement a population-preserving return from T to S. It does not need the one-dimensional sign sector required by the earlier common-loss return. The operation can be written directly from the existing writer V and projector T, without choosing the phases of complementary rays.

The resource premise is stronger than covariance of the reduced channel. A three-dimensional Hilbert space can contain the minimal common-return dilation if its physical symmetry action is changed. The selection proved below requires the actual ordinary permutation action on that pointer, an invariant quiet blank and an equivariant Stinespring intertwiner, with no external symmetry reference.

Neither a fresh initialized pointer nor physical access to T, the routing operation, a positive strength or a live caller is supplied by this theorem. The current nine-dimensional record-carrier pair cannot simultaneously count its own occupied record factor as a free additional environment.

## 1. Objects and the ordinary-pointer isometry

Use record R first and carrier C second. Cyclic indices define

\[
v_j=(|j+1,j\rangle+|j+2,j\rangle)/\sqrt2,
\quad w_j=(|j+1,j\rangle-|j+2,j\rangle)/\sqrt2,
\quad x_j=|j,j\rangle.
\]

Let V,J,X contain these columns. Then S=VV†, T=JJ†, E=XX† and Q=S+T=I-E. Introduce an additional ordinary qutrit environment with

\[
u=(|0\rangle+|1\rangle+|2\rangle)/\sqrt3,
\qquad \eta_j=(|j+1\rangle-|j+2\rangle)/\sqrt2.
\]

The eta vectors lie in u-perpendicular and have Gram matrix

\[
G_\eta=\begin{pmatrix}1&-1/2&-1/2\\-1/2&1&-1/2\\-1/2&-1/2&1\end{pmatrix}.
\]

For 0<=g<=1 define

\[
W_gv_j=v_j\otimes u,
\qquad
W_gw_j=\sqrt{1-g}\,w_j\otimes u+\sqrt g\,v_j\otimes\eta_j.
\]

For the stated full-space extension, set W_g x_j=x_j tensor u. The system carrier label j makes different fibers orthogonal. Within one fiber, u is orthogonal to eta_j and v_j is orthogonal to w_j. Hence W_g†W_g=I on the full nine-dimensional input space.

Let P_pi be the ordinary coordinate permutation and U_pi=P_pi tensor P_pi on the pair. Directly,

\[
U_\pi v_j=v_{\pi j},\qquad
U_\pi w_j=\operatorname{sgn}(\pi)w_{\pi j},\qquad
P_\pi\eta_j=\operatorname{sgn}(\pi)\eta_{\pi j}.
\]

Since P_pi u=u, the whole isometry obeys

\[
(U_\pi\otimes P_\pi)W_g=W_gU_\pi.
\]

The two sign factors cancel in the return operator. An external choice of orientation is unnecessary for this formula. A coherent relative phase between the quiet and loss parts of a chosen dilation can still be changed by a symmetry-commuting environment unitary. The reduced pair channel does not determine all future operations on that environment.

## 2. Formula using V and T without complementary-ray phases

Define

\[
A_g=S+\sqrt{1-g}\,T+E,
\qquad C_i=V(\langle i|_R\otimes I_C)T.
\]

Then

\[
\sum_i C_i^\dagger C_i=T,
\qquad \sum_i C_i=0,
\qquad C_i^2=0.
\]

The resulting full-space channel is

\[
\boxed{\Phi_g(Z)=A_gZA_g^\dagger
+gV\operatorname{Tr}_R(TZT)V^\dagger.}
\]

It has Kraus operators A_g and sqrt(g)C_i. Their total effect is I, so it is CPTP. The loss sector has two independent Kraus directions. The full minimal Kraus rank is three for g>0 and one for g=0. Each carrier-coordinate population is preserved, each quiet S-supported input is fixed, and E is fixed in this chosen extension.

This formula means discarding the old record and reusing the existing writer only on the T branch. Applying discard-and-rewrite unconditionally would change intact states, as already established in the prior audit.

An explicit loss isometry is

\[
D=(V\otimes I_R)\,\mathrm{SWAP}_{R,C}\,T
=\sum_j(v_j\otimes\eta_j)w_j^\dagger.
\]

Here SWAP is a supplied tensor-routing map. The old record becomes the environment and the new writer output becomes the new record. Executing this rewrite requires the writer's additional output degrees of freedom. It does not remove the environment resource through renaming.

The equality above also proves independence from the phases of w_j. Replacing w_j and eta_j by the same phase multiple leaves each product (v_j tensor eta_j)w_j† unchanged. The code checks a nontrivial complex phase choice as well as all six simultaneous coordinate permutations.

## 3. What the ordinary-pointer premise actually selects

Assume an equivariant physical Stinespring dilation with an invariant pure quiet environment state u. Require every S-supported state to remain exactly fixed, exact preservation of each carrier-coordinate population, Q preservation and a return component taking T into S.

Because every S superposition is fixed, its environment state must be independent of j. For a T input w_j, coordinate preservation restricts the return part to v_j tensor ell_j. Isometry against the quiet input v_j forces ell_j perpendicular to u.

The transposition exchanging the two coordinates other than j fixes v_j and flips w_j. Equivariance therefore requires ell_j to be a minus eigenvector of that transposition on the pointer. In the ordinary qutrit representation that eigenspace is exactly span(eta_j). Other permutations make the proportionality constant the same for all j. Hence the normalized return Gram matrix is exactly G_eta with off-diagonal c=-1/2.

The equivalent Gram-family argument is useful. In the previously classified permutation-covariant population-preserving family, normalized loss vectors have

\[
G(c)=(1-c)I+c\,\mathbf1\mathbf1^T,
\qquad -1/2\leq c\leq1.
\]

Its eigenvalues are 1+2c on the uniform direction and 1-c on the two-dimensional complement. The loss vectors transform as the sign-twisted coordinate permutation. Thus their uniform direction carries the sign representation, while the two-dimensional complement carries the standard representation. One ordinary qutrit has only a trivial direction and that standard plane. It has no sign direction. Consequently the loss uniform component must vanish, giving 1+2c=0.

| Return parameter | Loss representation | Loss rank | Quiet plus loss representation | Minimum dimension in this pure dilation |
|---|---|---:|---|---:|
| c=1 | sign | 1 | trivial plus sign | 2 |
| c=-1/2 | standard | 2 | trivial plus standard | 3 |
| -1/2<c<1 | sign plus standard | 3 | trivial plus sign plus standard | 4 |

An ordinary three-coordinate pointer selects the c=-1/2 return sector under the stated premises. An abstract two-dimensional environment can implement c=1 if it physically carries trivial plus sign. Merely comparing Hilbert dimensions misses this representation requirement.

### Qualifications on uniqueness

For the whole partial-restoration channel above, the survival form A_g=S+sqrt(1-g)T is an additional premise. A more general equivariant dilation can also leave T entangled with the ordinary pointer's standard plane. Its survival behavior need not be A_g. Even within the canonical survival form, the strength g and the phase of the T survival amplitude are not fixed by the resource theorem.

If full restoration is required on Q, the surviving T component is absent. Under the remaining pure-environment, population and equivariance premises, the reduced return channel on Q is fixed by c=-1/2. This still does not select a physical implementation, a full-space action on E, an environmental readout or the occurrence of an interaction.

The theorem does not apply unchanged to mixed or correlated environments, larger environmental representations, external symmetry references, broken permutation symmetry, altered carrier-population constraints or a different output sector. It does not follow from reduced-channel covariance plus environment dimension three alone. A non-equivariant physical dilation on that same dimension can implement other covariant reduced channels.

The common-return sign direction is an output representation requirement. It need not be initially populated or supplied as an asymmetric initial state. An equivariant interaction could transfer the input sign into an initially quiet environment, if that interaction and the correct representation were present. Failure of the stock commuting-writer sequence to populate a sign direction is a scoped generation result, not a general requirement for a prepared orientation reference.

## 4. Exact values for the archived disturbed state

Use H=[[79,0,0],[0,13,-8],[0,-8,16]]/108, z=VHV† and Z=(z+Delta_R z)/2. The initial deficit is Tr(TZ)=1/4. For the channel above,

\[
\Pr(\text{loss})=g/4,
\qquad \operatorname{Tr}(T\Phi_g(Z))=(1-g)/4.
\]

For the nonzero carrier off-diagonal entry, relative to H_12,

\[
[\operatorname{Tr}_R\Phi_g(Z)]_{12}
=\frac{6-g/2+2\sqrt{1-g}}{16}\,H_{12}.
\]

| g | Loss probability | Output deficit | Carrier off-diagonal | Later closure probability |
|---|---:|---:|---:|---:|
| 0 | 0 | 1/4 | -1/27 | 485/3888 |
| 3/4 | 3/16 | 1/16 | -53/1728 | 1907/15552 |
| 1 | 1/4 | 0 | -11/432 | 235/1944 |

The g=3/4 value is a controlled comparison with the prior absorber binding. Once that binding is removed, its strength is not automatically selected by the ordinary-pointer resource premise. The g=1 endpoint reproduces the previously known c=-1/2 fully restoring channel. The identity control g=0 satisfies all static quietness, covariance and population conditions. A necessary positive interaction is not derived.

## 5. Actual source reuse and its limit

Four frozen files from commit 33710b92f7d89e6bdc73c31d49f0fe50c6010c38 were read and bundled byte-for-byte.

| File | Git blob | Use |
|---|---|---|
| subspace_holonomy.py | b98ed71c7faa01a501c6de62b269d4b5ff2645c5 | Original direct_rotation executed. |
| primitive_systemhood.py | 3c1fc14d8843cb5c24110291b47203098a880f0d | Read its active-subspace and supplied-sequence interfaces. |
| atomic_actualization.py | 3861dcad6b21d5f29a2888603fa94bb32e6d3c2c | Original minimal_face_path executed in the new assembly. |
| record_dilation.py | 2b722dc944b0c36361265fcdc6e37bc2d841067b | Original coordinate writer and channel application executed. |

Canonical source directory https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization

The unchanged call minimal_face_path(S+E,1/2) returns A_(3/4) and (sqrt(3)/2)T. Passing only the latter branch through discard-record and the original writer constructs the channel above. The code compares this new assembly with the independent exact channel on all 81 matrix units. This establishes constructor reuse. The projector argument, strength, branch routing and assembly are supplied by the new harness. No inspected native caller connects these interfaces this way.

The unchanged direct_rotation helper also reconstructs the g=3/4 isometry from its supplied lifted input projector I tensor |u><u| and its supplied target W_g W_g†, with maximum entry error below 5e-16. It receives the already selected target. Direct rotation between orthogonal S and T rejects, and the lifted g=1 endpoint also rejects because its required positive-definite condition fails. These are expected source-boundary controls. Computing a polar or direct rotation after providing the desired target cannot establish how that target is acquired.

The stock writer's symmetric pointer rays have Gram off-diagonal +1/2. The eta rays have -1/2. No fixed pointer-only unitary maps all the former to all the latter. In fact no deterministic pointer-only channel can do so. A Stinespring dilation mapping pure inputs to pure targets would require environment Gram entries equal to the overlap ratios, giving diagonal1 and off-diagonal-1. That matrix has a negative eigenvalue. Extra joint access or non-deterministic filtering changes the problem. The phase-free return uses the existing T part of the old record, rather than claiming to convert every quiet stock pointer into a loss reference for free.

## 6. Verification and remaining step

Run python check_environment.py in this directory. The script first verifies each source blob hash. Exact checks cover the isometry, full-space trace preservation, all six physical relabelings, all nine quiet matrix units, carrier populations, Kraus rank and reference states at four strengths including zero and full restoration. It also checks the phase-free formula and executes the two original source constructor comparisons. Results are saved in results.json and results.log.

This is a conditional recovery recipe and a resource-conditioned selection of its return sector. It narrows the mathematical binding problem by avoiding complementary-ray phases and absorber-axis identification. The missing physical work is to establish access to the actual T test, a fresh usable pointer or an equivalent physical environment, the conditional record rewrite, its strength and the live rule that invokes it. Existing square-zero loss branches also remain non-idempotent if a separate primitive-repeatability axiom were imposed on them. The recipe does not silently change that axiom.
