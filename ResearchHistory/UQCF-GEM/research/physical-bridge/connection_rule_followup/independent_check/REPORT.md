# Independent verification of the coordinate-pointer return

The candidate is valid. The claimed selection of c=-1/2 requires the physical dilation itself to respect the given pointer representation. Reduced-channel covariance and ancilla dimension alone do not imply that selection.

This is an independent reconstruction from the stated formula and matrices. The script imports no archive module or other agent's code. All 768 exact assertions in the final run passed. It is an in-session independent check, not external review, original-caller execution, or an existence proof for an available native connection.

## Full-domain channel

The system is R3 tensor C3. Let S=VV*, E=sum_j |jj><jj|, Q=I-E, and T=Q-S. The projectors S,T,E are mutually orthogonal and sum to I.

For 0<=g<=1 define A_g=S+sqrt(1-g)T+E and B_i=V(<i|_R tensor I_C)T. The return Kraus operators are C_i=sqrt(g)B_i.

The identity sum_i B_i*B_i=T and A_g*A_g=I-gT prove complete positivity and trace preservation on the full nine-dimensional space.

Every S-supported quiet state is fixed because A_gS=S and B_iS=0. The loss operators also annihilate E, and A_gE=E. Every Q-supported input remains in Q. At g=1 every Q-supported input is returned to S. Arbitrary E inputs remain in E, so this is not restoration of every full-domain input into S.

Every Kraus operator commutes with each carrier-coordinate projector I_R tensor |j><j|. Completeness then proves carrier-coordinate population preservation for every full-domain input.

For all six coordinate permutations, U_pi=P_pi tensor P_pi obeys U_pi V=V P_pi. The projectors S,T,E and A_g are invariant, while U_pi B_i U_pi*=B_pi(i). This proves channel covariance for all g. The script independently checks the full channel identity on all 81 matrix units for each of the six permutations at g=3/4.

The formula has no additional antisymmetric frame or return axis. It nevertheless inherits the factorization, coherent writer V, its phase structure, and the coordinate interpretation. The activity parameter g remains supplied.

## Gram classification

Use the cyclic antisymmetric vectors eta_j=(|j+1>-|j+2>)/sqrt(2) only as a calculational basis. Set J|j>=eta_j tensor |j>, so JJ*=T.

The claimed one-parameter family follows if all of these assumptions hold.

1. The survival Kraus operator is fixed to A_g, including its positive real coefficient on T.
2. Every loss operator annihilates S and E and returns T into S.
3. Carrier-coordinate populations are preserved for every allowed input.
4. The reduced channel is covariant under all six simultaneous permutations.
5. g>0.

Each loss operator must then have the form sqrt(g) sum_j b_(mu,j)|Vj><Jj|. Its Gram matrix Gamma is positive with unit diagonal. Full permutation covariance forces all off-diagonal entries to one real number c. Thus

Gamma(c)=(1-c)I+c11*, with -1/2<=c<=1.

Its eigenvalues are 1+2c on the constant vector and 1-c on the orthogonal plane. The partial-trace candidate has Gamma_ij=<eta_j|eta_i> and hence c=-1/2.

| c | Loss Kraus rank | Total channel Kraus rank for g>0 |
|---|---:|---:|
| 1 | 1 | 2 |
| -1/2 | 2 | 3 |
| Interior of the interval | 3 | 4 |

The independent identity sum_i B_i=0 also proves that the candidate loss span has rank two.

At g=0 the channel is identity with Kraus rank one. Its unused return Gram has no operational meaning, and the representation argument selects no c.

If return into S is omitted, if population preservation is required only on one fixture, if survival is variable, or if covariance is only cyclic, this one-parameter classification is not established by the proof above.

## Representation restriction and its limitation

The coordinate return operators L_j=|Vj><Jj| transform as U_pi L_j U_pi*=sign(pi)L_pi(j). An equivariant loss environment therefore carries a subrepresentation of sign tensor permutation, which decomposes into sign plus standard.

At c=1 the loss space is sign. At c=-1/2 it is standard. Interior c uses both.

An ordinary three-coordinate permutation environment has one invariant direction plus a two-dimensional standard plane. Its invariant pure quiet blank occupies the invariant direction. If the physical dilation intertwines this given permutation action, its orthogonal loss space has no sign component. Consequently c=-1/2 is the only member of the classified family supported by that physical representation.

This is stronger than covariance of the reduced channel. A c=1 channel has Kraus rank two and can be implemented inside any three-dimensional ancilla if the physical dilation is allowed to violate that ancilla's ordinary permutation action. An external symmetry reference could also change what can be implemented.

Therefore the uniqueness claim must explicitly assume an equivariant physical dilation, the inherited ordinary permutation representation, an invariant quiet blank, and absence of an extra symmetry reference. Dimension three by itself does not supply the result.

## Explicit isometry and resource accounting

Let u=(1,1,1)/sqrt(3) in the environment and define M_i=A_g/sqrt(3)+sqrt(g)B_i. The cross terms in sum_i M_i rho M_i* cancel because sum_i B_i=0. The resulting channel is exactly Phi_g.

Stack the M_i as environment blocks to obtain an isometry F from dimension 9 into dimension 27. Its meaningful actions are

F|Spsi>=|u> tensor |Spsi>,
F|Jj>=sqrt(1-g)|u> tensor |Jj> + sqrt(g)|eta_j> tensor |Vj>.

The eta_j lie in u-perpendicular. The script verifies F*F=I, these identities, and the physical dilation covariance under all six permutations at g=3/4.

This nontrivial channel has minimal pure-environment dimension three. The nine-dimensional output RC and the three-dimensional environment are distinct factors of this Stinespring construction. The already occupied R cannot automatically be counted both as output record and as discarded environment. An actual implementation must show how the additional space and its blank are supplied or reused.

The environmental projector onto u-perpendicular distinguishes return from quiet. Ordinary coordinate labels do not themselves distinguish these alternatives because the quiet blank has amplitude in all three coordinate labels. The invariant blank-versus-plane test is canonical in the assumed representation, but its actual readout remains an operation to account for.

## Exact fixture at g=3/4

Let H=[[79,0,0],[0,13,-8],[0,-8,16]]/108, z=VHV*, and Z=(z+Delta_R(z))/2. Use the prior closure operator X=0 direct_sum [[1/4,-1/6],[-1/6,5/9]].

| Quantity | Exact result |
|---|---:|
| Total return probability | 3/16 |
| Remaining T weight | 1/16 |
| Final S weight | 15/16 |
| Final E weight | 0 |
| Output rank | 6 |
| Carrier off-diagonal coefficient relative to H | 53/128 |
| Closure before | 485/3888 |
| Closure after | 1907/15552 |
| Closure decrease | 11/5184 |

The carrier output is

[[79/108,0,0],[0,13/108,-53/1728],[0,-53/1728,4/27]].

All populations are unchanged. The initial carrier off-diagonal is -1/27. Every S-supported quiet input is unchanged, as checked on all nine logical matrix units.

For this fixture and the classified c family, the carrier coherence coefficient relative to H is [6-g(1+c)+2sqrt(1-g)]/16. At c=-1/2, g=3/4 this equals 53/128. At g=1 it equals 11/32. The return probability is g/4 and residual T weight is (1-g)/4.

## Interpretation

The candidate is a valid conditional restoration channel. Once its survival operator, g, and the physical dilation representation are fixed, the representation restriction selects the c=-1/2 return. It does not derive availability of an environmental blank, a live joint connection, g>0, or execution. The family still includes identity at g=0.

The corrective branches also differ from unnormalized-repeatable atomic event branches. Every loss Kraus operator maps into S and annihilates S, so the product of any two loss Kraus operators is zero. The whole g=1 channel is idempotent, but individual return branches are square-zero. Existing repeatability axioms must be applied to the intended type of operation without silently substituting one condition for the other.

## Verification history

The first run passed the physical channel, full-domain covariance, fixture, and dilation assertions, then failed at a symbolic Gram-eigenvector assertion because structural equality compared differently factored expressions. The assertion was changed to simplify the difference and compare it with zero. No model, tolerance, or expected value changed. The final run passed all 768 assertions. See verify.py, results.json, and verification_notes.txt.
