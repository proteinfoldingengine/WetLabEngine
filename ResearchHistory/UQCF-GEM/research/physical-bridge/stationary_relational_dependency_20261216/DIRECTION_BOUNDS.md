# What can one local eigenvalue gap establish?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Main result](DIRECTIONS.md) · [Count theorem](COUNT_THEOREM.md) · [Checks](matched_checks.py) · [Recorded output](matched_checks.txt)

## 1. A sharp test using just one simple ray

Use the two groups from the [main study](DIRECTIONS.md), each with eigenvalues $0<a<b$, $a+b=1$ and gap $r=b-a$. Write the partial trace of a whole spectral projector $V_s$ on side A as

$$
\operatorname{Tr}_B V_s=(m_s I+u_s\cdot\sigma)/2,\qquad
m_s=\operatorname{rank}V_s,\qquad g_s=\|u_s\| .
$$

Here $\sigma$ is the vector of Pauli matrices. The length $g_s$ is the **unnormalized** difference of the two local eigenvalues. The normalized difference is $g_s/m_s$. Counting ignores zero lengths. The traceless parts of completeness and of the weighted sum give

$$
\sum_s u_s=0,\qquad \left\|\sum_s\lambda_s u_s\right\|=r.
$$

These two identities hold on a two-level constituent even without matching spectra, if r is that constituent's gap. They force at least two nonzero terms. If there are just two, $u_j=-u_i$ and $r=|\lambda_i-\lambda_j|g_i$. In particular each has length at least r. If $\Delta$ is the full spectral width, the stronger lower bound is $r/\Delta$. For any distinct i and j, subtracting $\lambda_j\sum_s u_s$ gives

$$
r\le \Delta\left(g_i+\sum_{k\ne i,j} g_k\right),\qquad
\sum_{k\ne i,j}g_k\ge r/\Delta-g_i\ge r-g_i .
$$

Thus $0<g_i<r$ certifies at least three directional levels without using $\Delta$ or comparing any eigenvectors. For the matched model this also certifies a mismatch by the [count theorem](COUNT_THEOREM.md).

**Sharpness for a single simple eigenray.** Suppose only the gap of one positive simple eigenray and the marginals are used. For each $g\in[r,1]$ put $\delta=r/g$, $t=(1-\delta)/4$ and set $C=0$. Use the following blocks on $P=(00,11)$ and $Q=(01,10)$.

$$
E=\begin{pmatrix} t/2&t/6\\t/6&t/2\end{pmatrix},\qquad
O=\frac12\begin{pmatrix}
1-t+r&\delta\sqrt{1-g^2}\\
\delta\sqrt{1-g^2}&1-t-r
\end{pmatrix}.
$$

The two group densities are unchanged. The E eigenvalues are $t/3,2t/3$ and those of O are $(1-t\pm\delta)/2$. For $g>r$ the smaller O eigenvalue is $3t/2$, so all four are positive and distinct. For $g=r$ the highest eigenvalue is one, and the kernel counts once. In either case the highest eigenray has local gap $r/\delta=g$ and the whole state aligns. A zero gap occurs on a simple E ray for $g>r$. Consequently the open interval $(0,r)$ is exactly the set of single-ray gap values that exclude all aligned explanations given only the matched marginals and that gap. Other spectral information may sharpen the test.

Every gap strictly inside the interval can occur. For example use

$$
v_\theta=\frac{\cos\theta\,|00\rangle+\sin\theta\,|01\rangle+
\sin\theta\,|10\rangle-\cos\theta\,|11\rangle}{\sqrt 2},
\qquad T_\theta=r|01\rangle\langle01|+2a|v_\theta\rangle\langle v_\theta|.
$$

The vector $v_\theta$ is maximally entangled, so the marginals match. For $0<\theta\le\pi/2$ the two positive simple eigenrays of $T_\theta$ vary continuously because the two defining rays have nonzero overlap and are independent. For $r>2a$ the smaller positive level tends to $v_0$ at $\theta=0$, with gap zero. At $\theta=\pi/2$ both positive rays lie in Q and have local gap $r/\sqrt{r^2+4a^2}>r$. This covers the inherited $r=51/67$. For general r a version with distinct weights is given by replacing $T_\theta$ by $sI+r|01\rangle\langle01|+c|v_\theta\rangle\langle v_\theta|$, with $0<c<\min(r,2a)$ and $s=(2a-c)/4$. The smaller of the two levels above s has endpoint gaps zero and $r/\sqrt{r^2+c^2}>r$. The intermediate value theorem gives every gap in $(0,r)$.

## 2. If excluded directions are not counted

A projector at eigenvalue zero records a property of the excluded subspace on the tensor product of the two marginal supports. It need not describe a positive part of the density. Let $g_0$ be its unnormalized gap, set to zero if there is no kernel. Positive directional levels here have both $\lambda_s>0$ and $g_s>0$.

- If one positive level has $0<g_i<r$ and $g_i+g_0\le r$, at least three positive levels are directional. Otherwise any one other positive directional level j has $g_j\le g_i+g_0\le r$ by completeness. Then $r\le\sum_s\lambda_s g_s<r$ because $\lambda_i>0$ and $\sum_s\lambda_s\le1$. This also rules out the case where no such j exists.
- Two distinct positive levels with gaps strictly between zero and r suffice without inspecting the kernel. If they were the only positive directional levels, the same weighted inequality would be impossible.

**Control.** Take the family in section 1 with $v=(\sqrt{15},1,1,-\sqrt{15})/\sqrt{32}$, $c=2a-4s$ and the inherited $a=8/67$. At $s=0$ the gap of the smaller positive level is about 0.356, below $r\approx0.761$. The kernel also has a direction. Exactly two positive levels are directional. At $s=a/4$ the smaller of the two simple levels has gap about 0.296. The double level s now has positive weight and all three levels are directional. Both matrices have the same group marginals. No physical transition is invoked.

## 3. Distance to alignment and the scale of a third direction

For the fixed group states write $W=P-Q$. Over all aligned states $\omega$ with these marginals the minimum trace distance is

$$
\min_\omega \tfrac12\|\rho-\omega\|_1=\|C\|_1,\qquad C=P\rho Q .
$$

In fact $H\mapsto(H-WHW)/2$ is trace-norm contractive by the triangle inequality and unitary invariance. Applied to $\rho-\omega$ it gives the off-diagonal blocks C and its adjoint, of total trace norm $2\|C\|_1$. The positive comparison matrix $(\rho+W\rho W)/2$ attains the bound and preserves the marginals. There is no constraint here that it also preserve the spectrum. For the matched triple this distance is $0,2\ell,2e$, respectively. All three matrices approach D as $e$ tends to zero. Thus even four directional levels imply no uniform positive separation from alignment.

A lower bound becomes possible if the third gap and the spectral separations are known. Let $m$ denote the third largest **normalized** gap $g_s/m_s$, padded by zeros if needed. Let $\gamma$ be the smallest separation between distinct joint eigenvalues. In the matched model

$$
\boxed{\ \|C\|_1\ge\|C\|_F\ge\gamma m/2\ } .
$$

**Proof.** For $m=0$ this is immediate. Otherwise the four-dimensional space has either four simple levels or one double and two simple levels. The P block has equal diagonal entries, so there are orthonormal eigenvectors $u,v$ of that block with equal component magnitudes, even when the block is scalar. Each is maximally entangled. For $i=u,v$ write $p_{ij}=\langle i|V_j|i\rangle$. The variance identity applied to the matrix gives

$$
\|C\|_F^2
=\sum_i\big(\langle i|\rho^2|i\rangle-\langle i|\rho|i\rangle^2\big)
=\sum_i\sum_{j<k}(\lambda_j-\lambda_k)^2p_{ij}p_{ik}.
$$

For a simple ray with normalized gap at least m, either squared overlap with $u,v$ is at most $c_*=(1+\sqrt{1-m^2})/2$. To see this, use the ray's Schmidt basis. Its coefficients are $\sqrt{(1\pm g)/2}$ where $g\ge m$. A maximally entangled vector has coefficient matrix equal to a unitary divided by $\sqrt2$, so each diagonal element has magnitude at most $1/\sqrt2$. Taking the squared overlap gives the bound. For background see [Watrous, The Theory of Quantum Information, Eq. 1.164](https://johnwatrous.com/wp-content/uploads/TQI.pdf).

If one row of probabilities has every entry at most $c_*$, its sum of pairwise products is at least $c_*(1-c_*)=m^2/4$. Indeed the sum of squares is largest for $(c_*,1-c_*,0,\ldots)$, by concentrating mass up to the cap. This proves the desired inequality in that case. For four simple levels at most one ray can have gap below m. Its two squared overlaps sum to at most one, hence at least one row meets the cap.

For three levels the only remaining possibility is that both rows give the double projector V probability $p_i>c_*$. Put $q_i=1-p_i$. Since the normalized P reduction is $I/2$, trace-norm contraction under partial trace for Hermitian matrices and the rank bound give

$$
m\le\left\|\operatorname{Tr}_B((V-P)/2)\right\|_1
\le\tfrac12\|V-P\|_1
\le\|V-P\|_F
=\sqrt{2(q_u+q_v)} .
$$

Hence the sum of pairwise products over both rows is at least $\sum_i p_iq_i\ge(q_u+q_v)/2\ge m^2/4$. Multiplying by $\gamma^2$ in the variance identity finishes the proof.

This is a static bound. It becomes uninformative as distinct levels approach degeneracy. At exact degeneracy the whole projector must be used again.
