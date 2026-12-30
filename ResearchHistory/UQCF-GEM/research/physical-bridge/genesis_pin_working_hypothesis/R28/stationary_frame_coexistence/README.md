# Can the two compulsory structures fail to coexist?

F16/Q02-R28-STATIONARY-FRAME-COEXISTENCE · GPT · 30 December 2026 UTC · Independent study for review

**Answer for the original four states.** Their two required qubit descriptions coexist exactly. At unequal strengths the restrictions themselves pick out a unique matching even after the labels have been removed from the two lists, provided the intrinsic axes are retained. Every wrong pairing fails on the entire global spectral orbit. We derive the exact smallest discrepancy. The failure rules out an identification. It gives no reason for one state to turn into another.

[Working parent §§4.11 and 5.10.14.30–31](https://github.com/proteinfoldingengine/WetLabEngine/blob/e59528e7ec106cf155712c65f99b078adf8445ca/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Prior construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/15eb3802db7aa2610aa8c9a20a7919f5ba311fcd/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/indispensable_instance_multiplicity/README.md) · [Scope](SCOPE.md) · [Controls](CONTROLS.md) · [Exact verifier](verify.py) · [Replay](REPLAY.txt) · [Earlier test failures](FAILURES.md)

## 1. What would exclude a stationary explanation?

The input is the existing labeled tuple of four density matrices on one four-dimensional complex Hilbert space. A stationary realization here means one permanent assignment of all the original matrices and derived operators. For each original input one and the same density must give both of its restrictions. There is no comparison map or time label. We do not require a density matrix to equal four distinct density matrices at once.

There are three different questions.

- Can both structures exist as operators in one fixed realization of the complete data?
- Without being told which restricted descriptions belong together, which pairs can one density reproduce while keeping the original spectrum?
- If the descriptions were obtained separately from incomplete information, how much information about the original matrices suffices to guarantee a common realization?

Only the first question concerns the full, unaltered data directly. The second deliberately allows more candidates than exact global preservation does. The third checks whether an apparent conflict could arise from different completions of the information.

## 2. The two restrictions and the unique matching

Write $\sigma(v)=v_x\sigma_x+v_y\sigma_y+v_z\sigma_z$, and let $v$ range over the three unit coordinate vectors $x,y,z$ and $h=-(2,3,6)/7$. Section 4.11 gives

$$
4\rho_v-I=B_v=\operatorname{diag}(p\sigma(v),-q\sigma(v)),\qquad
0<q\le p<1,\qquad s=(p+q)/2,\quad d=(p-q)/2 .
$$

Use exactly the two frames of §5.10.14.30. Write $S_j=\operatorname{sign}B_j$ and $T_j=[S_k,S_l]/(2i)$ for cyclic $(j,k,l)$ on the leaves. Their labels are fixed by the three different overlaps with the hub. The frames are $(T_x,T_y,T_z)$ and $(S_x,S_y,T_z)$. In the displayed coordinates $T_j=\operatorname{diag}(\sigma_j,\sigma_j)$ and $S_j=\operatorname{diag}(\sigma_j,-\sigma_j)$. These are two overlapping qubit algebras, with no assumed tensor split. They share $T_z$.

Their complete restrictions, given by the three expectations of each frame, are the Bloch vectors

$$
a_v=dv,\qquad b_v=(s v_x,s v_y,d v_z).
$$

**Coexistence.** For each $v$ the original $\rho_v$ realizes $(a_v,b_v)$ exactly. Keeping every matrix in place preserves all mixed words, including those involving both frames. Arbitrary common relative scalar rephasings of the two sectors also leave all original matrices fixed. No extra state or physical action is needed.

**Pairing test.** Keep the two frames fixed. For a proposed pair $(a_v,b_w)$ ask for any density $\eta$ on the same carrier whose spectrum is that of the original inputs and whose frame restrictions equal this pair. The admissible spectrum is $(1+p,1+q,1-q,1-p)/4$. No assumption that $\eta$ is block diagonal is made.

If $d>0$, disagreement on $T_z$ excludes every off-diagonal pair except $(x,y)$ and $(y,x)$. For either exception let $i$ be the first leaf and $j$ the second. The two signs $U=T_i$ and $V=S_j$ anticommute. Every normalized real combination is a traceless involution with two positive and two negative eigenvalues. Its expectation in $\eta$ is bounded above by $s$, since its positive projector has weight at most the sum of the two largest eigenvalues. To see this directly, in the eigenbasis of $\eta$ the projector's diagonal lies in $[0,1]$ and sums to two. Maximizing the weighted sum fills the two largest entries first. Therefore

$$
\langle U\rangle_\eta^2+\langle V\rangle_\eta^2\ \le\ s^2 .
$$

The required point $(d,s)$ is outside this disk. So exactly the four diagonal pairs survive, and just one of the 24 bijections works. At $d=0$ all $a_v$ vanish, and $\rho_w$ realizes $(a_v,b_w)$ for every $v,w$. All 16 labeled pairings and all 24 labeled bijections then work. Permutations of identical descriptions do not represent different physical events.

## 3. Sharp distance to a wrong pairing

For a candidate $\eta$ define the error as the larger of the two qubit trace distances,

$$
E_{vw}(\eta)=\tfrac12\max\{|a(\eta)-a_v|,\ |b(\eta)-b_w|\}.
$$

This convention uses Euclidean distances of the Bloch vectors. The exact smallest error over all wrong labels and isospectral candidates is

$$
\boxed{\displaystyle \min_{v\ne w}\min_{\eta:\,\operatorname{spec}\eta=\operatorname{spec}\rho_v}
E_{vw}(\eta)=\frac{p-\sqrt{p^2-2d^2}}4 .}
$$

The minimization measures a separation between data sets. It supplies no physical optimization law.

**Lower bound.** For a crossed pair the two relevant expectations must lie within $t=2E$ of $d$ and $s$ respectively. For $t\le d$, the first intersection of that square with the disk satisfies $(d-t)^2+(s-t)^2=s^2$. Its smaller root is

$$
t_*=\frac{p-\sqrt{p^2-2d^2}}{2}
=\frac{d^2}{p+\sqrt{p^2-2d^2}} .
$$

A larger $t>d$ cannot improve this. A mismatch on the shared axis gives $E\ge d|v_z-w_z|/4\ge 3d/14$. For $d>0$ this exceeds $t_*/2$ since $d/p<1/2$ gives $t_*/(2d)<1/[4(1+1/\sqrt2)]<3/14$.

**Attainment.** In the original sector coordinates, set

$$
G=(d-t_*)U+(s-t_*)V,\qquad
R=\begin{pmatrix}0&\sigma_i\\ \sigma_i&0\end{pmatrix},\qquad
\eta_*=(I+G+dR)/4.
$$

Then $G^2=s^2I$, $R^2=I$, $[G,R]=0$, and $G,R,GR$ are traceless. All four simultaneous sign projectors of $G/s$ and $R$ thus have trace one. The spectrum of $\eta_*$ is $(1\pm s\pm d)/4$ with independent signs, exactly the original spectrum. The off-sector term is invisible to both frames. Their two target vectors are each shortened along the required axis by exactly $t_*$, and both sector weights are $1/2$. This proves equality. The construction works in either crossed direction and hence also realizes the smallest worst-pair discrepancy for a nonidentity bijection by exchanging $x,y$ and keeping $z,h$ fixed, with separate candidate densities per pair.

**Why the scope matters.** For $d>0$ this minimizing comparator has sector coherences absent from the original family. It proves sharpness in the relaxed orbit only. We never substitute it into the stationary realization of the actual data. With the spectrum condition dropped, $(I+dU+sV)/4$ fits the two crossed restrictions exactly because $d^2+s^2=(p^2+q^2)/2<1$. Its spectrum differs from the original for $d>0$. The crossed incompatibility is therefore a real restriction of the supplied spectral data.

## 4. Can two independent reconstructions conceal a stronger conflict?

**Fourth-order determination for this family.** Suppose two four-dimensional Hermitian tuples each match the original complex ordinary traces of every ordered word of length at most four in the centered matrices $B_i$. Then both are simultaneously unitarily equivalent to the original tuple. Thus two structures separately derived covariantly from such reconstructions can be expressed together on the original carrier, without increasing dimension or changing a single global operator there. This statement does not prescribe independent extra mixed moments between free auxiliary choices.

**Proof.** Write $A_i$ for one matching tuple. The squared Hilbert–Schmidt norms of the following defects vanish, because each expands into the assumed traces and vanishes for the original tuple.

$$
7A_h+2A_x+3A_y+6A_z,\quad A_i^2-A_j^2,\quad
A_i A_j+A_j A_i\quad(i\ne j\text{ among the three leaves}).
$$

The common square $Q$ commutes with every leaf. On any positive eigenspace of $Q$ the normalized leaves are three anticommuting signs. One exchanges the two eigenspaces of another, so this space has even dimension. Also

$$
\operatorname{rank}Q\ge\frac{(\operatorname{Tr}Q)^2}{\operatorname{Tr}Q^2}
=\frac{2(p^2+q^2)^2}{p^4+q^4}>2 .
$$

Hence the rank is four. On each positive eigenspace, put two normalized leaves in the form $\sigma_x\otimes I,\sigma_y\otimes I$ by identifying their eigenspaces in a Pauli basis. A third anticommuting sign must then be $\sigma_z\otimes J$ with $J$ a Hermitian involution. Diagonalizing $J$ produces two-dimensional Pauli blocks. The first two power sums of $Q$ give the two squared block scales $p^2,q^2$. The oriented trace $\operatorname{Tr}(A_x A_y A_z)=2i(p^3-q^3)$ fixes positive orientation on the larger block and negative on the smaller when $p>q$, or one of each at balance. These data determine the three leaves up to simultaneous unitary conjugacy. The hub is their prescribed linear combination. The result follows for both reconstructions.

**Degree three fails even with the individual spectra fixed.** At $p=q=r$ replace the first direction of each block by $x^\pm=(2,\pm2,\mp1)/3$, keep $y,z$ unchanged and rebuild the hub in each block by the same linear dependence. Retain the overall minus sign of the second block. Both new hub directions are unit, since $x^\pm$ are perpendicular to $3y+6z$. The mean of the two direction Gram matrices equals the original Gram, so all quadratic traces agree. Traces of cubic Pauli products are twice $i$ times the oriented volume. The two new blocks have the same determinant $2/3$ relative to the original coordinate frame, so the cubic contributions cancel, just as in the original balanced case. All individual spectra are unchanged. But

$$
\operatorname{Tr}\big((A_x A_y+A_y A_x)^2\big)=64r^4/9
$$

instead of zero. The two tuples cannot be unitarily identified. Fourth order is sufficient and sometimes necessary across this family. No claim of minimality for every unequal strength pair is made.

## 5. Implication for physical initiation

The relationships exclude every wrong pairing at unequal strengths while admitting the original stationary matching. At balance even matching is ambiguous. With sufficiently complete joint information, two separately reconstructed intrinsic structures can be placed back in one unchanged realization. If an additional pairing is declared mandatory despite the discrepancy above, that enlarged set of requirements has no common realization. This alone supplies no transition, time, measurement, selected interaction or physical event.

The result is specific to the two frames, four original states and the stated data. It does not rule on every possible definition of a physical event.

**Next falsifier.** Remove the supplied relative identification of the two transverse coordinate systems. Retain their separate intrinsic geometries and the common axis. Which wrong matchings survive, and can the original mixed moments eliminate them without putting the identification back by hand?
