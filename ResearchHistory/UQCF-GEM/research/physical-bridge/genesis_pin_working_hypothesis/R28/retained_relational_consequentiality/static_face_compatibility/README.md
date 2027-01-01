# Can the tetrahedral outcomes already be present on an unchanged carrier?

**Exploratory mathematics for Aaron Spradlin · January 1, 2027 · GPT**

The [earlier calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/816) compared the ability to identify a hidden history from the entire later record with the ability to predict one more outcome. Does the difference require anything to have happened?

**The probabilities alone admit a static description.** A stronger interpretation would require the four outcomes to be simultaneously represented by parts of the same unchanged state, each part supported where that outcome says it belongs. For the two original histories this is impossible. There is an exact smaller-eigenvalue threshold of **1/4**, and those states have smaller occupied eigenvalue **1/10**. If the outcome weights and supports are required, the weight on a particular original line must decrease by at least **4/45** (8.89 percentage points). A stationary state with no such record remains admissible.

## 1. The static alternative

Use the [original qutrit](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) and [§153 weights](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8286611741). The four unit normals $n_i$ are the even-minus-sign vectors $(\pm1,\pm1,\pm1)/\sqrt{3}$. Write $H_i=n_i^\perp$, $P_i=I-n_i n_i^\mathsf{T}$ and $M_i=\sqrt{3/8}P_i$. For a label word $u$, write $K_u$ for the product of the associated $M$ matrices with the first letter on the right. Define

$$
p(u)=\mathrm{tr}(K_u K_u^\mathsf{T})/3,\qquad
R_u=K_uK_u^\mathsf{T}/(3p(u)).
$$

These are functions of fixed matrices and ordered labels. With $\bar v$ the reversed word, $K_{\bar v}=K_v^\mathsf{T}$. Cyclicity of trace gives

$$
p(u)=p(\bar u),\qquad p(uv)=3p(u)p(v)\,\mathrm{tr}(R_u R_{\bar v}).
$$

The weights sum consistently over either end letter because $\sum_i M_i^2=I$. Thus the entire table, including all conditional comparisons in #816, can be specified through static overlaps on the original qutrit. Nothing requires a word to occur. This representation retains the supplied ordering of label positions. It does not turn the projectors into commuting observables or produce a physical copy of the labels.

The distinction between skipping and ignoring is important. In the supplied instrument $\sum_j p(0j0)=17/192$, whereas $p(00)=18/192$. One unread application and no application are different protocols. In the absence of a protocol the table alone chooses neither. The maximally mixed state is fixed by the unread map and also by doing nothing.

## 2. A sharper static question and its exact answer

Fix the same carrier state $R$ conditioned on a given history, on its last plane $H_i$. All states considered here are real symmetric. Define its native label weights $q_j=(3/8)\mathrm{tr}(P_jR)$. Can the state itself be divided into positive pieces $B_j$ with

$$
\sum_j B_j=R,\qquad \mathrm{tr}(B_j)=q_j,\qquad \mathrm{ran}(B_j)\subseteq H_j\ ?
$$

This is a mathematical feasibility question on the given space. It does not prescribe an update, select a destination, introduce a clock, or require a physical register. A hypothetical separate record with distinguishable labels and these conditional supports would have to give such blocks on the carrier upon taking its diagonal blocks. Conversely such blocks define an ensemble decomposition. Existence alone does not construct a common physical channel for different inputs.

**Theorem.** The decomposition exists exactly when the smaller eigenvalue $\lambda$ of $R$ on $H_i$ is at least $1/4$.

*Proof.* Since $0\le B_j\le R$, positivity confines every piece to $H_i$. For $j\ne i$ the support must be on the line $H_i\cap H_j$. Write $U_j$ for its rank-one projector. Then $B_j=q_jU_j$ is forced. On $H_i$, $P_iP_jP_i=P_i/9+8U_j/9$ by the squared normal overlap. Therefore $q_j=1/24+\mathrm{tr}(U_jR)/3$.

The three lines have pairwise squared overlap $1/4$. In an orthonormal plane basis their projectors come from directions at angles $0,\pi/3,2\pi/3$ up to orientation. Substituting these directions in the outer products gives

$$
\sum_{j\ne i}U_j=\tfrac32P_i,\qquad
\sum_{j\ne i}\mathrm{tr}(U_jR)U_j=\tfrac34R+\tfrac38P_i.
$$

The second identity uses the real symmetric, trace-one hypothesis. Consequently the entire foreign-face contribution and the only possible remaining block are

$$
S=\sum_{j\ne i} q_jU_j=\tfrac14 R+\tfrac3{16}P_i,\qquad
B_i=R-S=\tfrac34R-\tfrac3{16}P_i.
$$

The remaining block already has the correct trace $3/8$. Its positivity is necessary and sufficient, which proves the threshold. This is a test on each conditional carrier, a stronger requirement than fixing only the ensemble average $I/3$.

**Sharp proportional capacity.** Suppose only a fraction $f$ of the complete label distribution must be represented, with each label assigned $fq_j$ and the remainder unrestricted. Feasibility requires $R-fS\ge0$. This also suffices because this residual is on $H_i$ and has trace $1-5f/8$, enough to allocate $3f/8$ to face $i$ and $1-f$ to the unassigned part. Splitting proportionally attains it. Thus

$$
f_{\max}=\min\left(1,\frac{16\lambda}{4\lambda+3}\right).
$$

Immediately after one face, $R=P_i/2$ passes. The histories $A=(1,0)$ and $B=(2,0)$ each have occupied eigenvalues $9/10,1/10$. Both fail. The residual eigenvalue is $-9/80$ and $f_{\max}=8/17$. This fraction refers to prescribed weights in fixed proportions. It is neither a probability that an event occurs nor a fraction of information physically lost.

## 3. How far must the carrier differ if the weights and supports are realized?

Take either source $(a,0)$, $a=1,2$. Its principal line is $H_a\cap H_0$ with projector $U$ and unit vector $u$. The source has $\mathrm{tr}(UR)=9/10$. Now allow any carrier marginal $R'=\sum B_j$ with the prescribed weights and destination supports. We have dropped the demand $R'=R$. For each block,

$$
\mathrm{tr}(U B_j)\le q_j\,\|P_j u\|^2.
$$

The squared projections are 1 for faces $0,a$ and $1/3$ for the other two. The original weights are $3/8,41/120,17/120,17/120$ in that order. It follows that

$$
\mathrm{tr}(UR')\le \tfrac38+\tfrac{41}{120}+\tfrac23\tfrac{17}{120}
=\tfrac{73}{90},\qquad
\mathrm{tr}(UR)-\mathrm{tr}(UR')\ge\tfrac4{45}.
$$

Equality is attainable for this one statistic by putting each block on the normalized projection $P_j u/\|P_j u\|$. No choice of branch update was used in the inequality. The actual supplied unread operation $\sum_j M_j R M_j^\mathsf T$ has weight $137/180$, a drop of $5/36$. These are conditional differences on an existing line. This statistic gives a lower bound on trace distance without claiming the trace-distance optimum.

## 4. Could other label probabilities hide the source?

As a control, relax the three destination probabilities and keep only their sum $c=5/8$, the four supports, and the original unchanged carrier for each source. Even this weaker model forces source-dependent labels. The least possible total variation between the two label laws is

$$
r_{\min}=(96-\sqrt{2553})/120 \simeq 0.37894.
$$

The actual label laws have TV $1/5$, below this minimum. The following argument permits a separate decomposition for each source, which is more permissive than demanding a single source-independent physical implementation.

On $H_0$ the two source matrices are $X_i=P_0/10+(4/5)U_i$ for $i=1,2$. Average any proposed solution with the reflected solution exchanging the sources and labels 1 and 2. This preserves feasibility by convexity and cannot increase TV. The nonzero labels now have weights $(a,b,t)$ and $(b,a,t)$, with $a+b+t=c$. Put $r=a-b$. TV is $|r|$. The face-0 residual has trace $3/8$. Expanding its determinant via $\mathrm{tr}(U_iU_j)=1/4$ for $i\ne j$ gives, for either source,

$$
\det B_0=\frac{851}{25600}-\frac3{16}(r-4/5)^2-\frac{21}{320}t-\frac9{16}t^2.
$$

For fixed $|r|$ this is maximal at $r\ge0,t=0$. Positivity requires the displayed lower bound on $|r|$. It is attained with $t=0$ and $a,b=(5/8\pm r_{\min})/2$. Both are nonnegative, and the residual is positive semidefinite by its trace and zero determinant. No common occupancy is derived from stationarity. With occupancy free, zero foreign-face weight always works.

## 5. Compatibility can return, then becomes rare under supplied applications

The criterion is local to one state. From $A$, the only two-letter continuations that restore compatibility are $(2,3)$ and $(3,2)$. Each has probability $29/2880$ and final plane determinant $729/3364>3/16$. At length three there are six compatible continuations, all obtained by including one repeat around those two changes. Compatibility at the endpoint does not establish a joint static decomposition of the entire history.

For a normalized starting plane state $R$ and a word $w$ with $k$ changes in $n$ further applications, let $p_w$ be its conditional probability. Each step map between planes has absolute determinant $3/8$ on a repeat and $1/8$ on a change, including the branch amplitude. Determinants of the two-dimensional normalized states therefore obey

$$
p_w\sqrt{\det R_w}=\sqrt{\det R}(3/8)^n3^{-k}.
$$

There is one repeat and there are three changes at each step. Summing gives $\mathbb E\sqrt{\det R_w}=\sqrt{\det R}(3/4)^n$. Compatibility requires $\det R_w\ge3/16$, so

$$
\Pr(\text{compatible at depth } n)\le \frac{4\sqrt{\det R}}{\sqrt3}(3/4)^n.
$$

The bound is summable. By a union bound over all depths from $N$ onward, the probability of ever being compatible after $N$ tends to zero as $N$ grows. Thus a path under infinitely many supplied applications almost surely visits compatibility only finitely often. There is no implication that even a single application must occur.

## What the test settles

A fixed probability table explains the statistics. A decomposition into the outcome planes at the assigned probabilities requires an additional simultaneous relationship. For the two earlier histories this relationship conflicts with an unchanged conditional carrier. The minimum change in the specified line weight follows from geometry and the prescribed weights alone. The open physical question is why any outcome-support relationship has to be instantiated. Nothing in this argument rules out a static state retaining the capacities without exercising them.

## Verification and limits

[Scope](SCOPE.md) records the exploratory work known before the independent implementations. [Enumeration](enumerate_words.py) propagates three integer normal expectations and plane determinants. [Direct verification](verify_static.py) uses explicit three-dimensional sandwiches, computes the forced pieces using cross products, checks all principal minors, and compares each named word with the recurrence. Both use Python 3.9+ with assertions enabled and no third-party packages.

For the recurrence, $v_j=\sqrt3 n_j$, $Q_j=3P_j$, and $A$ is the integer matrix before normalization. On current plane $i$, set $z_j=v_j^\mathsf{T}A v_j$. A change to $j$ sends the old face's entry to $z_j$ and the new face's entry to zero. For the other two labels $b,c$, the new entry for $b$ is $6z_b+3z_c-2z_j$ by $Q_jv_b=3v_b+v_j$ and $\sum v_l=0$. A repeat multiplies entries by nine. The plane determinant multiplies by nine on a change and by 81 on a repeat.

Run both Python files in order. [Recorded output](REPLAY.txt) covers the 87,381 unrestricted suffixes through depth eight from $(1,0)$, every ordered distinct initial pair, positive and negative controls, and 7,225 overlap comparisons. The label-law extremum in section 4 is an analytic calculation. The proof of the general result is separate from finite enumeration. These are local author checks for review. No independent verdict, foundational CI run, manuscript adoption or physical demonstration is claimed.

