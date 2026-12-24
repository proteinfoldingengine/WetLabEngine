# Batch 84 • Can two bits set a smallest difference?

24 December 2026 · Working reconciliation · [Five historical tests](SOURCES.md) · [500-text ledger](screen.json) · [Screen receipt](status.json)

**For a fixed number of equivalent events, yes. Across sizes, no.** Suppose every event is a fair bit, the law is invariant under all permutations of the events, every binary word has positive probability, and the events together have exactly two bits of Shannon entropy. Even with all four restrictions, pairwise disagreement can fall arbitrarily close to zero as the number of events grows. At each fixed size the minimum is attained. The assumptions that give it force can be tested separately.

The distance here is the chance that the indicators differ in a common draw. All one-event marginal laws are identical. Someone given only one unlabelled marginal would see zero distributional distance throughout. Joint comparison is a substantive premise.

## Exact finite minimum

Let $n\ge3$, let $J$ count ones in a word, and let $C=J(n-J)$ count disagreeing unordered pairs. Then

$$d=\frac{2\mathbb E C}{n(n-1)}.$$

This is the average pair disagreement for any law and the common disagreement for an exchangeable law. Put

$$P_\beta(x)=2^{-\beta C(x)}/Z,\qquad Z=\sum_{j=0}^n {n\choose j}2^{-\beta j(n-j)}.$$

Choose the unique positive $\beta$ for which $\log_2 Z+\beta\mathbb E_\beta C=2$. The left side is the entropy of this law. It decreases continuously from $n$ to 1 as the weights concentrate on the two constant words. Its derivative for positive $\beta$ is $-\beta\ln(2)\,\mathrm{Var}_\beta(C)<0$.

For any law $P$, nonnegativity of relative entropy (apply $\ln t\le t-1$ to the likelihood ratio on the support of $P$) gives

$$H(P)\le\log_2 Z+\beta\mathbb E_P C,$$

with equality only for the displayed Gibbs law. Thus $H(P)\ge2$ forces $\mathbb E_P C\ge\mathbb E_\beta C$. The optimizer already has full support, permutation symmetry and fair marginals by complementation. This proves uniqueness and strict positivity of the finite minimum. For $n=2$ the only two-bit law is uniform and $d=1/2$.

## How fast the minimum falls

Write $L=\log_2 n$. Then $d_{\min}\sim 2/(nL)$, meaning that the ratio tends to 1.

For the lower bound use the entropy inequality at the trial value $b=(L+\log_2 L)/n$. Its partition sum is $2+O(1/L)$. To see this, reflect about $n/2$ and keep the two constant words separately. For $1\le j\le n/L$, use $ {n\choose j}\le n^j $. Each term is at most $[2^{1+(\log_2 L)/L}/L]^j$. For $n/L<j\le n/2$, use $ {n\choose j}\le (en/j)^j $ to get a bound $[eL/\sqrt{nL}]^j$. Both tails sum geometrically for sufficiently large $n$, and the second starts above $n/L$. Consequently

$$d\ge\frac{2(1-O(1/L))}{(n-1)(L+\log_2 L)}.$$

For an upper bound split mass $1-p$ equally between the constant words and mass $p$ equally among the $2n$ words with a single minority bit. With $h$ binary entropy, choose $h(p)+pL=1$ on $(0,1/2)$. This gives entropy two, $p\le 1/L$, $pL\to1$ and $d=2p/n$. This comparison may omit words. The lower-cost Gibbs optimizer was proved optimal over all laws of entropy at least two and itself gives positive mass to every word.

## What the initial calculation was measuring

With probability $q$ take $n$ independent fair bits and otherwise repeat one fair bit. Tune $q$ for joint entropy two by continuity between 1 and $n$. Conditioning on the mixture choice and bounding the information in that choice gives $q(n-1)\le1\le q(n-1)+h(q)$. Thus $nq\to1$ and $d=q/2\sim1/(2n)$. This already refutes any fixed floor across sizes.

In fact this mixture approaches the **upper** extreme to leading order in the fair exchangeable two-bit class. For a proof, condition on $J$. Given its count every word is equally likely, hence $2=H(J)+\mathbb E\log_2 {n\choose J}$. Nonconstant words have probability at most $2/L$. Fairness forces both endpoint probabilities to tend to $1/2$, so $H(J)\ge1-o(1)$ uniformly.

For $1\le j\le n/16$, the product formula gives $ {n\choose j}\ge(n/j)^j$, hence its logarithm is at least $4j\ge4C/n$. Reflect at the other end. In the middle, a binomial law of parameter $j/n$ has a mode at $j$ with mass at least $1/(n+1)$. Thus the logarithm is at least $n h(j/n)-\log_2(n+1)\ge4C/n-\log_2(n+1)$. The entropy inequality follows by expanding $1-h((1-z)/2)$ in powers $z^{2m}$ with coefficients $1/[\ln(2)\,2m(2m-1)]$, positive and summing to one, so the series is bounded by $z^2$ for $|z|\le1$. The middle has probability $O(1/n)$ because its log multiplicity grows at least linearly. The expected logarithmic penalty is therefore $o(1)$. Collecting terms yields $2(n-1)d\le 1+o(1)$.

| Events | Minimum disagreement | Uniform mixture |
|---:|---:|---:|
| 4 | 0.07941113 | 0.08240489 |
| 16 | 0.01449654 | 0.02405674 |
| 256 | 0.00059344 | 0.00189045 |
| 4,096 | 0.00002778 | 0.00012170 |

These are numerical probabilities rounded for display. The asymptotic formula converges slowly. At 4,096 events the scaled minimum is still about 0.683 of its limiting value.

## Which assumptions do the work?

- **Keep the size fixed and drop symmetry.** For three events take independent fair $X$ and independent noise bits $U,V$, also independent of $X$, with respective probabilities $\epsilon,v$ of one. Choose $0<\epsilon<1/2$ and $h(v)=1-h(\epsilon)$ on $(0,1/2)$. The invertible recoding $(X,X\oplus U,X\oplus V)$ has full support, fair marginals and entropy two. The first pair disagrees with probability $\epsilon$, arbitrarily small. The average bound still holds.
- **Keep symmetry and allow a ceiling of two bits.** At fixed size take the mixture weight positive and arbitrarily small. Full support survives while entropy tends to one and disagreement tends to zero. The finite bound uses a lower requirement on the entropy actually carried by the block.
- **Keep one underlying two-bit source.** Take a fair bit $B$ and an independent variable that is inactive with probability $1-p$, otherwise drawing $N=k$ with conditional probability $2^{-k}$ for every positive integer $k$, then a uniform $k$-bit word. Its active length entropy and mean length are both two. Choose $1+h(p)+4p=2$. For block size $n$, output that word if active at length $n$ and repeat $B$ otherwise. Each block is fair, exchangeable and fully supported, with $d=p2^{-n-1}$. Each loses some source information. Blocks need not be nested. Requiring every such deterministic block to retain exactly two bits from this same discrete source would force zero conditional source entropy given each block, hence a one-to-one correspondence on the support. Full support at two different sizes would require two different source cardinalities.

A physical minimum would need a separately justified restriction. Even the positive finite bound here supplies neither a physical readout nor a reason an interaction happens. An informative next test is whether the same existing relationships require a lower bound on information carried by each comparison, without assigning it to them by hand.

## Replay

Run Python 3.10+ with assertions enabled. Compare stdout from [check84.py](check84.py) to [output.txt](output.txt) and [minimum.py](minimum.py) to [minimum.txt](minimum.txt). Small cases enumerate words explicitly. Larger cases evaluate binomial weights in log space. The numerical checks do not provide certified intervals. [screen84.py](screen84.py) independently rechecks the ledger against a local cache of original bytes. Source screening and independent mathematical review are separate counts.
