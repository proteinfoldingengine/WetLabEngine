# A silent control preserving both off-diagonal entries

Use the weighted coordinates of [276–278]. Write $a=9/14$, $b=5/14$, $D=\mathrm{diag}(a,b)$, $\eta=1/\sqrt{3}$, $\tau=2\eta\sqrt{ab}$. All arrays in the construction start real. Define
$$
r=\sqrt a(\sqrt{15},-1)/4,\quad t=\sqrt b(1,\sqrt3)/2,\quad u=(-3/10,-1/20),\qquad
F=\begin{pmatrix}-1/4&0\\\tau&1/4\end{pmatrix}.
$$
Stack $\eta r,t$ as the two rows of $E$. Define $V_0=E^{-T}(u^Tr-F^T)$ with rows $v,w$. This gives $r^T u-V_0^T E=F$. Set
$$
G=u^Tu+V_0^TV_0,\quad d=1-\operatorname{Tr}G,\quad h=uv^T,\qquad
\xi=\tfrac12(\sqrt{d-2h}+\sqrt{d+2h}),\qquad
\zeta=\tfrac12(\sqrt{d-2h}-\sqrt{d+2h}).
$$
The exact interval checks give $0.042<d<0.043$, $0.011<h<0.012$. Thus $\xi,\zeta$ are real with $\xi^2+\zeta^2=d$ and $\xi\zeta=-h$. Let $J=\mathrm{diag}(1,i)$ and form weighted rows, writing semicolons inside brackets to stack rows,
$$
R=[r;0;0]J,\quad S=[0;0;t]J,\quad
U=i[u;(\xi,0);0]J,\quad V=i[v;(\zeta,0);w]J.
$$
Take the first two pointer directions as the silent plane. Its projected harmonic has rank one. The anchors have norms squared $a,b$ and $R^\dagger S=0$. The combined norm is one and $\operatorname{Tr}(U^\dagger V)=0$. All Hermitian mean matrices are $J^\dagger$ times a real symmetric matrix times $J$, hence have zero real off-diagonal. The residual equals $J^\dagger Q J$, where
$$
Q=24D-22(r^Tr+t^Tt)-G-\mathrm{diag}(d,0).
$$
Its trace is one and $0.058<\det Q<0.059<ab$. This gives the exact [276] lift to the remaining two rows, restoring global Gram and both zero harmonics.

Yet the full signed matrix is
$$
K=(R+\eta S)^\dagger U+V^\dagger(S+\eta R)=iJ^\dagger FJ
=\begin{pmatrix}-i/4&0\\\tau&i/4\end{pmatrix}.
$$
Both off-diagonal entries, including the correct transition magnitude and the reverse zero, are exact. The error has trace and $\sigma_x$ pairing zero, so undoing the weights gives the correct complex expectations on both inherited priors. Together with the other means this preserves all 30 original probabilities. Only the forbidden signed diagonal entries fail. The full signed-matrix discrepancy therefore cannot be interpreted as a compulsory loss in this off-diagonal contrast alone. This example does not identify a minimum.
