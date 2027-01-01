# What survives in the state and in the recorded outcomes?

**Exploratory follow-up for Aaron Spradlin · 1 January 2027 · GPT research**

Two equally likely histories of the [original instrument](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) end on the same plane. A single later outcome identifies which history occurred with optimal accuracy 60%. Retaining the whole string of later outcomes raises that accuracy toward **71.46%**, given equal prior odds and indefinitely many supplied applications. Meanwhile, after conditioning both candidate states on the same observations, their predictions for the next outcome almost surely converge to each other. The distinction survives every finite step by the [finite proof](README.md).

These statements compare two hypotheses within an existing instrument. The analysis supplies access to the future labels when studying a retained record. It does not establish a physical obligation to produce, store or read those labels. No new law or experimental observation is claimed.

## Three questions with different answers

Begin with $A=(1,0)$ and $B=(2,0)$ from $I/3$. Each original history has probability $5/96$. Condition on the pair and hide which member occurred. Write $X,Y$ for the resulting candidate plane states. A record contains only outcomes **after** the hidden history. The next outcome is one further application beyond that record.

| Number of further calls $n$ | Mean gap in next predictions after the same record | Gap in next predictions when the record is unread | Best accuracy using the entire record of length $n$ |
|---:|---:|---:|---:|
| 0 | 20.00 points | 20.00 points | 50.00% |
| 1 | 15.82 points | 16.67 points | 60.00% |
| 2 | 12.10 points | 13.89 points | 65.00% |
| 3 | 9.06 points | 11.57 points | 67.57% |
| 6 | 3.69 points | 6.70 points | 70.42% |
| Limit | 0 | 0 | 71.46% |

Gaps are total variation (TV) distances multiplied by 100. The first column of gaps uses the probability of each string under the equal mixture of the two hypotheses. The second averages the states separately under each hypothesis and then compares predictions. These averages need not agree because the two hypotheses assign different probabilities to the same string. Accuracy uses only the recorded labels. The limit is rounded from a rigorous interval.

## 1. Conditional prediction decays at a sharp exponential rate

Use the four real tetrahedral normals $n_j$ and $P_j=I-n_j n_j^\mathsf{T}$. Each branch acts by $\sqrt{3/8}\,P_j$. The initial states on plane 0 are $X=9P_0P_1P_0/10$ and $Y=9P_0P_2P_0/10$. Direct multiplication gives plane determinants $d=9/100$ and squared trace distance $D^2=-\det(X-Y)=12/25$. Determinants in what follows are on the two-dimensional planes.

Let $K$ map the starting plane to the ending plane along word $w$ of length $n$, with $k$ changes of face counting from face 0. Each change has singular values $1,1/3$ before the common scaling, since the planes meet along one line and the absolute normal overlap is $1/3$. A repeat acts as the identity before scaling. Thus

$$
m=|\det K|=(3/8)^n3^{-k},\qquad
\sum_{|w|=n}m=(3/4)^n.
$$

Each step has one repeat and three changes. Let $p,q$ be the two word probabilities, $h=(p+q)/2$, $x=(p-q)^2/(4pq)$ and let $T$ be the trace distance between $KXK^\mathsf{T}/p$ and $KYK^\mathsf{T}/q$. Both probabilities are strictly positive. The normalized difference is traceless on the final plane, so $T^2$ is minus its determinant. Expanding $\det(qX-pY)=d(p-q)^2-pqD^2$ gives

$$
h^2T^2=m^2(1+x)(12-9x)/25\le (49/100)m^2.
$$

The maximum occurs at $x=1/6$. The repeat probability is always $3/8$. The other three probability differences sum to zero, so their largest absolute value is the TV gap $\delta(w)$. On the current plane each projected foreign normal has squared length $8/9$. The three directions are 120 degrees apart. In an eigenbasis of the normalized state difference, the absolute probability gaps are $T|\cos(2\theta_j)|/3$, with $\theta_j$ the angle to the projected direction. One of the doubled angles lies within 30 degrees of a multiple of 180 degrees. Consequently

$$
\frac{\sqrt{3}}{6}T \le \delta(w)\le \frac{T}{3}.
$$

For the lower bound, permute the three nonzero labels while fixing 0. This permutes the three possible initial states $(i,0)$ by orthogonal conjugation. For a fixed word the three probabilities all lie between $0.1\,\mathrm{tr}(K^\mathsf{T}K)$ and $0.9\,\mathrm{tr}(K^\mathsf{T}K)$ by their spectra. The largest is at most nine times the smallest. At least one adjacent pair after sorting therefore has ratio at most three, giving $0\le x\le 1/3$. For this pair $hT\ge m\sqrt{12/25}$. At least two of the six ordered pairs qualify. Averaging over the six permutations of every word leaves the sum invariant, even if some words coincide. Combining the bounds gives

$$
\boxed{\frac1{15}(3/4)^n\le \mathbb E[\delta(w)]\le\frac7{30}(3/4)^n.}
$$

The mean is the same under either source separately by swapping 1 and 2. Its $n$th root tends to $3/4$. This is an exponential rate, not an exact stepwise ratio. The sum of the expectations is finite, so the nonnegative gaps sum to a finite number almost surely and converge to zero. Arbitrarily long exceptional paths are compatible with this statement. For a fixed number $k$ of changes and no waiting labels, the three branch amplitudes per change are $\sqrt{3/5}\,P_j$ and the determinant sum becomes $(3/5)^k$. The same argument gives both bounds with this replacement.

## 2. Ignoring intervening labels gives a different exact law

Let $N_j=n_j n_j^\mathsf{T}$ and $\Phi(R)=(3/8)\sum_i P_i R P_i$. The unread map is its own trace adjoint. Since $\sum_i N_i=4I/3$ and $N_i N_j N_i=N_i/9$ for $i\ne j$, expanding gives $\Phi^*(N_j)=5N_j/6+I/18$. The identity term cancels on a trace-zero difference. Thus the gap for one next outcome after $n$ unread intervening applications is exactly

$$
\operatorname{TV}_{\rm unread}(n)=\frac15(5/6)^n.
$$

## 3. A growing record has a strictly limited ability to identify the earlier history

Write $C_n=\frac12\sum_w |p_w-q_w|$. With equal priors, choosing the more likely history for each string gives accuracy $(1+C_n)/2$. Forgetting an outcome cannot increase TV by the triangle inequality. The increase from $n$ to $n+1$ is strictly positive because the prefix consisting entirely of face 0 has equal likelihood under both hypotheses and contributes $(3/8)^n/5$ on extension.

For each word, $Z_w=K(X-Y)K^\mathsf{T}$ has trace $p_w-q_w$ and negative determinant $-D^2m^2$. Its trace norm is the square root of the squared trace plus $4D^2m^2$. Any longer sequence of outcomes starting from this block has total absolute signed mass bounded by its trace norm. To see this, split the block into positive and negative parts, apply the instrument, and sum their traces separately. Hence the increasing record TV has a limit satisfying

$$
C_n\le C_\infty\le J_n=\frac12\sum_w\sqrt{(p_w-q_w)^2+4D^2m^2}
\le C_n+D(3/4)^n.
$$

A repeat leaves the state unchanged and its probability is source independent. Conditional on changing, the three alternatives act by $R\mapsto (3/5)P_jRP_j$ before conditioning on the destination. The number $k$ of changes in $n$ calls has the binomial law with parameter $5/8$ independently of the sequence of change destinations. Given the number of changes, their positions carry no additional source information. Thus $C_n$ is the binomial average of the TV values for exactly $k$ changes. Since the number of changes tends to infinity almost surely under indefinitely supplied calls, both limits agree. This removes idle repeats from the calculation of the limiting bound.

### Integer certificate

For a word of $k$ changes and final face $i$, write the three entries $z_j=(15^{k+1}/8)n_j^\mathsf{T} Z_w n_j$ for $j\ne i$, now using the change-conditioned map. The starting triple is $(-1,1,0)$. If the first slot is the destination, the new triple with the old face first is

$$
(a,b,c)\mapsto(a,6b+3c-2a,3b+6c-2a).
$$

Indeed $P_jn_l=n_l+n_j/3$ for $l\ne j$. The old normal is annihilated by $Z_w$ and the four normals sum to zero, so all mixed products follow by polarization. For example, the mixed product between the first and second active normals has scaled value $(c-a-b)/2$. These identities yield the three displayed entries. For $s=a+b+c$ at the leaf, $\mathrm{tr}(Z_w)=6s/15^{k+1}$ by the tight frame identity. Now $m=5^{-k}$. Applying the preceding bound to change records yields

$$
\frac{\sum |s|}{5\cdot15^k}\le C_\infty\le
\frac{\sum \left\lceil\sqrt{s^2+12\cdot9^k}\right\rceil}{5\cdot15^k}.
$$

The upper numerator uses upward rounding separately at every leaf. Two implementations give the same integers for all $3^{14}=4,782,969$ terminal words taken together.

| Quantity | Exact integer |
|---|---:|
| Lower numerator | 62,655,088,842,957,792 |
| Upper numerator | 62,660,632,164,337,815 |
| Denominator | 145,964,630,126,953,125 |

The resulting limiting success probability lies strictly between **71.4624% and 71.4644%**. This bound concerns one future outcome string with the specified priors. It excludes perfect recovery from the labels, even for an indefinitely long string. It does not constrain arbitrary alternative measurements or many independent preparations.

## Reproduction

The [initial scope](SCOPE.md) discloses the exploratory calculations. The unread-label comparison was added during verification. The [execution log](REPLAY.txt) reports local checks. The finite numerical checks support the derivations above. The limit bound uses the analytic tail inequality as well as the finite enumeration.

1. Run `python3 tetrahedral_memory.py` for the earlier 87,381 checks.
2. Run `python3 weighted.py` for the integer tree and outward bound.
3. Run `python3 verify.py` for the direct qutrit comparison of every unrestricted word through length six. It checks both candidate probabilities, the signed expectation recurrence, the determinant formula, mean bounds, unread gap and record TV including waiting labels.
4. Compile `g++ -std=c++17 -O2 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all matrix_check.cpp -o check` and run `./check` for a second enumeration. This uses the full integer $3\times3$ signed matrix with $Q_j=3P_j$ and sandwiches $Q_j Z Q_j$. It reconstructs both numerators directly from trace and squared matrix norm, checking the sign and determinant on every leaf. The square-root seed is corrected and verified by exact integer inequalities.

Python 3.9+ with the standard library and a C++17 compiler supporting signed 128-bit integers suffice. Keep assertions enabled. These are author-side checks. Independent review is pending.

