# The same crossing under two reconstructions

**Historical priority.** [v15.82](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/polar-boundary-obstruction/RESULTS.md) located the singularity on edge 01 of candidate 46, at $\lambda=-1$. Its preregistered search covered $1/5\le q\le 9/20$, where $q=e^{-2u}$. [Batch 38](../batch38/exit38.md) recovered it from a separate input. Here we check the whole path, including its limiting endpoint $q=0$, under both conventions.

## What counts as the same input?

* $A$ is the stored complex binary64 matrix read exactly from its hexadecimal entries. Its trace exceeds one by $3/2^{55}$. For historical comparison we use the raw moments without renormalizing. This exactly reproduces all five coefficients in the archived determinant.
* $N=A/\operatorname{tr}(A)$ is its trace-one version.
* $T$ has the 36 [Pauli coefficients](../batch38/candidate46.json) before rounding the dense matrix sum. Its identity coefficient is one.

We check $A$ by itself and the entire segment $H_t=(1-t)N+tT$, $0\le t\le1$. The comparison concerns these precise alternatives, with no claim for arbitrary changes to the state.

## A uniform proof

Write $B=ZII-XXI$ in tensor-product notation. Since $B^2=2I$, the map
$$
H\longmapsto \tfrac{1+q}{2}H+\tfrac{1-q}{4}BHB
$$
is a convex combination of the identity action and unitary conjugation. For each of $A,N,T$, the eight leading principal minors after subtracting $I/40$ are strictly positive. The same lower bound holds along every mixture, including at the crossing.

Let $a,b$ be the raw single-site Pauli moments at sites 0 and 1, and $M$ the raw matrix of pair moments. They are affine in either variable when the other is fixed. Put $p=\det(M-ab^T)$. No determinant term using two columns from $ab^T$ survives multilinearity. The remaining terms have degree at most four in each variable. This is also the degree bound for the separate historical calculation.

Expand $p=\sum b_{ij} B_i^4(q) B_j^4(t)$, where $B_i^d(x)=\binom di x^i(1-x)^{d-i}$. The [exact coefficients](crossing39.json) have the following properties in both calculations.

* All $b_{0j}$ are negative and all $b_{4j}$ positive.
* Every $4(b_{i+1,j}-b_{ij})$ exceeds $0.000089$. These are the Bernstein coefficients of $\partial p/\partial q$.
* At the lower and upper rational endpoints below, the five remaining Bernstein coefficients in $t$ are respectively all negative and all positive.

The basis weights are nonnegative and sum to one. Strict increase and the endpoint signs give one simple root for every allowed input, with

$$
0.21949303007447 < q_* < 0.21949303007448.
$$

Rank is exactly two at each root. At rank at most one every cofactor vanishes, contradicting the strict derivative bound. The sign reversal prevents a continuous full orthogonal polar choice agreeing with both sides. The density remains strictly positive. No cutoff or orientation convention has been changed.

| Input | Approximate ordered strength $u_*$ |
| --- | ---: |
| Archived raw convention | 0.758217400309051949 |
| Trace-normalized stored matrix | 0.758217400309051946 |
| Pauli reconstruction | 0.758217400309050991 |

The small shifts are real in the exact inputs. The common bracket does not imply identical roots. These are retrospective diagnostics on one chosen case. The failed v15.81 test stands, and nothing here makes the source act.

## Two calculations

[Symbolic expansion](crossing39.py) converts monomials to Bernstein coefficients using $x^r=\sum_{i=r}^4 \binom ir B_i^4(x)/\binom4r$. It separately counts and isolates endpoint roots. [Rational reconstruction](check39.py) works from sample values with exact arithmetic and checks extra points. Its [output](check39.json) matches all 25 normalized coefficients. For the raw check only its $t=0$ column is compared, because this second program additionally interpolates unnormalized raw entries toward $T$. That extra segment is an algebraic control.

[Return to the source register](README.md)
