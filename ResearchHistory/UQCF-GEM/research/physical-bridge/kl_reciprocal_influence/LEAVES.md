# A three-state record forces influence in the two-leaf correction

## What is assumed

In the [archived model](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L15-L55) each leaf has a three-dimensional register for its holder set. The orthogonal states 1, 2 and c = 3 mean A alone, B alone and both. Registers X and Y describe different leaves. The two holders are **not** the two independently preparable subsystems. A terminal chart contains no c. We investigate a linear isometry V on the nine inputs with the tag initially blank. We require the following.

1. Every output belongs to the four-dimensional terminal chart space times a tag of dimension k. All four terminal inputs stay unchanged with a blank tag, including their relative phases.
2. For the quantitative result use k = 3. Exchanging holders interchanges 1 and 2 on both leaves, with tags inert. Exchanging leaves also exchanges nonblank tags x and y. V respects both swaps.
3. When invoking legal support, an unduplicated leaf keeps its singleton value. A duplicated leaf resolves to either singleton. This matches [reachable terminal charts](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L19-L35). The central parity argument needs only 1 and 2.

There is no hidden output space beyond the specified tag. We do not assume the real amplitudes, the reflection, an inverse operation, another use, a clock or a final target chart. Entry into the terminal *sector* is a supplied requirement. Unitarity of a full completion implies isometry on blank inputs. Conversely, these isometries extend to a unitary by exchanging the five nonterminal blank inputs with their orthogonal images and fixing the complement. The exchange respects both swaps if the isometry does.

Influence X→Y means that changing a preparation of X while keeping Y fixed changes the reduced output of Y, with the tag discarded. A probability gap for one fixed effect lower-bounds the trace distance. All statements concern one use. They give no physical rule for applying V.

## Why four tag states are exactly enough to remove both influences

Dimension gives $4k\ge 9$. Even without either symmetry, **no k = 3 correction satisfying condition 1 can be non-signalling in both directions**.

Suppose both cross influences vanish for arbitrary local preparations. For any superposition $j$ of the singletons the output of Y on $c,j$ must remain the pure state $j$, as it would for an unduplicated X. Purity and linearity applied to 1, 2 and their sum imply the other part is a common vector $\alpha$ on X and the tag. Similarly inputs $i,c$ give i on X and a common vector $\beta$ on Y and the tag. Orthogonality to all terminal blanks leaves these vectors only the two nonblank tag directions.

Write $\alpha=\sum_i |i\rangle|a_i\rangle$ and $\beta=\sum_j |j\rangle|b_j\rangle$. Orthogonality of the two input families requires $\langle a_i|b_j\rangle=0$ for all i,j. Both spans are nonzero, hence each has dimension one. Thus $\alpha$ and $\beta$ are product vectors with orthogonal pure tags. Absence of both influences forces the same two pure leaf marginals on input cc. Its tag must then be orthogonal to both nonblank directions as well as to the blank, which is impossible. Leaf exchange alone makes any possible influence reciprocal.

Without the swaps one-way influence is possible. Set $h=(1+2)/\sqrt2$, $f=(1-2)/\sqrt2$ in ket notation. Map $cj\mapsto hj,x$, $ic\mapsto ih,y$, and $cc\mapsto fh,x$, keeping all terminal blanks. The second output preserves the singleton block of its own input, replaces c by h and erases coherence between these sectors, independently of X. With X fixed at c the first output changes from h to f as Y changes from h to c. All columns obey legal support.

With **four** tag states use two local binary flags. On each leaf and its own flag exchange $|c,0\rangle$ and $|h,1\rangle$, fixing their orthogonal complement. The tensor product of these two identical unitaries meets all correction and symmetry requirements with the flags exchanged along with the leaves. Neither marginal can be influenced by the opposite input. The [test](leaves.py) verifies this on all 81 input matrix units. Moreover every one of the 81 basis input–output chart probabilities equals that of **both** archived balanced three-tag corrections $u=\pm v$, $|u|=1/\sqrt2$. Their quantum channels differ. This comparison preserves classical transition data and changes the implementation. It does not enlarge the tag of an already fixed channel while retaining that channel.

## A test invariant under exchanging the holder names

The projectors on h and f are unchanged when the names A and B are interchanged. They require coherent access to the singleton alternatives. Write $s_\pm=(ch\pm hc)/\sqrt2$. The holder-even terminal space is spanned by hh and ff, both even under leaf exchange. Every nonterminal blank image is orthogonal to every terminal blank. The nonblank tag has one even and one odd leaf direction $|\pm\rangle=(x\pm y)/\sqrt2$. Therefore

$$
V s_+ = (a_+ hh+b_+ ff)|+\rangle,\qquad
V cc = (d_0 hh+d_1 ff)|+\rangle,\qquad
V s_- = (a_- hh+b_- ff)|-\rangle .
$$

The first two coefficient columns form a two-by-two unitary. Set $t=|b_+|^2$, $r=|b_-|^2$. The probability of the f outcome on either leaf is

| Input | hh | hc or ch | cc |
|---|---:|---:|---:|
| Probability | 0 | $A=(t+r)/2$ | $B=1-t$ |

**Fixed test.** Keep the receiving leaf in the mixture $\sigma_p=(1-p)|h\rangle\langle h|+p|c\rangle\langle c|$. Change the other leaf from h to c. The f probability rises by $(1-2p)A+pB$. At $p=1/4$ this is exactly $(1+r)/4\ge1/4$ in each direction under the **same** V. With legal support the sender can start at ordinary singleton 1 or 2 instead. For input 1c and 2c the two X outputs occupy distinct fixed singleton directions. Their f probabilities on Y match by holder symmetry and average to A on hc. Inputs 1h and 2h stay terminal. These facts prove the replacement.

**No assigned sender.** Give both leaves the identical independent input $\sigma_{1/2}$. Both start in the holder-even subspace. Output parity always agrees, because the entire output lives in span{hh,ff} times tags. Both are odd with probability $(2A+B)/4=(1+r)/4$ and otherwise both are even. This is a nonconstant shared classical record, with no tag readout. Agreement alone would not prove directional influence. The fixed test above supplies the two interventions.

**Calibrated test.** With receiver c, the odd effect on the sender basis h,c has diagonal A,B and off-diagonal magnitude $\sqrt{t(1-t)/2}$. Its eigenvalue spread obeys

$$
g^2=(1-t-A)^2+2t(1-t)\ge 1/4 .
$$

For fixed t, minimize over $A\in[t/2,(1+t)/2]$. The minimum g equals $(1+t)/2$ below $t=1/3$, $\sqrt{2t(1-t)}$ in the middle third and $1-t/2$ above $2/3$. The sum of squared probability gaps for the three antipodal sender pairs h,c and $(h\pm c)/\sqrt2$ and $(h\pm i c)/\sqrt2$ equals $g^2$. Choosing the eigenstates gives at least a half-unit gap.

Alternatively fix the sender change h to c and tune the receiver in span{h,c}. The difference of receiver effects has diagonal $A,B-A$ and the same off-diagonal magnitude. Its top eigenvalue is

$$
\frac{1-t+\sqrt{(2t+r-1)^2+2t(1-t)}}{2}\ge\frac12 .
$$

For $t\le1/2$ the second term under the root is at least $t^2$. Above $1/2$ use $(2t-1)^2+2t(1-t)\ge t^2$. With legal support the same proof works for singleton 1 or 2 as the initial sender. The old input gives zero odd amplitude at receiver h and hence zero off-diagonal contribution. The bound is attained at $t=1,r=0$.

## Sharp witnesses and visibility

For explicit legal examples choose $|m|^2+|n|^2=1$ and phases $\eta,\xi$. Send c1 to

$$
11\,m(|+\rangle+\eta|-\rangle)/\sqrt2+
21\,n(|+\rangle+\xi|-\rangle)/\sqrt2 .
$$

Use both swaps for the three partners. Send cc to $[-n^*(11+22)+m^*(12+21)]|+\rangle/\sqrt2$ up to a phase. The two tag vectors individually have zero inner product with their exchanged versions. This gives the required orthogonality wherever single-duplicate outputs overlap. The cc column is orthogonal to all four by cancellation. Here $t=|m-n|^2/2$ and $r=|m\eta-n\xi|^2/2$.

| $(m,n,\eta,\xi)$ | $(t,r)$ | Check |
|---|---|---|
| $(1,i,1,-i)$ with m,n divided by $\sqrt2$ | $(1/2,0)$ | Fixed gap 1/4, also minimax over p for this sender change and readout since $B=2A$ |
| $(1,-1,1,-1)$ with m,n divided by $\sqrt2$ | $(1,0)$ | Both calibrated bounds tight |
| $(1,i,1,-1)$ with m,n divided by $\sqrt2$ | $(1/2,1/2)$ | Every ordinary sender choice gives the same local state for each fixed ordinary receiver input |

For the last row the local state is the receiver's singleton when present and $I_2/2$ at c. Thus even arbitrary local measurements can miss the influence for chart basis preparations. In that example cc yields a maximally entangled chart. More generally cc gives a pure chart with entanglement negativity $\sqrt{B(1-B)}$. If $\delta=|B-A|\le1/2$, the allowed A interval implies $\min(B,1-B)\ge(1-2\delta)/3$. A null parity response comparing hc with cc therefore still requires negativity at least $\sqrt2/3$ in the cc output.

In the [archived real family](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L34-L46) use $m=v,n=-u,\eta=\xi=1$. Then $t=r=(u+v)^2/2$ and $p=1/3$ gives gap 1/3 exactly. With receiver c, the probability of singleton 1 for sender 1 versus 2 differs by $|v^2-u^2|$. The f probability for sender 1 versus c differs by $|2uv|$. Their squares sum to one. Either diagnostic may fail separately. At balance all diagonal local tests on ordinary chart inputs miss the signal.

[Reproduction code](leaves.py) · [Recorded output](leaves.txt) · [Entanglement bounds](ENTANGLEMENT.md)
