# Expanding the record while preserving every ordinary chart probability

Use the notation in [the proof](README.md). This construction varies the implementation across examples. Each example is one isometry with one blank input. No second use or reset is required.

Put $h=(1+2)/\sqrt2$, $f=(1-2)/\sqrt2$ in ket notation. Use four orthogonal tags 0, x, y, w and $q=(x+y)/\sqrt2$. For $0\le\lambda\le1$, fix all terminal blanks and take

$$
V(3j)=-h\,j\,x,\qquad V(i3)=-i\,h\,y,\qquad
V(33)=\lambda f f\,q+\sqrt{1-\lambda^2}\,h h\,w .
$$

Here i,j denote singleton labels and the minus signs multiply entire kets. Each single and double branch is orthogonal since h and f are orthogonal and w is a fresh tag. Both swaps hold and all nine columns are orthonormal. Exchanging nonterminal blanks with their images gives a unitary extension on 36 dimensions. The [script](check.py) verifies these identities.

At 1 this is the [archived balanced lift](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L35-L46) with $u=-v=1/\sqrt2$ and an unused fourth tag. At 0 the map factors into independent local corrections with separate binary flags. The signs on the singleton-removal tags are immaterial to the chart channel. The same ordinary chart transition probabilities hold throughout. The old phase response is the distinguishing test.

Here $Vs=-hh\,q$ and $Vd=\lambda ff\,q+\sqrt{1-\lambda^2}\,hh\,w$. The original chart alone sees trace distance $\lambda$ between the two opposite-phase preparations of the main proof. The cover-number measurement attains that distance. After resolving the terminal, s and d have the same uniform label probabilities and pure tag overlaps of magnitude $\lambda$ at every terminal. Thus $C=\lambda$, $D=\sqrt{1-\lambda^2}$. The four opposite-leaf gaps have magnitude $\lambda/2$. All global input distances are preserved throughout.

| Cover probability gap | Local probability gap | Resolved distance for coherent s vs d | Optimal binary success for ordinary histories | Occupied dimension per terminal |
|---:|---:|---:|---:|---:|
| 1 | 0.50 | 0 | 0.7500 | 3 |
| 0.99 | 0.495 | 0.1411 | 0.7596 | 4 |
| 0.80 | 0.40 | 0.60 | 0.8712 | 4 |
| 0.60 | 0.30 | 0.80 | 0.9342 | 4 |
| 0 | 0 | 1 | 1 | 4 |

## Why the two discrimination columns differ

For the ordinary binary test, give equal prior to both removals and to a single removal chosen uniformly among the four single-removal inputs. This is a classical mixture, distinct from the coherent state s. Under the balanced transition table each hypothesis gives a uniform terminal distribution. At each terminal t the latter mixture has normalized state $P_t/2$, where $P_t$ projects onto the two orthogonal single-removal tag vectors. Let $z_t$ be the normalized double-removal tag vector and $r_t=\|P_t z_t\|^2$. Diagonalizing $|z_t\rangle\langle z_t|-P_t/2$ gives one eigenvalue $-1/2$ and the other two $(1\pm\sqrt{9-8r_t})/4$, padding by zero if needed. Its trace distance is $(1+\sqrt{9-8r_t})/4$.

For **any** isometry with this balanced table, the average of $r_t$ equals L from the main proof, which is at least $C^2$. By concavity and the [Holevo–Helstrom formula, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5), the best binary success with resolved terminal plus all tags satisfies

$$
P_{\rm binary}\le\frac{5+\sqrt{9-8C^2}}8 .
$$

Each example above attains this bound since $r_t=\lambda^2$ at every terminal. The separate 8/9 result in the main proof uses four alternatives and a uniform distribution on the nine original charts.

## Controls against overinterpretation

Multiplying the 33 column by the imaginary unit kills the fixed real contrast C without changing any tag distinguishability. Testing the opposite imaginary phases recovers the missing response. A single null readout cannot establish independence. Conversely, at zero in the real family the full chart channel matches the prior independent implementation on every matrix unit. A chart probability table alone cannot select between these possibilities.

The distinguishability tradeoff concerns one chosen old coherence. No claim is made that extra storage must diminish all accessibility. If the old **entire** quantum input is perfectly recoverable from a subsystem, its complementary output must carry no input information on that code, a standard [privacy and correction result](https://arxiv.org/abs/0711.3438). The chart calculation investigates which particular responses are lost when access is restricted.
