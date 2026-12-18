# Exact minimum for the original diagonal anchors

[Setup and separate free-orientation proof](PROOF.md) · [Exact rational checks](check.py)

Fix the **literal** three diagonal anchors of F18. The fourth original flag is fixed by its anchor overlaps because G has rank three. For the alternative fourth flag F, the diagonal c and squared residual $\eta=59/89344$ are fixed by the Gram. Every residual perpendicular to the anchor diagonal with that norm is allowed. In particular the full five-state Gram is automatic, since the original fourth flag lies in the anchor span.

## Exact obstruction to all information going elsewhere

If R is unchanged, the squared column norms of F must be $A,B,C$ followed by zeros, and the columns must be orthogonal. The two nonleading diagonal coefficients already use up B and C, so those columns are fixed. The first column must therefore place its residual of norm $\sqrt\eta$ entirely in an E direction orthogonal to the whole anchor support. This condition is also sufficient. With one such direction one can put the entire residual on $|3,0\rangle$. The E spectrum stays fixed while its density changes by trace distance $\sqrt{A\eta}$. Conversely if E is unchanged, exchanging rows and columns gives the familiar tilt into a spare R direction and the same distance on R.

Thus no spare E direction is needed to vary E, but complete receiver blindness in this embedding requires one. Requiring the last E state to stay within the existing support suffices to rule out blindness. Even a certified bound on its population outside that support strictly below $\eta$ would suffice. Nothing here forces either restriction physically.

## Sharp floor without E-state equality

Restrict E to the three anchor directions. Take phases making the three specified diagonal entries real and positive. Gauge changes can be undone on every flag. Write

$$
 F=\begin{pmatrix} d& x^\dagger\\y&W\end{pmatrix},\quad
 d=\sqrt{A-\eta},\quad a=\sqrt B,\quad b=\sqrt C .
$$

W has two rows and diagonal $a,b$ in its first two columns. Let q be the squared Frobenius norm of the rest of W. Put $t=q+\|x\|^2=\eta-\|y\|^2$. For $\Delta=F^\dagger F-\mathrm{diag}(A,B,C,0,\ldots)$ put $D=\|\Delta\|_1/2$. The operator norm of the traceless difference is bounded by D. Testing its first column yields

$$
 D^2\ge t^2+\|dx+W^\dagger y\|^2.
$$

The least eigenvalue of $WW^\dagger$ is at least $a^2-4q$. To see this, keep only the first two columns, which drops a positive term. The two diagonal entries are at least $a^2,b^2$ and the squared off-diagonal modulus is at most $(a^2+b^2)q=4(b^2-a^2)q$. Subtract $(a^2-4q)I$ and check the two principal minors and determinant.

Consequently

$$
 \|dx+W^\dagger y\|\ge
 \sqrt{(a^2-4q)(\eta-t)}-d\sqrt{t-q}
 \ge a\sqrt{\eta-t}-d\sqrt t.
$$

For the last inequality the loss from the first radical is at most $4q\sqrt{\eta-t}/a$, and the gain on the second is at least $dq/(2\sqrt t)$ when $t>0$. Use $8\sqrt{t(\eta-t)}\le4\eta<ad$. At zero q vanishes.

Let $t_0=\eta a^2/(a^2+d^2)$. For $t\ge t_0$, $D\ge t_0$. Below that threshold the sharp squared lower bound is

$$
 f(t)=t^2+a^2\eta+(d^2-a^2)t-2ad\sqrt{t(\eta-t)}.
$$

It is attained for every such t by taking $F_{01}=-\sqrt t$, $F_{10}=\sqrt{\eta-t}$ and all other off-diagonal entries zero. The difference then has a single traceless two-dimensional block. Strict convexity and the opposite derivative signs at $0^+$ and $t_0$ give a unique minimum. Its argument solves

$$
 (2t+d^2-a^2)\sqrt{t(\eta-t)}=ad(\eta-2t).
$$

Both sides are positive in the bracket. Squaring and testing rational endpoints, followed by direct interval bounds for f, gives

$$
 0.000029587957115<\min D_R<0.000029587957116.
$$

This is a mathematical minimum over the specified states. No fixed effect or detection rate is implied. It does not apply to arbitrary rotated anchor embeddings.

## Counterexample preserving both spectra

In that same two-by-two construction choose a root of

$$
 t(\eta-t)=a^2(\sqrt A-d)^2.
$$

Both roots lie strictly between zero and $\eta$ because $2a<\sqrt A+d$. The block has unchanged squared Frobenius norm $A+B$ and determinant $a\sqrt A$, so both marginal spectra are unchanged. But the leading E population drops by $\eta-t$ and the leading R population by t. This changes E even with the exact original anchors, original dimensions, identical global Gram, and no new occupied local direction.
