# Uniform separation of the signed target from the silent plane

Use weighted coordinates of [276–278], with logical columns $x,u$, $a=9/14$, $b=5/14$, $D=\mathrm{diag}(a,b)$, $\eta=1/\sqrt3$, $k=3/(2\eta)$. For any silent candidate write
$$
R=(r,t,0)^T,\quad S=(s,-kt,s_3)^T,\quad U=(u_1,u_2,0)^T,
$$
where each letter inside the tuples is a complex row. This follows in the basis of [277] by taking the first pointer direction along the projected anchor harmonic. All that is used from the inherited conditions is
$$
\|R\|_F^2=a,\quad \Re\operatorname{Tr}(R^\dagger S)=0,\quad
\|U\|_F^2+\|V\|_F^2=1,
\quad W=22(R^\dagger R+S^\dagger S)+21\eta(R^\dagger S+S^\dagger R)\preceq24D.
$$
Let $C=P_L(R+\eta S)$, $E=S+\eta R$, $K=C^\dagger U+V^\dagger E$, $K_*=\tau e_u e_x^\dagger$, $\tau^2=15/49$, $\tau>0$. Then
$$
\|K-K_*\|_F>\frac{35}{48}\left(\sqrt{15/49}-\sqrt{38/125}\right)>\frac7{5000}.
$$

**1. Anchor estimates.** Put $z=\|t\|^2$, $c=r+\eta s$, $n=\|c\|^2$, $M=22-1/46$. The cross stock gives $\Re(rs^\dagger)=kz$, so $\Re(rc^\dagger)=a+z/2$ and $n=a+2z+\|s\|^2/3$. The contribution to $W$ from the first row is
$$
W_1=22 c^\dagger c-\eta(c^\dagger s+s^\dagger c)+(46/3)s^\dagger s\succeq M c^\dagger c
$$
by completing the square. Every other row contributes a positive semidefinite matrix. Thus $Mc^\dagger c\preceq24D$, equivalently $M cD^{-1}c^\dagger\le24$. Consequently
$$
a+2z\le n\le24a/M=1656/2359<0.702,\quad 0\le z<0.030,\quad
y=|c_u|^2/n\le Y=\frac{24a/[M(a+2z)]-1}{a/b-1}\le155/1348<1/8.
$$
Projecting $W_1$ along $r^\dagger/\|r\|$ gives at least $22(a-z)+63z\ge22a$, hence $|r_u|^2/\|r\|^2\le 2a/[24(a-b)]=3/16$.

**2. A test adapted to each candidate.** Put $g=r-3c/50$, $\alpha=25/33$, $d_j=24D_{jj}/22+3n/1100+z/4$ and $J=\mathrm{diag}(d_x,d_u)-\alpha g^\dagger g$. The second row of $C$ equals $-t/2$, so $C^\dagger C\preceq c^\dagger c+zI/4$. Expanding $W$ gives the identity
$$
E^\dagger E= W/22-\alpha g^\dagger g+(3/1100)c^\dagger c-(53/66)t^\dagger t.
$$
It follows that $E^\dagger E+zI/4\preceq J$. Let $G=d_x-\alpha\|g\|^2=3/11+139z/132$ by the cross stock. Then $\alpha\|g\|^2-d_u=24(a-b)/22-G>0$ and $n+d_x<3/2$.

By Step 1,
$$
|g_x|\ge \sqrt{(a-z)13/16}-3\sqrt n/50>0.65,\qquad
|g_u|\le\sqrt{3a/16}+3\sqrt n/50<0.40.
$$
Therefore $v=g^\dagger/\bar g_x$ has $v_x=1$, $\|v\|<6/5$ and $v^\dagger Jv=G+(d_u-\alpha\|g\|^2)|v_u|^2\le G$. Write $P=c^\dagger c/n$ and
$$
H=(I-P)e_u v^\dagger +(2G/3)P e_u e_x^\dagger,\qquad
h=H_{ux}=1-y+(2G/3)y>7/8.
$$
The two left vectors are orthogonal, so $\|H\|_F\le6/5$. By Cauchy–Schwarz on the real Frobenius pairing,
$$
\begin{aligned}
\big|\Re\operatorname{Tr}(H^\dagger K)\big|^2
&\le \|CH\|_F^2+\|EH^\dagger\|_F^2\\
&\le \|cH\|^2+\operatorname{Tr}(H J H^\dagger)\\
&\le (1-y)G+(2G/3)^2 y(n+d_x)\le Gh .
\end{aligned}
$$

**3. Uniform gap.** Since $y\le Y$,
$$
(a+2z)\left[\frac{38}{125}\,h-G\right]
\ge (a+2z)\left[\frac{38}{125}(1-Y+(2G/3)Y)-G\right]
=\frac{200637+2708019z-308226940 z^2}{116770500}>0 .
$$
The last polynomial is concave and positive at $0$ and $3/100$. Thus $G/h<38/125$. Since $\Re\operatorname{Tr}(H^\dagger K_*)=\tau h$, Cauchy–Schwarz now gives the asserted lower bound. The last strict comparison follows by rational squaring.

This is a lower bound, without a claim of optimality. It uses even fewer constraints than [276], and concerns the specified diagnostic in that finite model only. The mathematical test $H$ adds no physical probe. If the unweighted signed matrix is used instead, divide this lower bound by $a$ since $\|D^{1/2}\Delta D^{1/2}\|_F\le a\|\Delta\|_F$.
