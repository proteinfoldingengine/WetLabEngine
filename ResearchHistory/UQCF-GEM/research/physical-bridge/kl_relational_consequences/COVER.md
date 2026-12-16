# What happens to an existing chart consequence under one fixed law?

**Conclusion.** Every member of the archived real family admits two inputs distinguished perfectly by the old cover number which become indistinguishable to every chart-only measurement. The output tag carries the entire logical qubit. If the old cover is explicitly required to persist, that condition alone forces perfect influence in both directions. These are distinct claims with different premises.

## Inputs and meaning of preservation

The [stock cover function](https://github.com/proteinfoldingengine/WetLabEngine/blob/454e029478437924b4d94fa3b51a681722e5d3a9/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_leaf_access/stock/atomic.py#L10-L15) counts the smallest number of holders covering both leaves in this star. A digit means held by A alone (1), B alone (2), or both (3). Direct evaluation gives

| Chart | 11 | 12 | 13 | 21 | 22 | 23 | 31 | 32 | 33 |
|---|---|---|---|---|---|---|---|---|---|
| Old cover | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 1 |

Let $P$ be the diagonal projector on cover one and $D$ the projector on the five damaged charts containing a 3. The same $P$ is measured at input and output. A tag initially blank is implicit on inputs. The [archived correction](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L14-L78) is an isometry $V$ from nine inputs to four terminal charts times a tag. A terminal has no 3. Singletons stay at their own values. All four terminal blanks stay fixed. These are model assumptions. The law being applied and the availability of a physical cover reader have not been derived.

For the binary cover, preservation for every chart preparation means $V^\dagger(P\otimes I)V=P$. Its worst probability error is

$$
\delta=\|P-V^\dagger(P\otimes I)V\|_{\rm op}.
$$

The fixed terminal blanks decouple from all damaged images by orthogonality, so this difference is positive and supported on $D$. A change of the old observable to a transported one would instead allow recovery of all input statistics. We keep the original chart reader fixed.

## A complete transfer under each archived law

Use normalized chart kets $B=(11+22)/\sqrt2$, $T=(12+21)/\sqrt2$, $s=(31+32+13+23)/2$, $d=33$, and tag $+=(x+y)/\sqrt2$. For every real archived coefficient pair $u^2+v^2=1$,

$$
Vs=(vB-uT)\otimes +,\qquad Vd=(uB+vT)\otimes + .
$$

Put $q=us-vd$. Then $Pq=q$, $PT=0$, and

$$
V(\alpha q+\beta T)=T\otimes(\beta|0\rangle-\alpha|+\rangle).
$$

Thus the same unitary transfers a whole two-dimensional code into the tag. Old cover contrast one becomes zero on the chart. The chart has no remaining information about that code, even for arbitrary collective measurements on both leaves. All global overlaps survive. Both q and T are invariant under the archived holder and leaf exchanges. The chosen q can depend on which fixed law is tested. The full discrepancy matrix is $|q\rangle\langle q|+u^2(D-|s\rangle\langle s|-|d\rangle\langle d|)$, hence $\delta=1$. This follows by separating the symmetric sum of the four one-duplicate inputs from their three orthogonal differences. Each one-duplicate column has split weight $u^2$, and its split output is orthogonal to the other three.

Ordinary basis preparations also suffice at $u=1,v=0$. The three inputs 21, 31, 23 have respective old covers 2, 1, 1. Their outputs are all chart 21, with tags $0,-x,-y$, respectively. All three labels and their superpositions transfer. No new reader is used in these examples.

### Optional physical reader

To model a bit which already displays $g(C)=1[h(C)=1]$, let $R$ XOR $g(C)$ into the bit, leaving chart and tag alone. Write $Jz=R(z\otimes|0\rangle)$ for consistent chart–reader states. From the same stock reflection $U$ construct the **additional supplied** single unitary $W=R(U\otimes I)R$. It obeys

$$
WJ=JU,\qquad W^2=I.
$$

It respects both swaps. Accuracy of the reader is an invariant constraint, although its recorded value changes. For the q and T code the final chart and the very same bit together are fixed at $T,0$. The tag retains the qubit. The reader starts correlated with the old chart, so this illustrates preservation of a relation with a changing value. It does not claim that the chart generates R or that a separate archival copy of the bit would change. There is no invocation of an inverse after the tested law.

## Dependence on available tag dimension

For an arbitrary correction under the terminal assumptions, $4k\ge9$ is needed for tag dimension k. At $k=3$, the five damaged input directions have only $2(k-1)=4$ nonblank output slots with cover one. Some unit damaged input therefore goes entirely to cover two. Take its final chart marginal, supported on 12 and 21, as the alternative initial chart with blank tag. That alternative remains unchanged. The original cover contrast one is now zero for all chart-only tests. This dimension argument needs no exchange symmetry. The alternative can be mixed.

With both archived swaps and exactly the archived three tag states, the invariant damaged span of s and d maps onto the full invariant nonblank terminal span of $B\otimes +$ and $T\otimes +$. This gives a pure q mapping to $T\otimes +$ up to phase even for complex symmetric corrections. The previous [capacity argument](https://github.com/proteinfoldingengine/WetLabEngine/blob/454e029478437924b4d94fa3b51a681722e5d3a9/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_reciprocal_influence/LEAVES.md) concerns influence after correction. The dimension argument here concerns loss of a definite pre-existing cover value.

At $k\ge4$ one can preserve the old cover exactly, reverse it on every damaged input, or take any intermediate uniform retention probability. The family below supplies all three possibilities. The fourth tag w is invariant under both swaps, and further unused directions can be added. The storage ceiling is therefore a material premise of the forced-loss result.

## If the old cover is required to persist

Consider 13 and 23, with the second leaf duplicated. Let $p_1,p_2$ be their probabilities of retaining cover one. By legal support their terminal choices are respectively 11 or 12, and 22 or 21. The probability that the second output is 1 is therefore $p_1$ versus $1-p_2$. Its absolute gap is

$$
|p_1+p_2-1|.
$$

If $\delta\le\varepsilon$, this gap is at least $\max(0,1-2\varepsilon)$. The same proof with 31 and 32 works in reverse. No symmetry, coherent preparation, tag cap or tuned receiver is required. Exact preservation forces perfect transmission of the singleton in both directions. Independence requires mean cover loss exactly one half on each pair.

If holder exchange acts trivially on the tags, the input 33 is invariant and its image has form $B\otimes a+T\otimes b$ with $p=\|a\|^2$ its retention probability. In the basis $h_+=(1+2)/\sqrt2$, $h_-=(1-2)/\sqrt2$, only the two matched products occur. Their off-diagonal matrix element has real part $p-1/2$. Its magnitude equals [negativity](https://arxiv.org/abs/quant-ph/0102117), since partial transpose converts it into a two-by-two block with opposite eigenvalues. Thus $N\ge|p-1/2|$. Exact retention on 33 forces maximal two-qubit entanglement on the chart. The result presupposes the leaf factorization and the tag action under holder exchange.

## Simultaneously sharp bounds

Define the strength in one direction as the maximum trace distance between the receiving leaf outputs as the sender changes its state, keeping the receiver preparation fixed and using product inputs without ancillary references. Define entangling capability as the maximum output chart negativity over separable leaf preparations, tracing the tag. For a required upper bound $0\le\varepsilon\le1$ on the cover error, either direction has minimum possible strength $\max(0,1-2\varepsilon)$. Under the stated holder symmetry the minimum entangling capability is $\max(0,1/2-\varepsilon)$. These minima hold with at least four available tag directions and the standard two swaps extended by an invariant w.

Take $p=\max(1/2,1-\varepsilon)$, $m_i=\sqrt p\,|i\rangle+\sqrt{1-p}\,|3-i\rangle$ for $i=1,2$. Fix the terminal blanks and send

$$
3j\mapsto m_j\otimes j\otimes x,\qquad
i3\mapsto i\otimes m_i\otimes y,\qquad
33\mapsto (\sqrt p\,B+\sqrt{1-p}\,T)\otimes w.
$$

These are orthonormal, legal, and covariant. Exchanging each damaged blank with its image and fixing the remaining orthogonal space gives a unitary. The discrepancy matrix is $(1-p)D$. The same formula defines valid controls down to $p=0$. At $p=1/2$ the correction is independent with two binary flags. At zero it forces opposite singleton values on damaged inputs. At one it forces matching values.

For the receiving input $\rho$, put $R_0=\rho_{1:2,1:2}$ for its singleton block, $\ell=\rho_{33}$. For sender $\sigma$ put $\mu=\sigma_{11}+\sigma_{22}$ and $z=\sigma_{11}-\sigma_{22}$. Let $t=2\sqrt{p(1-p)}$ and let $\mathcal D_t$ multiply the off-diagonal elements by t. Directly tracing the other outputs gives the receiver state

$$
\mu R_0+(1-\mu)\mathcal D_t(R_0)+
\ell\,[I+tX+(2p-1)zZ]/2,
$$

with Pauli X and Z on the two singletons. For two sender choices the trace distance is at most $(1-t)|(R_0)_{12}|+\ell|2p-1|\le |2p-1|$ by positivity and $1-t\le|2p-1|$. The basis test above attains it.

For pure product inputs, the blank tag sector gives a product. In a normalized single-removal sector the output has form $\alpha m_1\otimes 1+\beta m_2\otimes 2$ or its exchanged version. Its amplitude determinant has magnitude $|\alpha\beta(2p-1)|\le|p-1/2|$. The double-removal sector attains $|p-1/2|$. A pure two-qubit state's negativity equals the magnitude of its amplitude determinant, the product of its two Schmidt coefficients. Convexity after tracing the tags and mixing product inputs gives the upper bound for all separable inputs.

[Reproducible checks](cover.py) · [Recorded output](cover.txt). From this directory run

~~~bash
set -eo pipefail
python3 -B cover.py | diff -u cover.txt -
~~~

The mathematical identities prove the bounds. The test checks the pinned stock replay, the complete optional reader identity, both symmetries, seven parameter values of the four-tag family, and both marginal channels on all 81 matrix units for each value. No measurement or invocation mechanism is inferred from the code.
