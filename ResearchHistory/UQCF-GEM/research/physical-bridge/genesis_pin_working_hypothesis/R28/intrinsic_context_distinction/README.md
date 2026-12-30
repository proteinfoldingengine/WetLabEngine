# A forced separation without three shared roles

**F16/Q02-R28-INTRINSIC-CONTEXT-DISTINCTION** · Genesis Pin · GPT AI research · 30 December 2026 UTC · conditional analytical companion to [195] · independent review pending at freeze

In the four-role example, the data identify **which context surrounds each appearance**. They also force a nonzero separation between some representations of the same role, even when we are free to choose every context's frame. We can still make **any one named role** identical everywhere it occurs. The same density works throughout.

## What is given

Use [working R28 §§5.10.14.40–43](https://github.com/proteinfoldingengine/WetLabEngine/blob/b3ea369104ac2faf27e890c6382c964562770635/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#5101441-can-every-triple-fit-while-the-four-roles-disagree) and the [reviewed input of #765](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8233161605). This argument does not depend on #766.

The labels are 0,1,2,3. A face $F_k$ contains the three roles other than $k$. Each appearance has a unitary $V_{i,F}=A_{i,F}\oplus B_{i,F}$ on the original four-dimensional space. The density is $\rho=\operatorname{diag}(3,3,1,1)/8$. In each face and on each edge $ij$, the two dense blocks $X,Y$ of $V_jV_i^\dagger$ have prescribed entry magnitudes and prescribed entrywise ratios $Y_{rs}/X_{rs}$. No additional products between faces are inputs.

In each block the first row defines a rank-one projector onto its conjugate transpose. Write $u$ for the corresponding unit Bloch vector. Thus $P=(I+u\cdot\sigma)/2$. In particular, a normalized first row proportional to $(1,z)$ gives

$$
u(z)=\frac{(2\operatorname{Re}z,-2\operatorname{Im}z,1-|z|^2)}{1+|z|^2}.
$$

The templates use $z=(0,1+i,1-i,2i)$ and $w=(0,2,-1+i,1+i)$. Their Gram matrices $G,H$ have diagonal 1. Here are the edges, with a score derived below.

| $ij$ | $G_{ij}$ | $H_{ij}$ | $2025 k_{ij}$ |
|---|---:|---:|---:|
| 01 | −1/3 | −3/5 | 351 |
| 02 | −1/3 | −1/3 | 225 |
| 03 | −3/5 | −1/3 | 603 |
| 12 | 1/9 | −1/3 | 75 |
| 13 | 11/15 | 11/15 | 1089 |
| 23 | −1/3 | 1/9 | 175 |

Each face has a nonsingular three-vector Gram matrix in each block. Hence its vectors are images of the template under a unique orthogonal map once the three images are specified. Record determinant +1 by 0 and −1 by 1. Complex conjugation of the template realizes a reflection. Row phases leave the vectors fixed and a common right unitary realizes any proper rotation. These exhaust the freedoms of the projectors with a given orientation.

The ratio phases fix the following bits, in first and second block order.

| Omitted role | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Only allowed pair | 00 | 10 | 11 | 01 |

For reproducibility, seed.py contains the six phase triples $(t,u,v)$ in SPEC. The desired phase in entry $(r,s)$ is that of $t\bar v^r u^s$ with zero-based indices. Divide it by the phase from the candidate oriented frames. The result must factor as $f_j(r)\overline{f_i(s)}$ for relative row phases. Merging components with the required phase offsets solves the equations exactly. A conflicting cycle rejects the choice. The solver tests all four choices on each face, and the explicit lifts check the prescribed data. The orientation table is derived from these phases. Edge magnitudes alone would be insufficient.

## 1. The contexts can be told apart

Let $Z=\operatorname{diag}(1,-1)$ and $S_i=V_i^\dagger(Z\oplus Z)V_i$ inside one face. Define

$$
k_{ij}=\operatorname{Tr}\!\left[\rho\left(\frac{S_iS_j+S_jS_i}{2}\right)^2\right]
       =\frac{3G_{ij}^2+H_{ij}^2}{4}.
$$

The anticommutator divided by two is the scalar dot product times the identity in each block, by the Pauli relations. The weights are the traces of the two spectral blocks of the given density. The second formula shows that the score needs only magnitudes, since $G_{ij}=2|X_{00}|^2-1$ and likewise for $H$. It survives common right factors, row phases and even independent row exchanges when evaluating the squared dots. The latter exchanges need not preserve the original phase table.

For the appearance of role $d$ with neighbors $i,j$, use their unordered pair of incident scores or simply the sum $L=k_{di}+k_{dj}$. Here is $2025 L$.

| Role | $F_0$ | $F_1$ | $F_2$ | $F_3$ |
|---|---:|---:|---:|---:|
| 0 | — | 828 | 954 | 576 |
| 1 | 1164 | — | 1440 | 426 |
| 2 | 250 | 400 | — | 300 |
| 3 | 1264 | 778 | 1692 | — |

All twelve are distinct. The least gap is $26/2025$ overall and $2/81$ within a role. Two contexts for one role share an incident edge, so any common strictly monotone change of the edge scores still separates those two sums. The numerical gaps use this particular normalization. This constructs an invariant from supplied data, without asserting a unique scoring law.

**Why this does not locate the split.** For any chosen $d$, replace all three operators of each incident face by

$$
V'_{i,F}=V_{i,F} V_{d,F}^\dagger W_F
$$

for any block unitary $W_F$. Every within-face overlap is exactly unchanged and $V'_{d,F}=W_F$. Take a common $W_F$ to make that role identical or choose three different projectors in each block. This holds even with the full overlap matrices fixed inside faces. The score distinguishes surroundings even when the operator is identical. The ability to do this for any one label does not allow it for all labels simultaneously.

## 2. Six assignments remain necessary after phases are discarded

Count distinct (role, projector) pairs in either block, across the twelve appearances. With at most five assignments, three roles are fixed across their faces and the remaining role $d$ has at most two versions. Two of its three faces agree on $d$. Those two faces and $F_d$ then use four common vectors and cover every edge. Their full Gram matrix equals the template, hence one orthogonal map works for all three faces. Their orientation bits in that block must agree. For either block the orientation table has two zeros and two ones, a contradiction.

Six are attainable in both blocks simultaneously. Pick any $F_d$ as a reference. Each other face shares two roles with it. Overlaps on that pair can be aligned using diagonal phases on the two roles, applied identically in both blocks. Indeed, for a dense two-by-two unitary the cross ratio $X_{00}X_{11}/(X_{01}X_{10})$ is negative real with magnitude fixed by the moduli, by row orthogonality. The entrywise quotient of the target and source first blocks therefore factors into row and column phases. The prescribed ratios make those phases work in the second block. A common right factor now aligns both operators. Repeating for each remaining face fixes the three reference roles. The lower bound forces three versions of $d$ per block. The verifier constructs all four choices.

The minimum is also six for ordered pairs of projectors, and even if the two rows may be exchanged **together** in both blocks at each appearance. For the latter comparison identify $(u,v)$ with $(-u,-v)$. At cost at most five, the same three faces would agree on all shared paired classes. They have a common central role. Choose one overall sign per face to align its vector pair across the three faces. Each other shared role must now agree in sign because its dot product with the center is fixed and nonzero. This gives a common realization of the vectors on those three faces after the sign choices. Negating a whole face toggles both orientation bits. Their exclusive-or is unchanged and would have to agree on those three faces, contradicting the two-plus-two parity split. This argument changes representatives for comparison only.

## 3. A quantitative bound without fixing any role

In **each block**, in every allowed realization, at least one pair of appearances of the same role has ordered first-row projector trace distance

$$
D(P,Q)=\tfrac12\lVert P-Q\rVert_1\ \ge\ \frac{\sqrt{29}-\sqrt5}{12}\ \approx\ 0.262425 .
$$

The role and pair may differ by block. This lower bound is not claimed sharp. It removes the shared-triple premise of §5.10.14.43 for an existential separation. The stronger bound there applies to all three comparisons of the specified fourth role under its premise.

**Within-face rotations.** Role 0 is the unique role with all three incident dot products negative in both templates. We use it to select a triangle of faces from the data. We impose no equality of its three representatives. In one block let $K=G$ or $H$. In one face write $u$ for its center vector and $v_i,v_j$ for its two neighbors. Form proper frames

$$
e_i=\frac{v_i-K_{0i}u}{\sqrt{1-K_{0i}^2}},\qquad
T_i=(e_i,\ u\times e_i,\ u).
$$

Within the face, $T_i^T T_j$ rotates about the third coordinate. Its complex phase is

$$
r_{ij}=\frac{K_{ij}-K_{0i}K_{0j}+i\,\det(u,v_i,v_j)}
{\sqrt{(1-K_{0i}^2)(1-K_{0j}^2)}} .
$$

The orientation bit determines whether the actual determinant has the native sign or its opposite. Its absolute value is the square root of the triple Gram determinant. The three angles in units of $\pi/4$ are

| Block | $1\to2$ in 012 | $2\to3$ in 023 | $3\to1$ in 031 | Product |
|---|---:|---:|---:|---:|
| First | 2 | 3 | −1 | −1 |
| Second | 3 | 2 | −1 | −1 |

Reversal conjugates the product. Both products remain −1. Only rotations internal to each face enter this test. The cycle orders the factors for calculation and has no temporal meaning.

**Cost of matching the frames.** In any realization, interleave these three rotations with the changes $B_i=T_{\mathrm{prev},i}^T T_{\mathrm{next},i}$ between the two frames for edge $0i$. For instance the rotation from 1 to 2 is followed by $B_2$, then the rotation from 2 to 3. The six factors telescope to identity. Write $\theta_i$ for the principal angle of $B_i$. The principal rotation angle gives a bi-invariant distance on $SO(3)$ by taking the angle of the relative rotation. Equivalently it is the greatest spherical displacement of a unit vector, so it satisfies the triangle inequality. Deleting the three changes one at a time gives

$$
\pi\le\theta_1+\theta_2+\theta_3 .
$$

The proper rotation carrying the two old endpoint vectors to the new ones is $T_{\mathrm{next},i} T_{\mathrm{prev},i}^T$, with the same angle, since the dot product is fixed. Let $\delta$ be the largest of the six endpoint trace distances, two per change. For a unit vector $w$ and rotation axis $n$, half the Euclidean displacement is $\sin(\theta_i/2)\sqrt{1-(n\cdot w)^2}$. This equals the trace distance of the associated projectors. The largest eigenvalue of $uu^T+v_iv_i^T$ is $1+|K_{0i}|$. Summing the squared displacements of the two endpoints gives

$$
2\delta^2\ge(1-|K_{0i}|)\sin^2(\theta_i/2).
$$

In both blocks the three multipliers $\sqrt{2/(1-|K_{0i}|)}$ are $\sqrt3,\sqrt3,\sqrt5$ in some order. If $\delta\ge1/\sqrt5$ the claim follows immediately. Otherwise

$$
2\arcsin(\sqrt3\delta)+\arcsin(\sqrt5\delta)\ge\pi/2.
$$

Taking cosines of the inequality after moving the last term to the right gives $1-6\delta^2\le\sqrt5\delta$. The positive root yields the stated bound. The individual distances can depend on the chosen frames. The inequality holds for every choice.

## 4. How much row information matters

**Exploratory corollary after the main runs.** For a pair of appearances compare the two blocks using the larger of their two projector distances, minimized over one simultaneous row reversal on the second appearance. At least one of the same six comparisons must have this distance at least

$$
b=\sin(\pi/12)/\sqrt5=(\sqrt{30}-\sqrt{10})/20\approx 0.11575 .
$$

Suppose all six distances were smaller. At each change choose a minimizing sign for the center. The three center signs must multiply to +1. Otherwise following them around the loop connects a unit vector to its negative with Euclidean length less than $6b<2$. Thus choose one sign per face to respect all three center matches. These signs must also respect each neighbor match. If the neighbor needed the opposite sign, the endpoint dot product would change from $K_{0i}$ to $-K_{0i}$ in the comparison with both endpoints close. Its change is at most the sum of the two Euclidean displacements, less than $4b<2/3$, impossible since $|K_{0i}|\ge1/3$.

Negating a whole face conjugates its rotation phase in both blocks. Across the eight sign choices, the two principal angles of the remaining products, in units of $\pi/4$, are $(4,4),(2,2),(0,2),(2,0)$, each twice. Thus in at least one block the sum of the three change angles is at least $\pi/2$. One change has angle at least $\pi/6$. The endpoint inequality then gives distance at least $b$, a contradiction.

**Independent row exchanges erase the obstruction at projector level.** Start from the explicit face lifts in seed.py. In each conjugated block multiply all operators on that face on the right by the same matrix $J$ with rows $(0,1)$ and $(-1,0)$. A first row proportional to $(1,\bar z)$ becomes proportional to $(-\bar z,1)$, orthogonal to $(1,z)$. All actual within-face overlap matrices stay fixed. Each label now has one unordered projector pair per block. Four assignments suffice if row order is forgotten separately in each block. This comparison discards the pairing between blocks. It does not give a single common operator realization of the original data.

## Physical scope

All operators can be specified together on one unchanged density. Each unitary commutes with $\rho$, and conjugation by its adjoint exactly inverts conjugation on every matrix. Taking the identity throughout also retains the complete state and all the specified relationships. There is no inference from equal spectra to a physical history. No measurement, observer, trigger or execution of any operator enters the proof. The result is conditional on the labeled faces, the two fixed spectral blocks, the pair data and the stated comparison rule. It establishes a difference among representations, without requiring a change of the state or an event.

**Next falsifier.** Can the exact paired entry data themselves force a unique correspondence of rows across the spectral blocks when all admissible relabelings are included? Try to construct inequivalent correspondences preserving every input. The independent-exchange control shows exactly what can disappear if that correspondence is lost.

See [controls and reproducibility](CONTROLS.md).
