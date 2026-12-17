# Which differences does coherence require?

UQCF-GEM · December 16, 2026 · Exploratory mathematics · Independent scientific review pending

[Question and controls](DISTINGUISHABILITY_QUESTION.md) · [Parent calculation](COHERENCE_MAINTENANCE.md) · [Phase convention](PHASE_REFERENCE_AUDIT.md) · [Replay](coherence_distinguishability.py)

**The answer depends on what is incompatible.** An arbitrarily small phase difference can violate the exact data with zero change in every single-system state. In contrast, removing one particular coherence forced by those data requires a finite change in at least one single-system state. Which single system changes is undetermined. None of this requires the system to perform a comparison.

The strongest local result uses the three individual density matrices without the original pair scores. When all three individual states are supported on the two aligned levels, they force this particular coherence exactly when the endpoint densities differ. No pair of the three individual descriptions suffices for our example. Knowing a joint two-body density is a stronger condition.

| Alternative to the reference state | Smallest possible largest change among A, B, C |
|---|---:|
| Violates at least one exact data constraint | 0, attained |
| Lacks the specified coherence, middle support fixed inside the old plane | $3/28\approx0.107143$ |
| Lacks the specified coherence, all four levels available | $0.014315600678$ |
| Orthogonal to the original state | $2/21\approx0.095238$ |

These are distinct comparison classes. Each number uses trace distance $D(\rho,\sigma)=\|\rho-\sigma\|_1/2$ between reduced states, where 0 means identical and 1 means orthogonal supports. All four bounds have explicit attaining examples below. The rows describe different possible states, without assuming any state was transformed into another. The physical ability to read a difference requires a separate account of available operations. See [Watrous, chapter 3](https://johnwatrous.com/wp-content/uploads/TQI.pdf#page=132) for the operational interpretation when a state discrimination task is actually supplied.

## 1. Which coherence?

The reference state already follows from the [preceding Bell data](TRANSFORMATION_BOUNDARY.md). In the inherited frame let $|\Phi\rangle=\sum_{i=0}^3|ii\rangle/2$, and let $P,Q$ be its projectors on AB, BC with spectator identities. Write $S$ for exchange of the endpoints A and C. Define

$$
|\psi\rangle=(3|000\rangle+2|110\rangle+|011\rangle)/\sqrt{14},\qquad \rho=|\psi\rangle\langle\psi|.
$$

The scores are $p=25/56,q=16/56$. The single-system states are diagonal with entries $(10,4,0,0)/14$, $(9,5,0,0)/14$, $(13,1,0,0)/14$ respectively.

The odd sector $O=(I-S)/2$ consists of vectors that change sign when A and C are exchanged. Inside it, $M$ projects onto the eigenvalue $3/4$ of $P+Q$. Its orthogonal companion $N=O-M$ is invisible to both pair projectors. The specific coherence in question is the cross block $M\rho N$. Write

$$
\mathcal Z=\{\sigma\ge0:\operatorname{Tr}\sigma=1,\ M\sigma N=0\}.
$$

Here "missing coherence" always refers to this particular block unless stated otherwise. A member of $\mathcal Z$ can have other forms of coherence. A state diagonal in the product basis can still have this block. In particular the diagonal part of $\rho$ has the same three individual states and $\|M\operatorname{diag}(\rho)N\|_1=5\sqrt2/84$. Even a product of the three mixed marginals satisfies the single-system data. This result is specific to the inherited relational decomposition and does not certify entanglement from one-body data. The stronger original Bell scores do require entanglement.

## 2. Why the three individual states suffice

Let $R$ denote the middle support projector on labels 0 and 1, lifted to the full space. Let $J_B=I-R$. Use $J_A,J_C$ likewise for the empty directions at the endpoints. The aligned binary block $\Pi=(I-J_A)R(I-J_C)$ is forced by the three marginal supports and positivity. For $i=0,1$ take $j=1-i$ and put

$$
f_i=(|jji\rangle-|ijj\rangle)/\sqrt2,\qquad
g_i=\sum_{s=2,3}(|ssi\rangle-|iss\rangle)/2.
$$

Let $F,G$ project onto the respective two-dimensional spans. Direct contraction gives $F=\Pi O$ and the following unit vectors in the two odd sectors.

$$
m_i=(f_i+\sqrt2 g_i)/\sqrt3\in M,\qquad
n_i=(\sqrt2 f_i-g_i)/\sqrt3\in N.
$$

Thus for every state $\tau$ on the binary block, with $w=\operatorname{Tr}(O\tau)$,

$$
\|M\tau N\|_1=\frac{\sqrt2}{3}w .
$$

Indeed the cross block is $\sqrt2/3$ times $F\tau F$ between two isometric copies of the odd plane. Its trace norm follows from positivity. Absence of this coherence is equivalent on the block to support entirely in the exchange-even subspace. Such states have identical endpoint marginals. Conversely if the two endpoint states agree, use their common spectral decomposition $\sum_i \lambda_i |v_i\rangle\langle v_i|$. A mixture of $|v_i\rangle_A|v_i\rangle_C$ with weights $\lambda_i$ tensored with the required B state is exchange-even. This proves the criterion in the opening paragraph. It connects directly to the antisymmetric cost in [Friedland, Eckstein, Cole and Życzkowski](https://arxiv.org/abs/2102.07787). The extra step here relates that cost to the specific odd cross block.

For the given endpoint level-1 populations $a=4/14,c=1/14$, set $s=\Pr(A=1,C=1)$. The $10,01$ minor of the AC density matrix and positivity imply

$$
\frac{(\sqrt{a-s}-\sqrt{c-s})^2}{2}\le w\le
\frac{(\sqrt{a-s}+\sqrt{c-s})^2}{2}.
$$

The interval is widest at $s=0$. Varying the phase on $011$ in $\psi$ attains the whole range $1/28\le w\le9/28$. Thus the minimum required cross norm is $\sqrt2/84$. The state of B inside its plane did not enter the bound.

**Dropping any one of the three single-system descriptions.** To keep A and B, use equal, symmetrically correlated endpoints with the specified A density as above. Similarly for B and C. To keep A and C, place the two occupied B directions on labels 2 and 3 and use a product state. Both Bell projectors then vanish on its support. This last example preserves even the spectrum of each individual state. Relative alignment in the inherited Bell convention matters.

### Fixed middle plane, unrestricted endpoints

If $\sigma\in\mathcal Z$ and $R\sigma R=\sigma$, then $\operatorname{Tr}(G\sigma)=0$. More generally the expressions for $m_i,n_i$ give

$$
\operatorname{Tr}(F\sigma)\le 2\operatorname{Tr}(G\sigma)
$$

because the cross expectations between $M$ and $N$ vanish. Therefore the aligned binary part is exchange-even. Let $A_1$ and $C_0$ denote the single-site level projectors with those indices. On that even part $\langle A_1+C_0-I\rangle=0$. Outside the binary block with B still inside its plane, the same diagonal observable is nonpositive. Consequently $\langle A_1+C_0\rangle_\sigma\le1$. The target exceeds 1 by $3/14$. At least one of A, C must differ by $3/28$ in trace distance. The symmetric endpoint construction with their average density and unchanged B attains equality.

## 3. Exact local separation even with no support restrictions on the alternative

Let $d_*=\min_{\sigma\in\mathcal Z}\max_{X=A,B,C}D(\rho_X,\sigma_X)$. The following certificate uses a sum of three commuting one-site projectors. It does not include a joint interaction term. The numbers fix the optimal mathematical bound and carry no prescription to implement it.

For $1<k<2$ set

$$
h=\frac{2k}{k-1},\qquad
\alpha=\frac{2h-k+\sqrt{4h^2+k^2}}{2}.
$$

Every $\sigma\in\mathcal Z$ satisfies

$$
\langle A_1+k C_0+\alpha R\rangle_\sigma\le k+\alpha.
$$

To prove it write $B'=A_1-k C_1$. On the binary block $B'\le h F$ in compression. On the $10,01$ endpoint coordinates the positive difference has matrix $(1,-k)^{\mathsf T}(1,-k)/(k-1)$, and the other entries have the required sign. On the complement,

$$
\alpha J_B+k J_C-B'\ \ge\ 2hG
$$

in compression. Indeed on the four labels defining $g_0$ the diagonal penalties are $\alpha,\alpha+k$ twice each. Their harmonic mean is $2h$. For $g_1$ the two penalties are $\alpha+k,\alpha+k-1$, giving at least this harmonic mean. Weighted Cauchy–Schwarz on each set of labels gives the stated rank-one bounds. The remaining exterior penalties are nonnegative. Summing the blocks and using $\langle F\rangle_\sigma\le2\langle G\rangle_\sigma$ gives the certificate because $C_1+J_C=I-C_0$.

Each local projector's expectation differs by at most the corresponding trace distance. The target exceeds the certificate by $(4-k)/14$. Hence

$$
d_*\ge\frac{4-k}{14(1+k+\alpha)}.
$$

**Attainment.** Put $u=(k-1)(\alpha+k)/[2(2\alpha+k)]$ and $v=(k-1)\alpha/[2(2\alpha+k)]$. Use the root $k^2+10u^2+2v^2=4$ in $(1,2)$. It exists by continuity. It is unique because with $x=k-1$ and $\eta=x/(4+\sqrt{16+x^2})$, the two quantities $u,v=x(1\pm\eta)/4$ are strictly increasing, using $0<x\eta'\le\eta<1/8$.

Define the unnormalized vector and scalar

$$
|V\rangle=k|110\rangle+|011\rangle-u(|220\rangle+|330\rangle)+v(|022\rangle+|033\rangle),
\qquad t=\frac1{14(1-2u^2)}.
$$

Take $\sigma_*=t|V\rangle\langle V|+2v^2t|010\rangle\langle010|$ plus the remaining probability on $000$. The remainder is $1-5/14-2t(u^2+v^2)>0$. All three components are killed by $M$ since $k-1-2u-2v=0$. All one-site densities are diagonal. The probabilities of $A_1,C_1,J_A,J_B,J_C$ are respectively $tk^2,t,2tu^2,2t(u^2+v^2),2tv^2$. B retains its level-1 probability. Every local distance equals $2t(u^2+v^2)$ and the certificate saturates, using $\alpha u=(\alpha+k)v$. Therefore

$$
k\approx1.841186029473,\quad \alpha\approx7.930349260340,\quad
d_*=2t(u^2+v^2)\approx0.014315600678 .
$$

The same number is the optimal guaranteed gap for a convex combination of individually bounded single-site effects. The displayed weighted sum divided by $1+k+\alpha$ attains it. The state $\sigma_*$ bounds every such combination from above. There is no implied physical combining device.

## 4. A shorter certificate when the B plane is known

The AB score alone suffices in the specified plane. For any $\sigma\in\mathcal Z$ supported there, $p'=\operatorname{Tr}(P\sigma)\le3/8$. The target has $25/56>3/8$. By contrast the full BC density alone permits zero odd cross coherence. The vector

$$
(3|000\rangle+|011\rangle+|110\rangle+\sqrt3|210\rangle)/\sqrt{14}
$$

has exactly the target BC density and is killed by $M$.

For the proof, $X=2RPR$ is a projector on the span of $a_i=(|00i\rangle+|11i\rangle)/\sqrt2$ for all four indices. The range of $RM$ has projector $F'$ onto the normalized differences $a_i-Sa_i$. The squared overlap of $a_i$ with that difference is $1/4$ for $i=0,1$ and $1/2$ for $i=2,3$. Directly $RMJ_BMR=2F'/9$. In a state supported on $R$ the $M$ and $N$ contributions in $J_B$ cancel because $S$ commutes with $R$. Explicitly $J_BM\sqrt\sigma=-J_BN\sqrt\sigma$. For $\sigma\in\mathcal Z$ the two sides have zero cross inner product, so both vanish. Thus the state avoids $F'$. The largest compressed score on that complement is $(1-1/4)/2=3/8$, attained by $(2|000\rangle+|110\rangle+|011\rangle)/\sqrt6$.

## 5. Exact-data violations and orthogonal alternatives

For phase variants $(3|000\rangle+2e^{i\theta}|110\rangle+e^{i\phi}|011\rangle)/\sqrt{14}$ the three singles are unchanged. The pair scores are $(13+12\cos\theta)/56$ and $(10+6\cos\phi)/56$. Nonzero arbitrarily small phases violate the exact data. Each pair retains just one off-diagonal comparison, giving

$$
D_{AB}=\tfrac67|\sin(\theta/2)|,\quad
D_{BC}=\tfrac37|\sin(\phi/2)|,\quad
D_{AC}=\tfrac27|\sin((\theta-\phi)/2)|.
$$

The squared global distance is the sum of their squares by the pure-state overlap formula. These states still have the required odd coherence. They cannot establish the cost of removing it.

For **any** competing density $\tau$, let $H$ count factors outside their level 0 by summing the three one-site projectors. Then

$$
\rho\ge\tfrac27(I-H).
$$

On the span of $|000\rangle$ and $(2|110\rangle+|011\rangle)/\sqrt5$ the difference is the outer product of $(\sqrt5,3)/\sqrt{14}$. On its complement $H\ge1$. Matching the singles gives $\langle H\rangle=5/7$ and therefore $\langle\psi|\tau|\psi\rangle\ge4/49$. By the pure-state trace distance bound $D(\rho,\tau)\le3\sqrt5/7$. Both limits are attained by the double sign flip. For orthogonality the expectation of $H$ must instead be at least one. Thus the sum of local distances must be at least $2/7$, with one at least $2/21$. The orthogonal vector $(4|100\rangle+\sqrt{19}|010\rangle+\sqrt7|001\rangle)/\sqrt{42}$ gives exactly $2/21$ at each site.

## 6. The difference depends on which observables are admitted

Here a gap means the reference expectation of a single effect $0\le E\le I$ minus its largest expectation on $\mathcal Z$. This mathematical comparison does not assume anyone measures the effect. The optimal gap is bounded above by the distance to any particular competitor because $\operatorname{Tr}[E(\rho-\sigma)]\le D(\rho,\sigma)$.

| Allowed mathematical descriptions | Largest guaranteed gap |
|---|---:|
| Algebra generated by $P,Q$ alone | 0 |
| Convex combinations of one-site effects | 0.014315600678 |
| All effects invariant under endpoint exchange | 0.016835875743 |
| All effects | 0.031608939085 |

These sets do not form a nested chain. In particular the one-site certificate distinguishes the roles of the endpoints. The zero for the pair algebra is consistent with section 4 because the latter adds information about B's support.

**Pair algebra.** Let $K$ project onto the sum of the two Bell ranges. The state $K\rho K+(I-K)\rho(I-K)$ belongs to $\mathcal Z$ and agrees with $\rho$ on every word generated by $P,Q$, which are block diagonal across this split. Even the whole algebra can therefore be blind. If we require the stronger absence of *all* cross terms between $K$ and $I-K$, the unrestricted minimum distance is $\sqrt{2666}/105$ since $\langle K\rangle_\rho=62/105$. The displayed state attains this value. For a lower bound take the projector onto the equal superposition of the normalized projections of $\psi$ on the two blocks. Its expectation is at most $1/2$ for every block-diagonal state and exceeds $1/2$ by this distance on $\rho$.

**Endpoint exchange symmetry.** Write $\psi=a m+b n+c r$ with normalized components in $M,N,I-O$ and positive coefficients $(a,b,c)=(1,\sqrt2,9)/\sqrt{84}$. For $L=MJ_BN$ the identity $LL^\dagger=2M/9$ follows from the eigenvalues $1/3,2/3$ of $MJ_BM$ on its range. The effect $[I-3(L+L^\dagger)/\sqrt2]/2$ is exchange-invariant and has expectation $1/2$ on all of $\mathcal Z$. On the reference the excess is $ab=\sqrt2/84$ since $\langle MJ_BM\rangle=1/126$ and the odd contributions cancel in $J_B$. For the upper bound take $\sigma=M\rho M+(I-M)\rho(I-M)$. Exchange averaging the difference leaves only the $M,N$ cross terms of trace norm $2ab$. Any invariant effect has the same expectation on the difference and its average.

**Unrestricted effects.** Let $d$ be the positive root of

$$
d^2+\tfrac12[1+(a-b)^2]d-ab=0.
$$

Take the unit vector $\eta=s(m+n)+tr$ with $s,t>0$ and $t/s=c(a+b)/(a^2+b^2+d)$. For any $\sigma\in\mathcal Z$, $\sigma_{mn}=0$. Positivity then implies

$$
\langle\eta|\sigma|\eta\rangle
\le (s\sqrt{\sigma_{mm}+\sigma_{nn}}+t\sqrt{\sigma_{rr}})^2\le s^2+t^2 .
$$

Substitution gives $\langle\eta|\rho|\eta\rangle=s^2+t^2+d$. For attainment mix the normalized vectors proportional to $s m+tr$ and $s n+tr$ with respective weights $[a+(a-b)d]/(a+b)$ and its complement. For this $\sigma$, multiplication gives $(\rho-\sigma)\eta=d\eta$. Subtracting a positive matrix from a rank-one projection leaves at most one positive eigenvalue. Since the trace difference is zero, the trace distance equals $d$. This also gives a nonorthogonal alternative with the specified coherence completely absent.

## 7. Verification and scope

Run in this directory with Python and NumPy. Neither network access nor an external AI is needed.

~~~sh
python3 -B coherence_maintenance.py
python3 -B coherence_distinguishability.py
~~~

The prior replay passed with maximum residual $3.13\times10^{-14}$. The [new script](coherence_distinguishability.py) uses seed 16122696 and tolerance $10^{-10}$. Python 3.12.16 and NumPy 2.3.5 produced the following first full run.

~~~text
Phase cases 96, mixtures 96, odd weight range [1/28, 9/28]
Orthogonal controls 64, minimum maximum single distance 2/21
Missing single controls 3, fixed B plane minimum 3/28
All levels k 1.841186029473, alpha 7.930349260340, sharp local minimum 0.014315600678
Unrestricted support perturbations 64
AB score threshold 3/8, opposite joint BC admits zero odd coherence
Missing odd cross term, unrestricted 0.031608939085, symmetric 0.016835875743, P/Q only 0
Missing entire active-inactive cross term 0.491745929273
Maximum absolute residual 1.78e-15
PASS
~~~

The SHA-256 of the new script is `59d4efe2d0043464d716400e9f2e5796296d7532fa15d57965443b6370fce064`. The sharp bound without support restrictions and the single-score threshold are additional exploratory results developed after recording the controls. A preliminary loose estimate for fixed scores used a factor $1/4$ in place of $2/9$ in a separate leakage inequality. This was corrected before numerical testing. No bound here relies on that estimate. Finite tests check the constructions. The algebra supplies the general statements. These are model results, without experimental or independent scientific certification.

**Consequence for the Genesis Pin.** The three local density matrices can collectively exclude the loss of a particular relationship. Even an additive expression in their entries certifies the exclusion. The result does not assign the comparison to a physical participant, give it access to those entries or require an event. The unchanged coherent description remains consistent. This leaves a precise question about whether any inherited participant actually has access to a sufficient distinction without being given a comparison rule.
