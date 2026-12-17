# Does trace-distance preservation suffice?

[Main derivation and notation](README.md) · [Exact controls](check.py)

**For the full family in this calculation, yes, if one quantum channel preserves the distances.** This uses the richness of the family. Reporting a list of pair distances or preserving them on a few arbitrary states gives a weaker premise.

## 1. A finite sufficient test

Use a common linear completely positive trace-preserving map $\Phi$ from the four-dimensional occupied input to any finite-dimensional quantum output. Write $W=\sigma_i\otimes\sigma_j$ with both factors among X, Y and Z. Each such W is traceless with both partial traces zero, and has eigenvalues $+1,-1$. The nine pairs

$$
\pi+\epsilon W,\quad \pi-\epsilon W,\qquad \epsilon=a^2/2
$$

are in the full family since $\lambda_{\min}(\pi)=a^2$. Each pair has trace distance $4\epsilon$. Assuming all distances are preserved includes these nine tests. They need no actual preparations for the proof. The five products XZ, YZ, ZX, ZY and ZZ already suffice and remain admissible when the 01,10 coherence is fixed to zero.

Let $W=P_+-P_-$ be its spectral decomposition. Preservation on the pair implies

$$
\|\Phi(P_+)-\Phi(P_-)\|_1
=\operatorname{Tr}\Phi(P_+)+\operatorname{Tr}\Phi(P_-).
$$

For positive matrices this equality requires orthogonal supports. For example, the spectral projector on the positive part of the difference must collect the full first trace and none of the second. With Kraus matrices $K_m$ for $\Phi$, the two output supports contain all ranges of $K_mP_+$ and $K_nP_-$ respectively. Thus

$$
P_+K_m^\dagger K_nP_-=0,\qquad P_-K_m^\dagger K_nP_+=0 .
$$

Every $K_m^\dagger K_n$ commutes with every tested W. The five listed W generate the full four-dimensional matrix algebra. Multiply the first four by ZZ to obtain, up to phases, the single-factor X and Y on both sides. Thus

$$
K_m^\dagger K_n=c_{mn}I .
$$

This is the [Knill–Laflamme condition](https://arxiv.org/abs/quant-ph/9604034). Here it follows from the five allowed directions and the channel assumption. The positive matrix c has trace one. Unitarily mixing the Kraus list to diagonalize c and discarding zero Kraus matrices gives

$$
\Phi(\rho)=\sum_{\ell=1}^{m} t_\ell V_\ell\rho V_\ell^\dagger,\qquad
V_\ell^\dagger V_j=\delta_{\ell j} I,\qquad t_\ell>0,\quad \sum_\ell t_\ell=1 .
$$

The images occupy mutually orthogonal subspaces. On their span one can recover the input by summing the compressions $V_\ell^\dagger(\cdot)V_\ell$. If no new occupied dimensions are permitted, $4m=4$ forces a single isometry. A higher-dimensional realization is a robustness check and is unnecessary in the original experiment.

## 2. What the output family determines

The joint support becomes the direct sum of the m image spaces. Every rank multiplies by m, so the minimum-rank members are exactly the images of the input minimum-rank members. For the full family the minimum-rank construction therefore gives

$$
P'=\sum_\ell V_\ell P V_\ell^\dagger,\qquad
\operatorname{Tr}(P'\Phi(\rho))=p(\rho).
$$

All input symmetries lift by acting in each image. Pulling any invariant output response back via the adjoint channel gives an invariant input response. Hence its range is at most $2a$. The displayed projector attains the bound. The diagonal endpoint difference remains invertible on the occupied output support, so the optimal effect is unique there up to complement.

**Restricted family with zero cross overlaps.** The minimum-rank construction fails for this smaller family. Take the point H of minimum Hilbert–Schmidt norm in its affine hull as in the main report. The squared norm of every Hermitian matrix is multiplied by the same positive constant $\sum_\ell t_\ell^2$ under the channel. Thus the new minimizer is $\Phi(H)$. In this benchmark H has exactly one negative direction, the 10 ray, since $a<1/4<b$. The negative spectral projector of $\Phi(H)$ has expectation $a-d$ and is intrinsic. Therefore the response $p=2d$ is invariant, since $a$ is the maximum of this intrinsic expectation. The effect $\sum_\ell V_\ell P V_\ell^\dagger$ realizes p. The same range and uniqueness proof applies, independently of any physical procedure to find the Kraus matrices.

## 3. A counterexample for selected distances

Let $Z=\operatorname{diag}(1,-1)$, $B=|01\rangle\langle10|+|10\rangle\langle01|$ and

$$
\rho_x=\pi+xZ\otimes Z+x^2 B,\qquad x\in\{-a^2/2,0,a^2/2\}.
$$

These states are positive definite with the original marginals. The perturbation norm is at most $|x|+x^2<a^2$. A common dephasing channel in this logical basis deletes the quadratic term. The eigenvalues of the input difference are $x-y$ times $1,1,-1+(x+y),-1-(x+y)$. Hence every pair has distance $2|x-y|$ before and after dephasing. The input differences span two real directions and the outputs only one. This example illustrates exactly where preserving distances on a chosen list can lose relational structure. It makes no claim about global reversibility of dephasing.
