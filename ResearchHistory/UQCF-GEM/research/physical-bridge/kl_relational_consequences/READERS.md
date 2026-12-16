# How much can change behind identical local responses?

## Two laws, identical local channels, opposite joint answers

Use the [two-leaf conventions](COVER.md) with singleton labels 1,2 and duplicate c = 3. Write $A=(11+22)/\sqrt2$, $B=(12+21)/\sqrt2$ and $h_+=(1+2)/\sqrt2$ in ket notation. There are four orthogonal tags 0,x,y,w. Holder exchange fixes them, leaf exchange interchanges x and y. Keep all terminal inputs fixed with blank 0. The two legal isometries differ in just one sign.

$$
cj\mapsto -h_+\otimes j\otimes x,\qquad
ic\mapsto -i\otimes h_+\otimes y,\qquad
cc\mapsto (A\pm \mathrm{i}B)\otimes w/\sqrt2 .
$$

Here i and j are singleton states, while $\mathrm{i}$ is the imaginary unit. Each choice respects both exchanges and extends to the usual unitary that swaps the nonterminal blank subspace with its image. Each records the entire set of removals. Both reproduce all 81 ordinary transition probabilities of the balanced three-tag model.

The only changed column has a unique tag w. Therefore every contribution crossing between cc and other inputs disappears when the tag is traced out. Its chart has uniform diagonal probabilities, and each leaf has density matrix $I/2$, for both signs. It follows that the two laws have identical:

- individual leaf channels, even on entangled inputs with coherent matrix elements
- ordinary chart outcome probabilities for every quantum input
- tag states for every basis input, and tag population statistics for every input.

For cc the same **joint** chart measurement $Y\otimes Z$ has deterministic eigenvalue +1 under one law and −1 under the other. Y and Z are Pauli operators on the singleton basis. The two states are orthogonal. Thus even fully characterizing the individual leaf channels could miss a complete reversal of a relational response. This is a comparison of admissible implementations. The [single-law example](COVER.md) separately follows an existing distinction through one fixed operation.

The phase is not invisible everywhere else. Apply the two laws to $(cc+B)/\sqrt2$. The tag alone has trace distance $1/\sqrt2$ between implementations. Coherent access to a phase relative to the blank is material here.

## A sufficient condition that fixes all the old responses

Keep a coherent terminal reference. Let V send the nine inputs to terminal charts T and a record R. A candidate W may also emit an arbitrarily large system E. Both preserve the whole terminal code with fixed blank states,

$$
V|t\rangle=|t,0_R\rangle,\qquad W|t\rangle=|t,0_R,0_E\rangle .
$$

If E was initially unspecified, retaining the entire coherent terminal code and the pure old blank forces a common E vector by linearity. Let $N_R$ denote the channel obtained by keeping R alone. Write $V|i\rangle=\sum_t |t\rangle |e_{ti}\rangle$ and $W|i\rangle=\sum_t |t\rangle |f_{ti}\rangle$. Then

$$
N_R^V(|i\rangle\langle t|)|0_R\rangle=e_{ti},\qquad
N_R^W(|i\rangle\langle t|)|0_R\rangle=(I_R\otimes\langle 0_E|)f_{ti}.
$$

If these vectors agree for all i,t, the projection of each W column onto the old E blank already has norm one. No other component is available. Thus **preserving just these coherent responses on R forces W to equal V with an unused extra register**, including all old chart consequences. Equality of the entire R channel suffices. The result uses the common terminal reference. Arbitrary input or basis probabilities on R alone do not give these cross terms.

One can measure the relevant matrix elements by polarization using the two real and two imaginary relative phases of each damaged input with each terminal. This is an operationally stronger condition than requiring a distinguishable set of global states. It supplies neither the reference nor the measurement to the chart model.

For stability let d be the square root of the sum of squared Euclidean discrepancies of the displayed vectors. Put $V_0=V\otimes|0_E\rangle$. Expanding the squared column differences and applying Cauchy–Schwarz to the five nonterminal columns gives

$$
\|W-V_0\|_F^2=2\operatorname{Re}\operatorname{Tr}[V_0^\dagger(V_0-W)]
\le 2\sqrt5\,d .
$$

The old terminal columns contribute zero. This is a sufficient bound, with no claim of optimality. It is independent of the size of E.

[Code](readers.py) · [Results](readers.txt). The replay compares both implementations on all input matrix units and checks the reconstruction identity and stability estimate against 100 additional enlarged isometries. These stress tests keep the fixed terminal reference and relax the other support conditions, which the reconstruction proof does not need. For comparison, the earlier [Gram-matrix discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7756471427) fixes the **chart** channel and asks what additional facts can be copied. Here the fixed responses refer to the **record** channel.
