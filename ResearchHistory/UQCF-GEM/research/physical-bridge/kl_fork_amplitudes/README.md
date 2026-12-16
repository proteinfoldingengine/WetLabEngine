# Does conservation determine how the fork interferes?

UQCF-GEM · December 15, 2026 (Arizona) · Exploratory result · Independent review pending

**Only a relative cancellation is fixed.** A closed two-input, two-output isometry with all four entries nonzero forces a phase difference of π between the two output contributions to input orthogonality. It leaves the mixing angle, alignment with the source and even the requirement that all four entries be populated undetermined. Resolving the same operation into the actual chart pathways gives a stronger obstruction. With no record beyond the current chart and normalized single-input branches, no choice of phases realizes a fully mixing isometry on this fork, even if only the final map must preserve superpositions.

This tests the [earlier two-branch example](../kl_branch_origin/README.md). The [recent phase investigation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7758937916) treats other chart loops and [the overlap bound](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7759254773) allows free records. Here each chart has just one complex direction. There is no extra environmental state or chosen terminal normalization.

## Actual paths

The parent R = 013/0123/0134 has exactly two legal first edits. Letters below denote orthogonal membership charts. Slashes separate rows. All named arrows are checked against the [stock function](../kl_leaf_access/stock/atomic.py).

| Input | Intermediate and final possibilities |
|---|---|
| X = 01/0123/0134 | X → L → A, X → M → A, X → M → B |
| Y = 013/012/0134 | Y → N → B, Y → M → A, Y → M → B |

L = 0/0123/0134, M = 01/012/0134, N = 013/02/0134. Only A = 0/012/0134 allows the holder of 2 to act next. At B = 01/02/0134 the other short row can act. M is a single shared intermediate. L and N have distinct sole successors. The diagram specifies combinatorial dependencies. No elapsed time is involved.

## 1. What an aggregate map must satisfy

Suppose a linear map U from X,Y to A,B preserves the inner products of arbitrary coherent inputs. This is a stronger condition than preserving distinguishability of two classical alternatives. A square isometry is unitary. Its two columns obey

$$
z_A+z_B=0,\qquad z_j=\overline{U_{jX}}U_{jY}.
$$

With full support the two terms have equal magnitude and opposite phase. The product $z_A\overline{z_B}$ is strictly negative real, unchanged by rephasing any input or output basis vector. This phase concerns the **aggregate four entries**, not a sign on any individual archived path.

Up to output phases and a common input phase, all solutions have the form

$$
U=\begin{pmatrix}\cos\theta&e^{i\delta}\sin\theta\\
\sin\theta&-e^{i\delta}\cos\theta\end{pmatrix},
\qquad 0\le\theta\le\pi/2.
$$

Normalization fixes the first column's length. Its orthogonal complement is one complex line, proving the parameterization. The endpoints have no interference. The intrinsic roles of the two branches allow the same parameter choice on all renamed copies. Relabeling does not require equal weights.

Even granting a normalized pure split from R, write it as $\cos\eta\,X+e^{i\phi}\sin\eta\,Y$. The squared norm at A is

$$
\cos^2\theta\cos^2\eta+\sin^2\theta\sin^2\eta+
\tfrac12\sin(2\theta)\sin(2\eta)\cos(\delta+\phi).
$$

Only the combination of source and transfer phases is relevant. Rephasing X or Y consistently cannot change it. With the source held fixed, different transfers can change it. For an equal plus input and the earlier 2:1 magnitude convention the squared norms are 9/10, 1/2 or 1/10 for alignments 0, π/2 or π. The middle case still has phase sensitivity if the input is varied. These are squared amplitudes. Interpreting them as frequencies requires the Born rule separately. No source split, phase preparation, probability law or actual occurrence is derived here.

## 2. Exact obstruction even if the intermediate map need not be isometric

Take ordinary linear path composition with one scalar amplitude per edge. At M there is no retained information about the incoming path, so the same outgoing coefficients apply to both arms. Write the first layer as

$$
X\mapsto aL+cM,\qquad Y\mapsto dM+bN.
$$

Require only $|a|^2+|c|^2=|d|^2+|b|^2=1$ for the two separate basis columns. L and N each reach their sole output with unit modulus. The proof also works with nonamplifying bypasses. Grant M *arbitrary* outgoing amplitudes. Do not impose orthogonality between the first two columns.

Set $r=|c|^2$ and $s=|d|^2$. If both are positive, the normalized input

$$
|\psi\rangle=\frac{d|X\rangle-c|Y\rangle}{\sqrt{r+s}}
$$

cancels M exactly. The remaining components reach disjoint outputs through L and N. With unit-modulus bypasses, the final squared norm is

$$
\frac{s(1-r)+r(1-s)}{r+s}=1-\frac{2rs}{r+s}.
$$

No downstream operation acting only on the M amplitude can repair the missing norm. For the composite K this gives $\|K^\dagger K-I\|_{\rm op}\ge 2rs/(r+s)$. At r=s=1/2 the selected input loses half its squared norm. The bound is sharp for symmetric r=s: take c=d positive, $a=b=i\sqrt{1-r}$, unit bypass coefficients and equal real M outputs of magnitude $1/\sqrt{2}$. Then the Gram error has zero diagonal and off-diagonal r. The input is a test of the preservation requirement, not an assertion that R prepares it.

If c or d vanishes, one column reaches just its bypass output. Orthogonality then confines the other column to the other output. Thus no exact mixing remains. A first layer already required to be an isometry fails more immediately because its cross inner product is $\bar c d$.

## 3. Equal path magnitudes with a single overall normalization

One might drop all local normalization and give all six complete paths the same nonzero magnitude. The four contributions passing through M form an outer product, since the outgoing amplitude cannot depend on the arrival. By scaling out the common magnitude and rephasing rows and columns, these four contributions can all be set to +1. The composite is then

$$
K=\begin{pmatrix}1+e^{i\alpha}&1\\1&1+e^{i\beta}\end{pmatrix}.
$$

Orthogonality requires $2+e^{-i\alpha}+e^{i\beta}=0$. Both phases must be π modulo $2\pi$. Both diagonal entries cancel, leaving a pure exchange with no interference between X and Y in either displayed output. This cancellation *within* paths does not give a phase-dependent next actor for the input pair.

In particular the earlier signed 2:1 example is valid as a collective unitary, but it cannot be realized by the six equal-magnitude paths with a common scalar M. Treating the signed counts as the result of unmodified elementary path composition would overstate the evidence. Allowing arbitrary unnormalized edge factors is a different model. For example, in a row/column gauge with off-diagonal entries $t>0$ and diagonal entries $i\sqrt{1-t^2}$, put t on all four M products and $i\sqrt{1-t^2}-t$ on each bypass. This recovers a continuum of unitaries with supplied weights, violating the normalized-layer premise.

## Consequence for the Genesis Pin

The physical question is whether the intermediate description is complete. The same chart M cannot both forget its incoming distinction and implement the desired normalized composition in this example. A retained distinction, an additional route, or a genuinely collective law could evade the proof. The calculation does not select any of them or establish interference in nature.

A discriminating next test is whether an already existing relation distinguishes the two arrivals at M **and** is coherently used in forming A or B. Merely retaining an orthogonal receipt can remove the interference from the chart entirely.

## Reproduction

Run `python3 -B check.py` with Python 3.10+ in this directory and compare with [results.txt](results.txt). The [script](check.py) checks the earlier receipt replay, the intermediate structure under all 144 renamings, 65,536 cancellation cases, 400 sharpness cases, 4,356 rational phase pairs and 1,600 aggregate controls. Small Gaussian integer calculations use exactly representable components. Analytic proofs, not the finite samples, cover continuous coefficients. Parent `05bf124a3e4e11669f66b39363ce3982d7a23cd7`.
