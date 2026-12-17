# How many global eigenspaces can retain local directions and stay aligned?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Overview](DIRECTIONS.md) · [Parent alignment test](SECTORS.md) · [Checks](count_checks.py) · [Output](count_checks.txt)

**The threshold is three for a pair of two-level constituents sharing the same nondegenerate spectrum.** Exactly two global eigenspaces retain a local direction when everything aligns. If three or four do, each of those eigenspaces is misaligned on at least one side. This count includes the kernel once when it exists. Counting only positive eigenvalues changes the converse.

## 1. What counts as a direction?

Work on the tensor product of the two marginal supports. Let the joint state have spectral resolution $\rho=\sum_s\lambda_s V_s$. Use one projector per distinct eigenvalue, keeping each degenerate eigenspace whole. For a projector of rank $m_s$ define

$$
A_s=\frac{\operatorname{Tr}_B V_s}{m_s},\qquad
B_s=\frac{\operatorname{Tr}_A V_s}{m_s},
\qquad A=\operatorname{Tr}_B\rho,\quad B=\operatorname{Tr}_A\rho .
$$

An eigenspace retains a **local direction** on side A if $A_s\ne I/2$. Its two eigenvalues then differ and its local eigenrays are determined. A **mismatch** on A means $[A_s,A]\ne0$. Use the same definitions on B. These tests count global eigenspaces, even when their reduced matrices use the same local axis. They involve no measurement or prescribed minimum gap. A kernel projector describes excluded possibilities without assigning them positive weight.

Assume A and B both have eigenvalues $b>a>0$, $a+b=1$. The inherited example has $a=8/67$. Order the marginal eigenrays so that $A=\operatorname{diag}(b,a)$ and $B=\operatorname{diag}(a,b)$. This choice displays the proof. It does not affect any count.

## 2. Why the directional count is the same on both sides

In fact $A_s$ and $B_s$ have the same eigenvalue gap for each s.

- For rank one this follows from the singular values of the coefficient matrix of the ray. Rank three follows by taking the complement of a rank-one projector.
- If the spectrum consists of two double levels, $\rho=\mu I+(\lambda-\mu)V$ for one rank-two projector V. The equal marginal gaps of $\rho$ imply equal gaps for the two reductions of V and of its complement.
- The remaining rank-two case has a double level $\mu$ and two simple levels $\lambda,\nu$ with projectors U and V. Write $\rho=\mu I+(\lambda-\mu)U+(\nu-\mu)V$. Let $x_A,y_A$ be the Bloch vectors of the reductions of U and V on A, and similarly on B. Their individual lengths match across sides by the rank-one case. The lengths of $(\lambda-\mu)x_A+(\nu-\mu)y_A$ and the corresponding B vector also match, since these are the marginal gaps of $\rho$. Squaring gives $x_A\cdot y_A=x_B\cdot y_B$, because both coefficients are nonzero. Thus $x_A+y_A$ and $x_B+y_B$ have equal lengths. The normalized reductions of the double level $(I-U-V)/2$ have Bloch vectors equal to minus half of those sums.

The completely mixed joint state is excluded by the nondegenerate marginal spectra. Let N denote the common count of directional levels.

## 3. Exact threshold

On either side put $X_s=m_s[A_s,A]$ or its B counterpart. Completeness and the marginal identity imply

$$
\sum_s X_s=0,\qquad \sum_s \lambda_s X_s=0.
$$

One or two nonzero terms cannot satisfy both equations because the eigenvalues are distinct. Thus a mismatch forces at least three directional levels on that side.

For the converse, order the global basis by the planes P spanned by $00,11$ and Q by $01,10$. The marginal constraints yield

$$
\rho=\begin{pmatrix}E&C\\ C^\dagger&O\end{pmatrix},\qquad
E=\begin{pmatrix}d&z\\\bar z&d\end{pmatrix},\quad
O=\begin{pmatrix}b-d&w\\\bar w&a-d\end{pmatrix},\quad
C=\begin{pmatrix}L&M\\-\bar M&-\bar L\end{pmatrix}.
$$

If every level aligns, both partial traces of $\rho^2$ commute with their marginals, since they are weighted sums of aligned reductions. Their off-diagonal entries are $(a-b)M$ on A and $(b-a)L$ on B by multiplication. Thus $C=0$. Conversely if $C=0$, every spectral projector preserves both planes and its partial traces are diagonal.

For $C=0$, each spectral projector of E reduces to a scalar on each side. Its rays have equal component magnitudes when $z\ne0$, and when $z=0$ its sole spectral projector is the whole plane. The unequal diagonal entries of O force two simple eigenvalues and unequal component magnitudes in each eigenray. Those two projectors both retain local directions. If an eigenvalue occurs in both planes, the E component adds a scalar to each unnormalized reduction and cannot remove the O direction. Thus alignment gives exactly $N=2$.

| N | Global eigenspaces with a mismatch on at least one side |
|---|---:|
| 2 | 0 |
| 3 | 3 |
| 4 | 4 |

For $N=3$ the moment bound already covers all three. For $N=4$ all four levels are simple. Suppose a directional eigenray aligned on both sides. Its unequal Schmidt weights would fix its two local Schmidt bases to the marginal eigenrays. The pairing puts the ray entirely within P or entirely within Q, with unequal component magnitudes. The eigenvector equation would put it in the kernel of $C^\dagger$ or C. Since $C\ne0$, a nontrivial kernel requires $\lvert L\rvert=\lvert M\rvert>0$ and its vectors have equal component magnitudes. This contradiction proves the last row. A mismatch need not occur on both sides of an individual ray.

## 4. What changes if only positive levels count?

Three positive directional levels still suffice. With two, both outcomes are possible. The diagonal state $\operatorname{diag}(0,b,a,0)$ has two positive directional levels and aligns. The following example has two positive directional levels and a mismatched kernel at $s=0$.

$$
v=(|00\rangle+|01\rangle+|10\rangle-|11\rangle)/2,\qquad
\rho_s=sI+(b-a)|01\rangle\langle01|+(2a-4s)|v\rangle\langle v|,
\qquad 0\le s<a/2 .
$$

The sum of the two rank-one terms has distinct positive eigenvalues on their joint plane because their rays are independent and nonorthogonal. The joint state has eigenvalue s on the complementary plane. The marginals match A and B, and $L=M=(2a-4s)/4\ne0$. Thus all three levels mismatch. At $s=a/4$ all three carry positive weight. At $s=0$ exactly two do. With only one positive directional level, misalignment is impossible since the kernel contributes at most one further level.

## 5. Why the matched spectra matter

For $\operatorname{diag}(0.50,0.20,0.18,0.12)$ in order $00,01,10,11$, the constituent spectra are $(0.70,0.30)$ and $(0.68,0.32)$. Every global eigenspace is directional and all align. Adding real off-diagonal entries $z=0.08$ and $w=0.06$ in the respective planes and their adjoints gives an example with four entangled eigenrays. Both planes still have unequal diagonals, the four eigenvalues are positive and distinct, and all four rays remain directional and aligned.

The threshold therefore depends on matched local spectra. No universal count forces a mismatch for unrestricted two-level marginals. The theorem classifies existing states and imposes no rule that the third directional level must exist.
