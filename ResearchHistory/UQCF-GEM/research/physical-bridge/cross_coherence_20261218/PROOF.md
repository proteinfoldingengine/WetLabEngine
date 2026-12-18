# When an occupied direction must share coherence with the original span

Q04-CROSS · F18 · 18 December 2026 · Conditional derivation, independent review pending  
[Scope](SCOPE.md) · [Checks](check.py) · [Output](results.txt)

## 1. What is being preserved?

The input rays span a space $S$. Take a fixed copy of $S$ inside $S\oplus T$ to compare realizations. Call these sectors old and new. Their relative identification is supplied. No basis within either sector is preferred. If the entire complex Gram matrix of pure alternatives is preserved, mapping the columns of the input family to the output columns extends to a linear isometry $V$ on $S$. Equality of Gram matrices ensures that every linear combination has unchanged norm, so the extension is well defined. In particular the rank of the output family cannot grow. Outside occupation means a projection onto $T$ is nonzero. Creation of a further linearly independent member of that same family would be a different claim.

More generally let $\Phi$ be one completely positive trace-preserving (CPTP) assignment on $S$. Use trace distance $D(X,Y)=\|X-Y\|_1/2$. We consider both full reversibility on $S$ and the weaker requirement that a list of pair distances survives. The number of occupied outside directions is

$$
 k=\operatorname{rank}(P_T \Phi(I_S)P_T).
$$

For an isometry this is $\operatorname{rank}(P_T V)$. For a channel it counts the span of the ranges of its outside Kraus operators, since the support of a sum of positive operators is the span of their supports. The five inputs below span $S$, so their summed output gives the same outside support. Unused dimensions have no effect.

The candidate relation is the off-diagonal block $P_S Y P_T$. Its nonvanishing is independent of the axes inside either sector. Test whether a distinction needs that block by comparing distances with and without it, using the pinching

$$
 \mathcal D(Y)=P_SY P_S+P_T Y P_T .
$$

This mathematical comparison keeps the full state within each sector, including every internal coherence. There is no assumed physical erasure, measurement, clock or interaction strength. If a preserved distance drops under this diagnostic, the two outputs must differ in the cross block. Since the original rays span $S$, some matrix element of this difference against an existing direction is nonzero.

## 2. A general witness for one extra direction

Suppose $\dim S=r\ge 2$ and $V$ is isometric. If $0<k<r$, set $B=V^\dagger P_T V$. Take a unit eigenvector $x$ of its largest eigenvalue $p>0$ and a unit kernel vector $y$. The orthogonal states $(x+y)/\sqrt2$ and $(x-y)/\sqrt2$ have distance 1. After pinching, their outside blocks agree and their inside difference is

$$
 |P_S Vx\rangle\langle Vy|+|Vy\rangle\langle P_S Vx| .
$$

Here $Vy$ lies inside $S$ and is orthogonal to $P_S Vx$, whose norm is $\sqrt{1-p}$. Thus the distance becomes $\sqrt{1-p}<1$. This includes $p=1$, when all distinguishing information for those two inputs lies in the cross block. The eigenvectors and their superpositions are mathematical witnesses. They need not be members of the original family.

This gives a general reason why a single additional direction matters if all quantum distinctions are in scope. A continuous tilt of just one input axis into $T$ allows arbitrarily small positive $p$. No universal positive lower bound on the strength follows.

For pure outputs there is a weaker existence statement even without the rank inequality. Suppose both sectors are occupied and any two rays are connected by a chain of nonzero overlaps. If each output had zero cross block, each ray would belong wholly to one sector. Nonzero overlaps would put the whole family in the same sector, a contradiction. In dimension at least three, the blocks must also vary. A common nonzero rank-one block would put every ray in one common two-dimensional plane fixed by its left and right ranges. Existence and variation alone do not guarantee any particular pair distance drops.

## 3. When the original five rays already witness the loss

Use the [F18 data](https://github.com/proteinfoldingengine/WetLabEngine/blob/95a2ad8e1507e499ef78d6422d9a56da2b00fd35/ResearchHistory/UQCF-GEM/research/physical-bridge/loop_support_20261218/PROOF.md). Let $F=[v_0,v_1,v_2,v_3,f]$, $f=v_4$, $P_i=|v_i\rangle\langle v_i|$ and $K=F^\dagger F$. Every pair has nonzero overlap of magnitude less than one. The first four span $U$ of dimension three, and

$$
 \ker K=\mathbb C(1,-1,-1,1,0)^T,\qquad
 f=u+s n,\quad u\in U,\quad n\perp U,\quad
 \|n\|=1,\quad s^2=59/89344,\quad s>0 .
$$

Their joint span $S$ has dimension four. The script reconstructs these identities from the two Gram completions. The argument uses the single dependence with four nonzero coefficients, the independent fifth ray and the overlaps, with no fit to the value of $s$.

**Claim.** If $\Phi$ preserves all ten pair distances and $k=1$ or $2$, deleting just the cross blocks strictly reduces at least one of those ten distances. This does not require a new superposition or a probability distribution.

**Signed directions.** Let $\Psi$ be any CPTP assignment preserving the ten distances, in particular $\mathcal D\Phi$ if the claim fails. On the plane of a pair $i,j$,

$$
 P_i-P_j=d_{ij}(Q_+-Q_-),\qquad
 d_{ij}=\sqrt{1-|K_{ij}|^2},
$$

where $Q_\pm$ are orthogonal rank-one projections. By linearity the distance between their images must equal one. Two positive states attain this equality only if their supports are orthogonal. Indeed the projector onto the positive part of the difference must then have expectation one on one state and zero on the other. For any Kraus operator $A$ of $\Psi$ the two vectors $Aq_+$ and $Aq_-$ must therefore be orthogonal. Write $B=A^\dagger A$ and $b_i=\langle v_i|B|v_i\rangle$.

The compression of $B$ to that plane commutes with $P_i-P_j$. Equivalently,

$$
 \langle v_i|B|v_j\rangle=\tfrac12(b_i+b_j)K_{ij}.
$$

To see both directions, a commuting Hermitian form on the plane has the form $aI+z(P_i-P_j)$. The diagonal expectations give $a=(b_i+b_j)/2$ and $z=(b_i-b_j)/(2d_{ij}^2)$. The displayed identity gives its off-diagonal entry, and the two independent rays determine the whole form. For a general channel this test on individual Kraus operators in one representation is only necessary. It suffices for two branches with orthogonal output ranges and one operator per branch, where all cross-branch inner products vanish.

**Using the existing dependence.** Put $D_b=\operatorname{diag}(b_0,\ldots,b_4)$. All ten identities give

$$
 F^\dagger B F=(D_b K+K D_b)/2 .
$$

Applying both sides to the kernel vector $\ell$ yields $K D_b\ell=0$. Thus the first four $b_i$ coincide, say $b$, with $c=b_4$ still free. The unique form on $S$ is

$$
 B=bI+\frac{c-b}{2s}(|f\rangle\langle n|+|n\rangle\langle f|).
 \tag{1}
$$

Indeed it gives every required matrix entry. Its compression to $U$ is $bI_U$. If $b=0$, positivity forces $B$ to annihilate $U$ and the overlaps with $f$ force $c=0$. Consequently every nonzero such $B$ has rank at least three.

For $\Psi=\mathcal D\Phi$, choose Kraus operators $P_S A_j$ and $P_T A_j$ from any Kraus family of $\Phi$. At least one outside operator is nonzero when $k>0$, and its rank is at most $k$. For $k=1,2$ this contradicts rank at least three. Contractivity makes the failure a strict loss. This proves the claim.

**One-direction quantitative check.** At $k=1$ retaining the full outside block is equivalent to retaining its scalar probability. The [earlier four-comparison certificate](https://github.com/proteinfoldingengine/WetLabEngine/blob/43178ba09e45668c62c363408ac67a7695b78c7f/ResearchHistory/UQCF-GEM/research/physical-bridge/unsupported_directions_20261218/PROOF.md) then applies directly. For some pair among 01, 02, 12, 04 the relative loss exceeds $9\cdot10^{-6}\operatorname{Tr}(\Phi^*(P_T))/4$. Here the effect is for the whole outside sector. This particular bound also holds for positive trace-preserving linear assignments. Its extension to $k=2$ would need a new argument.

## 4. A sharp control with three outside directions

Take (1) with $b=(1-s)/2$ and $c=(1+s)/2$. In the decomposition $U\oplus\mathbb C n$ this is

$$
 B_*=\begin{pmatrix} bI_U & u/2 \\ u^\dagger/2 & c \end{pmatrix}.
$$

Its restriction to the plane spanned by $u,n$ has trace one and determinant $bc-\|u\|^2/4=0$. Its remaining eigenvalues are both $b$. Thus $0\le B_*\le I$ and both $B_*$ and $I-B_*$ have rank three. Embed the range of the first square root below in $S$ and the second in $T$ by isometries $J_S,J_T$ on those ranges. Define

$$
 Vx= J_S\sqrt{I-B_*}\,x\ \oplus\ J_T\sqrt{B_*}\,x.
$$

This is an isometry. Under pinching its two branches satisfy the signed-direction identities for every pair, so all ten distances survive. Hence the rank bound of section 3 is sharp. The pure realization has nonzero, varying cross blocks. The pinched realization itself is a mixed-state channel that passes the ten comparisons with zero cross blocks. The next result detects what that channel loses.

## 5. One extra comparison certifies recovery of the whole input

**Claim.** For any CPTP map $\Psi$ on this input, preserving the ten distances together with $D(P_4,\sigma)$ for **any one** genuine mixture $\sigma$ of two or more distinct rays among $0,1,2,3$ is equivalent to exact quantum recoverability on $S$. The strictly positive weights on the chosen rays can be arbitrary. No minimal number of tests is claimed.

**Proof.** Every Kraus effect has form (1). Let $W=\operatorname{supp}\sigma\subseteq U$, $t=\|(I-P_W)f\|$, $m=(I-P_W)f/t$ and $L=W\oplus\mathbb C m$. The nonzero overlaps and $s>0$ give $0<t<1$. Since $P_L n=(s/t)m$, the compression of (1) is

$$
 B_L=b I_L+\frac{c-b}{2t}(|f\rangle\langle m|+|m\rangle\langle f|).
$$

On $L$, $\Delta=P_4-\sigma$ has exactly one positive eigenvalue and no kernel. Its quadratic form is positive on $m$ and negative definite on $f^\perp\cap L$, since the only null direction of $\sigma$ on $L$ is $m$ and $\langle f|m\rangle=t$. Let $\psi$ be the positive unit eigenvector, with eigenvalue $\lambda$. The normalized positive and negative parts of $\Delta$ must have images with orthogonal supports if this distance survives. The negative support is all of $\psi^\perp\cap L$. Therefore $B_L\psi$ is parallel to $\psi$ for each Kraus effect, so $[\Delta,B_L]\psi=0$.

Direct multiplication gives

$$
 P_W[\Delta,B_L]\psi=
 \frac{c-b}{2t}(I-\sigma)P_W f\,\langle m|\psi\rangle .
$$

All factors except $c-b$ are nonzero. Mixedness gives $\|\sigma\|_\infty<1$, $P_W f\ne0$, and $\lambda\langle m|\psi\rangle=t\langle f|\psi\rangle\ne0$ by positivity of $\lambda$. Hence $c=b$. This argument in fact works for any mixed state supported in $U$ whose support overlaps $f$.

Every Kraus operator thus has scalar effect. The same argument applies after any unitary change of Kraus representation. Taking normalized sums and differences with relative phase $1$ or $i$ yields by polarization

$$
 A_i^\dagger A_j=\alpha_{ij} I_S .
$$

These are the [Knill–Laflamme conditions](https://arxiv.org/abs/quant-ph/9604034) on the input space. For completeness, diagonalize the positive coefficient matrix. The resulting nonzero Kraus operators are scaled isometries with orthogonal ranges. Their squared scales sum to one. A recovery map projects onto the ranges and inverts the respective isometries, assigning any unused output subspace a fixed input state. It recovers all inputs, including their correlations with a reference. Conversely any channel with a CPTP left inverse preserves trace distance by contractivity in both directions. This proves the claim. The recovery is a mathematical existence result, without an assumption that any such device acts.

**Consequence.** For a reversible $\Phi$ with $k=3$, if all ten distances survive pinching, **every** mixture comparison just described strictly weakens. Otherwise the theorem for $\Psi=\mathcal D\Phi$ forces a nonzero outside Kraus operator with scalar effect, hence rank four. When only the ten input distances are assumed preserved globally, the same reasoning proves failure of each mixture comparison relative to the input. In that weaker case the loss might already occur in $\Phi$ itself.

In the section 4 example the equal mixture of the first four compared with $P_4$ has distance about 0.303391705 before and 0.303085089 after pinching. The difference is small. The exact proof establishes strictness and the calculations illustrate it. There is no claim of an experimental resolution threshold.

## 6. Limits and counterexamples

- **A separate alternative.** One may append a new orthogonal ray to the list and keep all original rays unchanged. This preserves their data and needs no cross coherence. The enlarged list contains a new alternative outside the old input problem.
- **Independent orthogonal alternatives.** For an orthonormal input list, reassign one basis ray to a single outside axis and leave the others in $S$. This is isometric and all listed distances survive pinching. The superpositions in section 2 still reveal the loss. The F18 claim about listed pairs depends on their relationships.
- **Full relocation.** With four available outside directions a copy of the entire input can lie in $T$. This preserves its Gram, with zero cross block and zero remaining population inside $S$.
- **Both sectors occupied.** With an isometric copy $J:S\to T$ and $0<p<1$, the channel $X\mapsto(1-p)X\oplus pJXJ^\dagger$ has zero cross block and is reversible on $S$. It is the pinched version of $x\mapsto\sqrt{1-p}\,x\oplus\sqrt p\,Jx$. In the pure realization there is coherence, but every input distance survives its removal. The two sectors are orthogonal alternatives, with no tensor product cloning.
- **Physical interpretation.** The old span must be identified across the comparison. The Gram alone cannot distinguish a common rotation of the whole realization. The old and new directions are orthogonal sectors of a single space. The receiver and complement of the tensor-factor problem are different objects. No result fixes their identity, obliges a direction to become occupied, selects a phase or coupling, forces a physical readout, or initiates an event. The status of the native physical bridge remains NOT_DERIVED.
