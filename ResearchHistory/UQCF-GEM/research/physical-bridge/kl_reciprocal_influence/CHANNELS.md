# Reciprocal influence and return of a quantum record

**Result for independent review.** In the two-leaf example the forward correction forces some reverse influence. The return of the particular record can range from zero to perfect. One *fixed* symmetric completion realizes that entire range by varying only the relative phase between holder alternatives. This is an existence construction in the quantum model. The chart rule has yet to supply the completion, coherent preparations or a second application.

## 1. Three distinct questions

A finite unitary on two factors allows signalling both ways whenever it is nonproduct and arbitrary local preparations and measurements are available. If B cannot signal to A, product-state tomography gives
$U^\dagger(X\otimes I)U=\Phi(X)\otimes I$ for every A observable. The induced map is an injective unital star homomorphism of a finite full matrix algebra onto itself, so it is unitary conjugation. Removing this local unitary leaves an operator commuting with every A observable, hence a B operator. See [Beckman et al., theorem 7](https://www.preskill.caltech.edu/pubs/preskill-2001-causal.pdf#page=16). A product law also preserves distinguishability. The theorem concerns possible signals across a bipartition, with no guarantee of reverse transitions for particular states.

Use the [archived correction](../kl_correction_reference_reuse/repeat.py) at $(u,v)=(0,1)$. A digit 1, 2 or 3 means a leaf is held by A, B or both. Write $AA=11$, $BB=22$ and denote the tag states by $0,x,y$. Every completion maps the ordered charts $(11,31,13)$ with blank tag to chart AA with the corresponding tag. This transfers even a coherent qutrit. These columns exhaust AA at output. At input AA, only the blank therefore returns to AA. The reverse direction carries at least the classical distinction between blank and occupied when both preparations are available.

The stock reflection returns the full qutrit. The archived hidden completion maps the two occupied inputs to the same chart $w=(|31\rangle+|13\rangle)/\sqrt2$ with tags x and y. Tracing out the tag gives exactly

$$
R(\rho)=\rho_{00}|AA\rangle\langle AA|+(1-\rho_{00})|w\rangle\langle w|.
$$

This measure-and-prepare channel carries precisely one classical bit and destroys entanglement with a reference. The claim is restricted to chart AA. [Proof checks](reverse.py) · [Output](reverse.txt)

## 2. A single completion with phase-dependent recovery

Let $D_A$ encode a qubit into $(31,13)$ and $D_B$ into $(32,23)$. Put $D_\pm=(D_A\pm D_B)/\sqrt2$ and $v=D_- (|x\rangle+|y\rangle)/\sqrt2$. Define two isometries

$$
P\psi=D_-\psi\otimes|0\rangle,\qquad Z\psi=v\otimes|\psi\rangle.
$$

Their ranges are orthogonal to each other and to the entire first-use image, which has terminal charts. For the stock reflection U set

$$
L=[I-(P-Z)(P-Z)^\dagger]U .
$$

The bracket swaps P and Z and fixes the orthogonal complement. Both transform by the same leaf permutation and the same minus sign under holder exchange. Thus L is unitary, commutes with both symmetries and retains all nine blank-input columns.

Prepare $(D_A\psi+e^{i\phi}D_B\psi)/\sqrt2$ with blank tag. The first application produces $(|AA\rangle+e^{i\phi}|BB\rangle)|\psi\rangle/\sqrt2$. At preparation and after the first use the two holder branches have orthogonal supports in *each* holder. Neither individual holder nor the tag reveals the phase. A second application of that same L gives

$$
\frac{1+e^{i\phi}}2 D_+\psi\otimes|0\rangle +
\frac{1-e^{i\phi}}2 v\otimes|\psi\rangle.
$$

Since $v\perp\operatorname{ran}D_+$, discarding either side gives a [flagged erasure channel](https://doi.org/10.1103/PhysRevLett.78.3217). For any logical pair at input trace distance d and $\eta=\cos^2(\phi/2)$, the output distances are

| Joint | Chart | Tag | Each holder |
|---:|---:|---:|---:|
| d | ηd | (1−η)d | ηd/2 |

The holder factor follows from $D_+\psi=(|\mathrm{both}\rangle|\psi\rangle+|\psi\rangle|\mathrm{both}\rangle)/\sqrt2$ in local holdings. Every output allows a withdrawal. For logical x versus y the diagonal test “can A withdraw x?” gives probabilities $(1+\eta)/2$ and $(1-\eta)/2$. Dephasing the two holder alternatives fixes the reduced channels at the half split. The distance sum is special to this construction. The distance formulas describe the single return operation. Starting from the damaged chart requires two uses in total. [Fixed-law checks](phase.py) · [Output](phase.txt)

**Sharp bound conditional on the endpoints.** Keep the same phase encoding and allow any fixed quantum channel. Suppose a logical pair of distance d is perfectly visible on the chart at phase zero and invisible there at π. Choose the effect projecting onto the positive part of the output difference at zero. Its signed probability gap is $a+b\cos\phi+c\sin\phi$ by linearity. No effect exceeds d, since pulling it back through the channel and encoding gives an input effect. The maximum d at zero forces $c=0$. The zero at π forces $a=b=d/2$. Thus chart distance is at least $d\cos^2(\phi/2)$. Reversing the endpoint conditions for the tag gives at least $d\sin^2(\phi/2)$. The construction attains both bounds for every pair. The endpoint conditions are extra assumptions.

## 3. Control across completions

Alternatively fix the input holder A. Rotate the four blank damaged columns $(D_A,D_B)$ toward occupied tags with the *opposite* holder's equal-superposition chart, respectively. These orthogonal columns carry identical symmetry actions and lie outside the first-use image. A common rotation by θ following U therefore preserves every first-use column and both symmetries. Its second use gives the same chart and tag distance factors with $\eta=\cos^2\theta$. This time the parameter changes the law. Stock U alone returns the qubit for all phases in section 2. Finite reversibility and the two symmetries do not select the phase response. [Rotation checks](split.py) · [Output](split.txt)

## Reproduction

Use NumPy and Python with assertions enabled. Keep the sibling directory kl_correction_reference_reuse and its pinned sources. From this directory in Bash run

```bash
set -eo pipefail
for check in reverse phase split
do
  python3 "$check.py" | diff - "$check.txt"
done
```
