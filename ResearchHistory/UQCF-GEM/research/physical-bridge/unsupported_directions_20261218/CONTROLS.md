# The boundary of the exclusion

[Theorem](PROOF.md) · [Symbolic checks](check.py) · [Results](results.txt)

## 1. Exactly which connected families permit a scalar outside sector?

Assume at least two distinct pure rays, testing every pair, with connected graph of nonzero overlaps. There is an assignment with nonzero outside population that passes every comparison after compression **if and only if** the phases of the input vectors can be chosen so that their Gram takes the form

$$
 G_{ij}=\frac{2\sqrt{w_iw_j}}{w_i+w_j}
$$

for distinct positive weights. The weights are mathematical parameters of the exception, with no physical probabilities postulated.

**Proof.** The missing-vector identity of section 4 of the proof gives the formula after rephasing, since connectivity propagates nonzero coefficients. Use $w_i=|\beta_i|^2$. Equal weights would give identical rays. The matrix is strictly positive definite. For example its entries are the inner products of the functions $\sqrt{2w_i}\exp(-w_i x)$ on $[0,\infty)$, linearly independent for distinct exponents. This integral is only an algebraic representation.

Conversely normalize the weights to sum to one. Independence gives a unique vector b in S with $\langle v_i,b\rangle=\sqrt{w_i}$. Its squared norm equals $\beta^\dagger G^{-1}\beta=1$ by multiplying $WG+GW=2\beta\beta^\dagger$ by $G^{-1}$ and taking traces, with $W=\mathrm{diag}(w_i)$. For a pair the projection of b is an eigenvector of $P_i-P_j$ with eigenvalue $(w_i-w_j)/(w_i+w_j)$, as seen by taking both inner products. It is orthogonal to the other eigenvector. Section 3 therefore constructs the desired channel.

**Exact example.** Weights $(1,4,16)/21$ give overlaps $4/5,8/17,4/5$ on 01,02,12. The three supplied distances all survive with outside populations $1/21,4/21,16/21$. No axis within T has to be identified if the outside output is maximally mixed. The total population itself then carries a distinction. The channel can mix pure states and destroys coherences between the chosen input line and its complement. This is no counterexample to preservation on every superposition. It shows why a finite set of distance tests deserves its own criterion. The exceptional ratios need not be intrinsic choices of a physical mechanism.

## 2. Separate state assignments can preserve all ten F18 distances

Even the actual F18 distances alone do not imply the theorem if one assigns separate output states to each input label. Let $\bar P$ be the average of the four original projectors. In real Hilbert–Schmidt geometry take $y_i=\sqrt2(P_i-\bar P)$ for all five labels. Their real span has dimension four. Their separations are $2d_{ij}$, and their squared lengths are

$$
 431/1296\quad(i=0,1,2,3),\qquad
 431/1296+31/25128\quad(i=4).
$$

Both are below $(3/5)^2$. Identify this Euclidean space with four real coordinates. On S choose four traceless pairwise anticommuting Hermitian involutions, for instance $X\otimes I,Y\otimes I,Z\otimes X,Z\otimes Y$ with Pauli matrices. This is a coordinate construction on a four-dimensional space. For $L(y)=\sum y_j\Gamma_j$, $L(y)^2=\|y\|^2I$. Assign

$$
 \rho_i=\frac{(3/5)I+L(y_i)}4\ \oplus\ \frac25 \omega
$$

with fixed outside density $\omega$. The length bounds give positivity and each trace is one. Every difference has trace norm $\|y_i-y_j\|=2d_{ij}$, unchanged by C. Thus **all ten** distances survive while every outside weight equals 40%. The theorem proves that no single positive trace-preserving linear assignment realizes these data. These are individually compatible density matrices, not a channel on the original unknown state. They do not preserve the original pure Gram.

## 3. Preserve all quantum information but let a new relationship matter

Embed an orthonormal basis of S isometrically by sending one basis vector to T and keeping a second fixed in S. Their equal positive and negative superpositions remain orthogonal. Applying C makes their outputs identical. This embedding preserves even the complete Gram of every input family before compression. What carries the distinction is now cross-sector coherence. An isometry mapping the whole input span into a sufficiently large T can instead carry all distinctions within T. Both require a correspondence that was absent from the old rays. An invariant output difference cannot do this.

Conversely, sending a fixed fraction of every input to a common outside density and retaining the rest unchanged inside S contracts every nonzero distance by exactly that retained fraction. No outside dimension alone recovers the loss.

## 4. Even strong local identification does not give a dimension ceiling

The previous four-by-four blind example already showed that full local occupation need not select a receiver. Here is a different question. Suppose existing local density matrices must generate *every* matrix direction by algebraic combinations. Even this stronger requirement allows arbitrarily large finite local dimension for the F18 Gram.

For any $d\ge2$ choose diagonal T with entries proportional to $1,t,\ldots,t^{d-1}$ and $\mathrm{Tr}(T^2)=1$, with $0<t<1$. Let F be the unitary discrete Fourier matrix. Take amplitudes T and $FTF^\dagger$ on equal d-dimensional factors. Their overlap is

$$
 \frac{(\sum_{j=0}^{d-1} t^j)^2}{d\sum_{j=0}^{d-1}t^{2j}}.
$$

It varies continuously between $1/d$ and 1. Choose t so it equals the first F18 overlap $31/36$. The pair is independent. The whole rank-four family embeds by extending the pair isometry because $d^2\ge4$. The first density on either side has simple positive spectrum and supplies all coordinate projectors by polynomial interpolation. Every entry of the second is nonzero by the finite geometric-series formula, with a possible transpose on one side. Left and right multiplication by the coordinate projectors therefore supplies every matrix unit up to scalar. Algebraic identification alone sets no finite maximum. Neither actual availability of these products as operations nor a unique subsystem structure is proved. This control concerns local algebras, whereas the main theorem concerns the global span.
