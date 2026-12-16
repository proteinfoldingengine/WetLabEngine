# When overlapping data require a phase reference

December 16, 2026 · UQCF-GEM · Conditional finite-model result · Independent review pending

This continues the [internal phase-reference calculation](https://github.com/proteinfoldingengine/WetLabEngine/blob/7d0da371f21631b4227b0ea1869b05ef2ebaca84/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/INTERNAL_PHASE_REFERENCE.md). The [replay](phase_reference_audit.py) uses Python 3 and NumPy.

## Finding

Two Bell probabilities alone cannot require the coherence used in the earlier example. With an additional constraint on the state of their shared system B, the same probabilities can force coherence in **every compatible joint state**. The constraint is measurable in either full pair marginal. No separate reference system or pure global preparation is assumed in that bound. Any nontrivial phase in the tested family then has a local consequence. The identity is still allowed, and implementing the phase and making a readout available remain open physical assumptions.

### Correction to the earlier interpretation

In the earlier odd-dimensional family only the two Bell probabilities and the spectral weights of their sum were held fixed. The complete AB and BC density operators varied. For $m=d-1$, let $L$ be the matrix swapping the paired nonzero labels and $E|i\rangle=e_i$ the earlier outer antisymmetric embedding. In the specified convention the amplitude matrix on the embedded AC space and B is $(e^{i\phi}I+L)/\sqrt{2m}$. It gives

$$
\rho_B=(I+\cos\phi\,L)/m,\qquad
\rho_{AC}=E\rho_B E^\dagger
$$

on the indicated nonzero labels. Hence the fixed B-only projector $(I+L)/2$ has the same response as the outer-pair test. At 0 versus $\pi$ the trace distances at B, AB, BC and AC are each 1, and at A and C they are each 1/2. Removing the interference between the two components of that earlier preparation makes both reference tests read 1/2 throughout, while keeping the two Bell scores. The original AC read is valid given its calibrated setting. It is unnecessary for that particular discrimination if the corresponding B read is available.

## What the original operators can generate

Use $d$-level systems A,B,C and a fixed Bell convention. Write $u|k\rangle=|\Phi\rangle_{AB}|k\rangle_C$ and $v|k\rangle=|k\rangle_A|\Phi\rangle_{BC}$. Put $P=uu^\dagger$, $Q=vv^\dagger$, $K=\mathrm{ran}\,P+\mathrm{ran}\,Q$. The overlap is $u^\dagger v=I/d$. Let $S$ exchange A and C, $W=(u-v)/\sqrt{2-2/d}$, $M=WW^\dagger$ and $N=(I-S)/2-M$. Here $M$ is the earlier $\Pi_-$ and $N$ is the exchange-odd part of the common nullspace. The family under test is $U_\phi=I+(e^{i\phi}-1)M$.

Both P and Q vanish on $K^\perp$ and preserve $K$. Every sum, product or spectral function formed from the two is block diagonal across that split. Every adaptive branch built from such Kraus operators preserves the absence of cross-block coherence. It cannot manufacture that coherence from a block-diagonal input. Removing all $K$ to $K^\perp$ terms leaves the two Bell scores unchanged for every input. This last removal is a mathematical alternative completion, not an allowed global unitary transformation.

There is a broader version if one independently requires a fixed unitary that commutes with every common change of Bell frame $G(V)=V\otimes\bar V\otimes V$. Each embedding $u,v$ intertwines $V$ with $G(V)$. Every such intertwiner $T$ reshapes as $D_{ac,bk}=T_{abc,k}$ commuting with $V\otimes V$. Diagonal phases preserve each unordered pair of indices, permutations make the coefficients common, and a rotation taking $|i\rangle$ to $(|i\rangle+|j\rangle)/\sqrt2$ forces the equal-index coefficient to be the sum of the two distinct-index coefficients. Thus D is a linear combination of identity and swap. This is the two-copy case of [Schur–Weyl duality](https://www.quantum-randomness.com/teaching_files/qinfo_for_mbp/lecture_notes6.pdf). Consequently each image of $u,v$ under the fixed unitary lies in $K$. This stronger symmetry is an explicit additional test. Endpoint exchange alone does not impose it. The result does not cover all open dynamics or extra oriented resources.

## What full pair data can require

Let $\rho$ be **any** common normalized positive extension of the given data. Denote the Bell probabilities by $p=\mathrm{Tr}(P\rho)$, $q=\mathrm{Tr}(Q\rho)$. Let $J_B$ project onto the initially unoccupied subspace of $\rho_B$, of dimension $h=d-r$ for $r=\mathrm{rank}(\rho_B)$. Lift it to $J=I_A\otimes J_B\otimes I_C$. Define

$$
w=\mathrm{Tr}(M\rho),\qquad t=\mathrm{Tr}(JM\rho M),\qquad
\ell=\frac{(\sqrt p-\sqrt q)^2}{2-2/d}\frac{h-1}{d-1}.
$$

For $h\ge2$ and $p\ne q$ one has $t\ge\ell>0$. In particular the phase coherence between $M$ and $N$ is compulsory. Its direct consequence under the specified family is

$$
\mathrm{Tr}(J U_\phi\rho U_\phi^\dagger)
=4\sin^2(\phi/2)t\ \ge\ 4\sin^2(\phi/2)\ell.
$$

1. The squared Hilbert–Schmidt norms of $u^\dagger\sqrt\rho$ and $v^\dagger\sqrt\rho$ are $p,q$. Applying the reverse triangle inequality to their difference gives $w\ge(\sqrt p-\sqrt q)^2/(2-2/d)$.
2. Put $\sigma=W^\dagger\rho W/w$ for $w>0$. Tracing the matrix units of $W\sigma W^\dagger$ over AC gives $(I-\sigma^{\mathsf T})/(d-1)$. Thus $t=w(h-\mathrm{Tr}(J_B\sigma^{\mathsf T}))/(d-1)\ge w(h-1)/(d-1)$.
3. Positivity gives $J\sqrt\rho=0$. Since J commutes with the endpoint exchange, $JM\sqrt\rho=-JN\sqrt\rho$. Hence $\mathrm{Tr}(JM\rho N)=-t$. Without this cross term the initial cancellation is impossible. The witness J is exchange invariant. It is determined by the initial B support and kept fixed for the comparison.
4. Apply $J U_\phi$ to $\sqrt\rho$ and take the squared Hilbert–Schmidt norm. Only $(e^{i\phi}-1)JM\sqrt\rho$ remains. This proves the formula for every compatible extension without selecting its relative signs. Dephasing M versus its complement gives a constant $2t$ on this test and violates the original empty-support condition. It is not a matched completion of the full data.

A local spectrum change can also be necessary. After partial trace over AC the even and odd sectors add, because the cross terms vanish. The even part remains unchanged, is supported on the original B support and is nonzero when $p\ne q$ (a state confined to the odd sector would have equal scores). For $\phi\not\equiv0$ the B output compressed to $J_B$ is proportional to $J_B(I-\sigma^{\mathsf T})J_B$ and has rank at least $h-1$. The total B rank is therefore at least $h$. If $h>r$ the local rank must increase. This does not specify a physical procedure for learning a spectrum from one sample.

**Noise control.** For any fixed rank-$h$ test with small initial probability $\epsilon$ in place of exact zero, the output is at least $\max(0,2|\sin(\phi/2)|\sqrt{\ell}-\sqrt{\epsilon})^2$ by reverse triangle inequality. This forces a population increase when $\sin^2(\phi/2)\ell>\epsilon$. Distinguish finite precision from a literal support constraint.

### Sharp examples and limitations

Choose $r$ basis labels in a set $L$, $k\notin L$ and $\alpha,\beta\ge0$ with $\alpha^2+\beta^2=1$. The normalized vector

$$
\frac{1}{\sqrt r}\sum_{i\in L}(\alpha|i i k\rangle+\beta|k i i\rangle)
$$

has $p=r\alpha^2/d$, $q=r\beta^2/d$ and B uniform on L. Both bounds saturate because the two contractions are parallel and the minus coordinate is $k$. For $h=1$ this same example can have unequal scores with no signal in the sole empty direction. Equal scores do not settle the question either. The normalized sum and difference of $|001\rangle,|100\rangle$ have equal scores but give probabilities 0 and 1 at $\pi$.

For three qutrits take $x=|001\rangle$, $y=|100\rangle$ and $(3x\pm y)/\sqrt{10}$. They have exactly the same full AB and BC states, $p=3/10$, $q=1/30$, and B initially in $|0\rangle$. At $\phi=\pi$ the possible probability of finding B outside its initial support is **exactly the interval [0.2, 0.8]** over all completions of these two pair marginals. For pure B at label 0 the minus coordinate has no component at label 0, so $t=w/2$. The triangle and reverse triangle inequalities give the two endpoints. The two signs attain them, and their mixtures fill the interval. Both endpoints give B spectrum $(0.8,0.2,0)$ up to order. The mixture of the signs retains the required active-to-null coherence. Its 0.5 response should not be confused with a dephasing between those sectors.

## A coherent use and a stricter control

**Conditional use on the same three qutrits.** Write $U=U_\pi$ and let $V_\theta=I+(e^{i\theta}-1)J$ apply a phase at the center, using the same fixed J for every input. In the span of x and y, let $e=(x-y)/\sqrt2$ and $f=(|221\rangle-|122\rangle)/\sqrt2$. U maps e to $-f$, f to $-e$, and preserves $(x+y)/\sqrt2$. Thus $UV_\theta U$ adds a phase to e while the symmetric combination is quiet. The sequence is fixed, reversible and exchange symmetric, with no copied record or additional system. The order, angles, access and invocation are supplied.

- At $\theta=\pi$ it exchanges x and y, reversing the two Bell probabilities. Omitting the center operation gives identity. Applying the center operation alone to the original inputs also gives identity.
- At $\theta=\pi/2$ the two preparations $(3x\pm i y)/\sqrt{10}$ have identical AB and BC inputs. The same sequence produces Bell scores $(4/15,1/15)$ and $(1/15,4/15)$. The initial relative sign is consequential under this protocol. Reading which score is which presupposes distinguishable endpoint roles. The initial AC states differ.
- The same controller is held fixed for the full family. Recovering J from each unknown input on demand would be an extra prescription. The mathematical definition of a subspace does not implement its control operation.

**Same initial states on every pair.** A separate four-level construction tests a distinction initially hidden from every one- and two-system observer. Write $e_{ij}=(|i,j\rangle-|j,i\rangle)/\sqrt2$ on AC and suppress the tensor-product sign before B. Let $s=\pm1$ and form the equal mixture of the two normalized vectors

$$
(e_{10}|1\rangle_B+s e_{23}|2\rangle_B)/\sqrt2,\qquad
(e_{20}|2\rangle_B-s e_{13}|1\rangle_B)/\sqrt2 .
$$

The two sign states are orthogonal as global mixtures. Tracing B removes the sign terms. Tracing either end also removes them because the two outer label sets in each superposition are disjoint. All three two-system input marginals agree across signs.

For $i\ne k$ write $b_{ik}=e_{ik}|i\rangle_B$. The same phase operation has $U_\phi b_{ik}=b_{ik}+[(e^{i\phi}-1)/3]\sum_{j\ne k} b_{jk}$. Inserting these vectors into the two mixtures and tracing B gives

$$
\rho_{AC}^{(+)}-\rho_{AC}^{(-)}
=\frac{\sin\phi}{3}\sum_{i=1}^2(-1)^{i+1}
\left(-\mathrm{i}|e_{i0}\rangle\langle e_{i3}|+\mathrm{i}|e_{i3}\rangle\langle e_{i0}|\right).
$$

The two single-end differences cancel under partial trace. Tracing AC also gives zero B difference because the common $e_{30}=-e_{03}$ terms have opposite signs in the two mixture components. Each individual state is identical **across signs** after the operation, although it can vary with phase. Both Bell probabilities remain $1/8$. The two original full pair states need not stay equal across signs after the operation.

At $\pi/2$ the AC trace distance is $2/3$. One fixed projector onto the two rays $(e_{i0}+(-1)^{i+1} \mathrm{i}\, e_{i3})/\sqrt2$ gives a probability gap $2/3$, hence $5/6$ correct for equally likely signs. The effect commutes with endpoint exchange. The label alignment and the choice of the imaginary quadrature are real resources here. In particular, exchanging internal labels 1 and 2 on all three factors exchanges the two inputs and preserves their common pair data. An effect invariant under that additional relabeling cannot read the sign. Dephasing M against its complement removes the AC contrast for all phases. This example establishes conditional access and assumes coherent preparation.

## Which relative phase makes the difference?

Consider $U_{\phi,\gamma}= I+(e^{i\phi}-1)M+(e^{i\gamma}-1)N$. Every member at fixed $\phi$ agrees exactly on K. These unitaries commute with endpoint exchange and the common Bell-frame changes. Varying $\gamma$ uses the odd part of the nullspace, which requires the exchange operator in addition to P and Q. It is a competing extension under the same symmetries, outside the algebra generated by P,Q alone in these dimensions.

The cancellation in step 3 gives the exact response $4\sin^2((\phi-\gamma)/2)t$ on the empty B directions. In particular at $\phi=\gamma$ the entire B marginal remains unchanged for any input, since the operation then only multiplies the odd exchange sector by a phase, acting solely on AC. For the specified three-qutrit states, $\phi=\pi$ and $\gamma=0$ yield 20% and 80%, while $\phi=\gamma=\pi$ yields zero for both. The replay compares 16 pairs of phase settings on both signs. No invocation is derived from selecting either extension.

## Scope and reproducibility

Global preservation is an accepted premise. The phase operations here are common full-space unitaries. No data in the bound force the value of $\phi$, or exclude zero. Even the question of whether the active-to-null phase is the relevant physical phase requires care. For instance, a unitary that gives *all* exchange-odd directions the same phase has the same action on the original active subspace but causes no change at B. The continuation onto the common nullspace is part of the tested law. The rank and score conditions constrain allowable initial states. They do not provide dynamics, an internal execution rule, or a universal law of initiation.

Run `python3 phase_reference_audit.py` with NumPy. The replay audits the earlier example, tests 150 cases for the bound over dimensions 3 through 6 including complex rotations, mixtures and noise, and checks the controls and both use cases. The four-level and coherent-sequence scans use 33 angles each. The largest absolute residual in the recorded run was $3.55\times10^{-15}$. The inequality and exact examples follow analytically above. The tests are finite calculations, with no experimental assertion.

The outstanding test is whether an inherited operation requires a relative phase between M and N, and makes its consequence available to another physical participant. The identity and quiet controls must remain in that comparison. The broader context of physical reference restrictions is discussed in [Bartlett, Rudolph and Spekkens](https://doi.org/10.1103/RevModPhys.79.555).
