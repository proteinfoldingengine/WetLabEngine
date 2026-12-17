# Two intrinsic distinctions can jointly exclude every product description

UQCF-GEM · Revision 26 follow-up · December 16, 2026, Arizona  
Mathematical compatibility result. Independent scientific review pending.

[Preceding single-distinction study](../constraints/README.md) · [Proofs](PROOF.md) · [Code](check.py) · [Output](results.txt)

**Yes, conditionally.** In the existing 33-site model we found two quantities derived from the same informational subspace. Either value alone permits independent parts in one common alternative grouping. Within a range of value pairs, no allowed state is a product in **any** division of the four-dimensional occupied space into two qubits. In the original groups the joint conditions also force entanglement, even though each alone permits a separable state.

No particular connection, phase, order of operations, physical comparison or clock enters the exclusion. The result depends on the admissible family of states. The family still contains the independent product. The proof gives no process that selects the jointly constraining values.

## 1. What the structure identifies

As in the [intrinsic distinction study](../intrinsic/README.md), the 16-site and 17-site groups each have two logical directions. The model allows all joint states with group density matrices $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$, where $a=8/67$ and $b=59/67$. We also test the smaller family in which the 272 cross-group lowering overlaps remain zero.

Use only the common occupied space S and the unordered family of allowed states. In both versions the family identifies a two-dimensional plane P. For a state $\rho$, let $r_+\ge r_-$ be the two eigenvalues of its compression to that plane, **without** renormalizing the compression. Define

$$
p=r_++r_-,\qquad Z=(r_+-r_-)/2.
$$

The earlier p measures total weight in the plane. The new Z measures how unevenly that weight is distributed across its two principal directions. Neither requires choosing a basis in the plane. Every common isometry preserves both quantities when the family is carried with the state. Adjoining empty directions makes no difference.

Z is nonlinear as a function of the state. This is consistent with the earlier finding of just **one linear** response modulo constants that respects all family symmetries. Where $0<Z<p/2<a$, p and Z can be varied independently by small amounts. Over the entire family the exact allowable region is $0\le Z\le p/2\le a$.

## 2. The joint test

We use a stronger test than finding a state that happens to be correlated. Fix **only** the two values. Allow every other coherence, phase and completion consistent with the model. Allow a different two-qubit division for every candidate state. A joint requirement is established only if all those product descriptions fail.

**Exact boundaries.** Put $d=p/2$. The following tests hold in both versions of the model.

| What is forced for every compatible state? | Necessary and sufficient condition |
| --- | --- |
| Correlation in every two-qubit division | $Z^2<d-ab$ |
| Entanglement in the original two groups | $Z^2>(b-d)(a-d)$ |

Equality in either test permits a counterexample to that particular conclusion. Outside either strict region there is at least one completion evading that conclusion. This does not classify every state there.

![Regions where the two distinctions force correlation and entanglement](map.svg)

A region where **both** tests succeed and each quantity separately passes both kinds of controls is

$$
2a-a^3\le p\le 2a,\qquad a/3\le Z\le a/2.
$$

This is approximately $0.237104\le p\le0.238806$ and $0.039801\le Z\le0.059701$. No exact zero eigenvalue, maximum occupation or prescribed endpoint is needed. The rectangle is a convenient subset of the overlap.

| Test within this region | p alone | Z alone | Both |
| --- | --- | --- | --- |
| Some compatible state is a product in a two-qubit division of S | Yes | Yes | **No** |
| Some compatible state is separable across the original groups | Yes | Yes | **No** |
| Some compatible state is a product across the original groups | No | No | No |
| At least one compatible state exists | Yes | Yes | Yes |

**Why the third row matters.** The original marginals allow just one independent product. Its values are $(p,Z)=(2ab,0)$. If each condition separately admits that unique product, their conjunction admits it too. Thus a joint-only exclusion of independence is impossible for the *original fixed division*. The first row tests a broader question without specifying the division. The second row distinguishes ordinary statistical correlation from quantum entanglement. The two rows use different individual witnesses. At high p a state can already be required to satisfy at least one of the two conclusions. The second distinction can make both compulsory.

### An interior example

Choose $p=0.238$ and $Z=0.050$ to exhibit a feasible pair. Neither is imposed as a physical law. With $d=p/2$, a state in the original order $00,01,10,11$ is

$$
\rho=\begin{pmatrix}
d&0&0&Z\\
0&b-d&0&0\\
0&0&a-d&0\\
Z&0&0&d
\end{pmatrix}.
$$

All four eigenvalues are positive. The cross-group lowering overlaps vanish. The other entries have been set to zero for this example only.

For **every** completion at these values, the third largest eigenvalue is at least 0.0592066 and the smallest is at most 0.0004030. If the ordered eigenvalues are $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4$, any two-qubit product must satisfy $\lambda_1\lambda_4=\lambda_2\lambda_3$. The bounds make that equality impossible. This is a statement about the global spectrum, so changing the proposed grouping cannot repair it.

## 3. How far the claim goes

- **No preferred connection is needed to rule out independence.** The family cannot be reproduced using only product states, even if each state is allowed its own division into two qubits. The result does not select a particular physical link.
- **Entanglement is relative to the division.** In the original groups the minimum possible negativity at the example is about 0.00286728. In a different division the very same state can be diagonal in a product basis and classically correlated. Entanglement across every possible division is not claimed.
- **The model still supplies structure.** The family, ordinary quantum composition and the original two marginal states are inputs. The prior 33-site calculation motivates them. We have not derived these premises from bare conservation. The [proof](PROOF.md#5-can-the-original-division-be-recovered) explains how the unordered family recovers the two factors up to exchange and local bases.
- **The conclusion concerns the joint support.** It covers every nontrivial tensor factorization of this four-dimensional space. Allowing an extra pure factor to hold no distinction while one subsystem contains all four directions would evade the test.
- **No initiation follows.** The example can be stationary. Joint consistency forces correlation whenever these values coexist. It supplies neither the values themselves nor a reason for an interaction to occur.

## Reproduce

Run `python3 -B check.py --stress > replay.txt && diff -u results.txt replay.txt` with Python 3.10+ and NumPy. The standard-library checks also run without `--stress`. Keep the sibling directories `constraints`, `intrinsic`, `redistribution`, `persistence` and `boundary`. The preceding calculation is checked by hash and replay.

The exact checks cover 4,225 rational pairs in the rectangle, 8,351 cases across the entire allowed triangle including its boundaries, and the single-quantity controls. The optional numerical diagnostics include 4,096 complex states, half with zero exchange coherence, and common embeddings in seven dimensions to test padding invariance. A further 1,536 tests check the two branches of the product criterion. The universal quantifier over completions and tensor divisions follows analytically. [The diagram script](plot.py) uses NumPy and Matplotlib.
