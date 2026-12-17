# Exact minimum overlap on each cross pair

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[overview](THRESHOLD.md) · [cross-pair proof](CROSS_PROOF.md)

For any two compatible states, let $R,S$ be their reductions to sites $i\le16<j$. Write $p=i^2/12529$ and $q=j^2/12529$. The minimum **root fidelity** on this pair is

$$
\min F(R,S)=1-2p,\qquad F(U,V)=\|\sqrt U\sqrt V\|_1.
$$

The smallest value across the 272 pairs is $12017/12529$ at $i=16$. The same two global states attain every pair's minimum simultaneously.

## Why the restriction matters

Both reductions have right marginal $\beta=\operatorname{diag}(1-q,q)$. In blocks indexed by site $i$, write $B=R_{11}$ and $C=S_{11}$. Both have trace $p$. Before restricting the left group to site $i$, its occupied block is bounded above by $\beta$, the sum of both positive diagonal blocks. Restriction multiplies that occupied block by the fraction $g=i^2/1496$ of the group's excitation weight at $i$. Hence

$$
B,C\le g\beta,\qquad X=\beta-B-C\ge(1-2g)\beta\ge0.
$$

This uses the given group support and $g\le256/1496<1/2$. The restriction is a partial trace.

## Block inequality

For any positive matrices $U=LL^\dagger,V=MM^\dagger$, including unnormalized blocks, $F(U,V)=\|L^\dagger M\|_1$ by polar decomposition. Factor $R=LL^\dagger,S=MM^\dagger$ and split each factor into block rows indexed by $i$. The reverse triangle inequality gives

$$
\begin{aligned}
F(R,S)&=\|L_0^\dagger M_0+L_1^\dagger M_1\|_1\\
&\ge F(X+C,X+B)-F(B,C)\\
&\ge \operatorname{Tr}X=1-2p.
\end{aligned}
$$

For the last inequality use horizontal factors $[\sqrt X\ \sqrt C]$ and $[\sqrt X\ \sqrt B]$ for the first fidelity. Their adjoint product has diagonal blocks $X$ and $\sqrt C\sqrt B$. Removing the off-diagonal blocks averages this product with its conjugate by $\operatorname{diag}(I,-I)$, so its trace norm cannot increase. The two remaining norms sum to $\operatorname{Tr}X+F(B,C)$. This argument works for any finite right dimension whenever $X\ge0$.

## Attainment

Take the two logical group states $|\psi_\pm\rangle=\sqrt b\,|01\rangle\pm\sqrt a\,|10\rangle$, with $a=8/67$ and $b=59/67$. They have the same required group marginals. Tracing out the other sites gives

$$
R_\pm=(1-p-q)|00\rangle\langle00|+|v_\pm\rangle\langle v_\pm|,
\qquad |v_\pm\rangle=\sqrt q\,|01\rangle\pm\sqrt p\,|10\rangle .
$$

The vacuum and one-excitation blocks are orthogonal. Their contributions to root fidelity add to $1-p-q+|\langle v_+|v_-\rangle|=1-p-q+|q-p|=1-2p$, since $j>i$. The signs compare two alternatives in a common basis. No change of state is assumed.

## What equality requires

**Attainment on even one pair forces the two states above, up to a common phase convention.** Here $X$ is strictly positive. Choose a unitary $V$ with $V^\dagger\sqrt C\sqrt B\ge0$ by polar decomposition. At equality the adjoint product in the block proof, left multiplied by $\operatorname{diag}(I,V^\dagger)$, has trace equal to its trace norm, hence is positive. Comparing its off-diagonal blocks gives $\sqrt X\sqrt B=\sqrt X\sqrt C V$. Invertibility of $\sqrt X$ gives $B=C$.

Now $P=\beta-B=L_0L_0^\dagger=M_0M_0^\dagger>0$. The partial isometry $W=L_0^\dagger P^{-1}M_0$ maps the row space of $M_0$ onto that of $L_0$. Thus

$$
F(R,S)\ge\operatorname{Re}\operatorname{Tr}(W^\dagger L^\dagger M)
=1-p+\operatorname{Re}\operatorname{Tr}[(L_1 W)^\dagger M_1]\ge1-2p .
$$

Both $L_1$ and $M_1$ have Frobenius norm $\sqrt p$. Equality in Cauchy–Schwarz requires $M_1=-L_1W$ and preservation of the norm of $L_1$ under right multiplication by $W$. The rows of $L_1$ therefore lie in the row space of $L_0$, and those of $M_1$ in that of $M_0$. Both reductions have rank two.

Any global state with $d>0$ has a supported vector with nonzero $11$ amplitude. The four partial-trace factors in the [cross-pair proof](CROSS_PROOF.md) send it to four independent vectors, with successive leading components $11,10,01,00$. This would give rank four. At $d=0$ the reduction has a positive vacuum block and an invertibly rescaled one-excitation block. Rank two then requires a pure global state. For two such states with relative phase difference $\theta$, the one-excitation contribution is $|q+p e^{i\theta}|$, minimized only at $\theta=\pi$ modulo $2\pi$.
