# All three pairs change while all three rotations stay fixed

The v15.64 numerical gate failed. Its author suggested higher order rotation as a possible cause. The v15.65 test did not support that explanation. The v15.68 repair traced the apparent signal to numerical cancellation. We can say more for the prescribed construction. **The exact rotation is constant throughout the regular interval below.** This proof was derived during reconciliation.

## Recovering the finite result

Take any of the [twelve selected states](README.md#source-register) in v15.58. The smallest density eigenvalue is at least 0.025. On each oriented pair $(i,j)$ the connected Pauli correlation block is $C_e=O_e H_e$ with $O_e$ a proper rotation and $H_e$ positive definite with smallest eigenvalue at least 0.020. Subtract the product of the two single-site mean vectors when forming this block.

For the original hidden perturbation $h=XXX/\sqrt{8}$, all proper partial traces vanish. A concrete global lift of the simultaneous target in v15.63 is

$$
Y=\frac1{8\sqrt3}\sum_{e=(i,j)}\sum_{a,b=1}^3 (O_e)_{ab}\,\sigma_a^{(i)}\sigma_b^{(j)} .
$$

Pauli orthogonality gives zero one-site moments, pair changes $O_e/\sqrt3$, and $\|Y\|_F^2=3/8$. This is the minimum Hilbert–Schmidt norm lift. The zero one-site constraint fixes those nine coefficients. The pair constraints then fix 27 more, leaving only the 27 orthogonal three-site coefficients free in the traceless space. The displayed lift sets them to zero.

The v15.64 rule adds $tY$ times the coordinate of $\sigma-\rho$ along $h$ in the Hilbert–Schmidt inner product. At $\sigma=\rho+\epsilon h$, that coordinate is $\epsilon$. The output and its connected blocks are exactly

$$
\rho+\epsilon h+\epsilon tY,\qquad
C_e(\epsilon,t)=O_e\left(H_e+\frac{\epsilon t}{\sqrt3}I\right).
$$

Both perturbations are traceless Hermitian and preserve the means. Hence the product of means contributes no quadratic correction. For $|\epsilon|\le10^{-4}$ and $|t|\le10^{-2}$, the state displacement has operator norm at most $|\epsilon|(1+|t|\sqrt{3/8})<0.000101$. The shift of each positive factor is at most $10^{-6}/\sqrt3$. Both bounds lie strictly inside the stated margins.

The displayed factorization is therefore the unique polar decomposition for every such setting. At $\epsilon t\ne0$ every pair changes. Every rotation and the ordered loop product stay fixed. The centered four-corner numerator is identically zero. The same reasoning works beyond this rectangle wherever the state is physical and the shifted factors remain positive definite. A vanishing derivative of a general path alone would not establish this.

## An audit of the precision check

The v15.66 plan asks for the norm of the solution $W$ of $HW+WH=Q$, where $Q=O^T\delta C-\delta C^T O$. The archived function named **analytic** reports the maximum Frobenius norm of $Q$. The v15.68 code reuses it and the revised plan names the skew test explicitly. In the eigenbasis of $H$ each entry is divided by a sum of two eigenvalues. The reported maximum $2.309602\times10^{-16}$ therefore bounds the corresponding exact solve by $5.78\times10^{-15}$ using the selection floor. This is below the original $10^{-12}$ threshold. The quantities are distinct.

The earlier converter retained only real parts. The repaired converter transports both components of the already computed floating-point values through decimal strings. It does not rebuild the original lift at 80 digits. A small nonzero numerical residue is consistent with the exact construction. The original failed tests remain part of the record. See the [implementation identities](inputs38.json).

## Independent check

[The reconstruction](null38.py) draws the original candidates, repeats selection, builds the lift directly from Pauli coefficients, solves for $W$ and includes a skew control on each edge. Across 12 inputs, six magnitudes and four sign combinations it checks 288 output states and 864 edge rotations. The largest tested magnitude extends the v15.64 grid to the later audit range. This check tests individual corners, with no division by a small step. [Saved output](null38.json).

The perturbation, reference state, orientation and update are supplied. This local affine construction is not asserted to be a quantum channel on arbitrary inputs. The [linear channel example](channel38.md) tests a different mechanism.

[Source register](README.md#source-register)
