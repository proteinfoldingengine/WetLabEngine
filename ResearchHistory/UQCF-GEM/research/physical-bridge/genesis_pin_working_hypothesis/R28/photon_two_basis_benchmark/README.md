# A two-basis optical benchmark with unequal heralding

**F16/Q02-R28-PHOTON-TWO-BASIS-BENCHMARK · conditional quantum-channel theorem.** [Frozen question](https://github.com/proteinfoldingengine/WetLabEngine/commit/372f9cd517b041e00a0b290eec9ca11fafb66a62) · [Previous photon-sector probability bounds](https://github.com/proteinfoldingengine/WetLabEngine/commit/bd0071e93993ffd16bbf12f3f240c0edb38fbbe6).

## Question and statement

Supply a polarization qubit prepared in one of four pure states P_i±, the antipodal eigenstates of two orthogonal Bloch directions e₁,e₂. Treat the same trace-nonincreasing completely positive map T as the successful branch for all four input states. Its probability of success may differ across the four states, but each must have positive probability. The branch receives the qubit with no separate preparation label. Supply two orthogonal output axes a₁,a₂ and their matching target projectors Q_i±. Let

    f_i± = Tr[Q_i± T(P_i±)] / Tr T(P_i±).
    F_bal = sum of the four f_i±, divided by 4.

If the branch is measure-and-prepare, F_bal≤3/4. The bound is sharp even with unequal success rates. The score weights the four normalized conditional fidelities equally. It is not the ratio of total correct successes to total successes. The result excludes an entanglement-breaking explanation within this channel model above the threshold. It does not certify a particular physical interaction.

## Derivation

Choose the input axes real (X,Z) by a common coordinate change; Choi transposition leaves their projectors unchanged. The normalized Choi state J of a measure-and-prepare branch is separable. Its input marginal R has Bloch vector s. If R has rank one, positivity forces J to be a product with this input support. The normalized output is then the same on every supported input and F_bal=1/2. Otherwise let A=(2R)^(-1/2). The state K=(A⊗I) J (A⊗I) is separable, has unit trace, and has input marginal I/2. Write its product decomposition with weights π_k and input/output Bloch vectors u_k,v_k, each of Euclidean norm at most one.

For each original projector the conditional output is the same as conditioning K on the normalized input projector proportional to √R P_i± √R. Its Bloch vector on the input side is n_i±=(s±B e_i)/(1±s_i), where s_i=s·e_i, δ=√(1−|s|²), and B has eigenvalue 1 parallel to s and δ on its orthogonal plane. To see this, diagonalize R along s. Multiplication by √R scales transverse Pauli components by δ and adds the marginal s to the longitudinal term; the trace is proportional to 1±s_i. At s=0 use B=I. Define

    v_i^in = (n_i+−n_i−)/2 = (B−ssᵀ)e_i/(1−s_i²).

The two-column real matrix V of v_i^in has Gram entries

    (VᵀV)_ij = δ² (δ_ij−s_i s_j)/[(1−s_i²)(1−s_j²)],

since (B−ssᵀ)²=δ²(I−ssᵀ). Here δ_ij denotes the Kronecker delta. The diagonal of I−VᵀV is (|s|²−s_i²)/(1−s_i²), which is nonnegative. Its two-by-two determinant is nonnegative because

    (|s|²−s_1²)(|s|²−s_2²)(1−s_1²)(1−s_2²) ≥ δ⁴ s_1² s_2².

The first two factors dominate s_2² and s_1², and the last two are at least δ² each. Thus V is a contraction even when the two normalized comparison axes cease to be orthogonal.

With marginal I/2 the difference in the output Bloch vectors for the two conditional results of basis i is 2Σ_k π_k (u_k·v_i^in) v_k. Counting matching target outcomes from both bases gives

    4F_bal = 2 + Σ_k π_k Σ_i (u_k·v_i^in)(v_k·a_i) ≤ 3.

The last step uses the contraction V and orthogonality of the output axes to bound each inner product by one. No equality of the success rates has been used.

## Extremizers and rejecting controls

Measure the first basis and prepare its matching output. Retain its two outcomes with probabilities 4/5 and 1/5. The four success probabilities are 4/5, 1/5, 1/2, 1/2. Conditional scores are 1,1,1/2,1/2. This attains 3/4. A single basis allows perfect measure-and-prepare transfer. A rank-one branch that succeeds on all four inputs produces a fixed normalized state and scores 1/2.

If the classical preparation label is supplied to the branch, it can prepare the target with score one, even without receiving the qubit. If the two output axes are parallel, a measure-and-prepare branch can read along the input bisector and prepare the corresponding sign on that single output axis. Its equal-weight score is (1+1/√2)/2>3/4. Identity connects the exact input and output axes with score one, so a high score alone does not force physical change or global information preservation.

## Connection to an optical occurrence

If §4.36.21 independently gives each accepted one-photon fraction at least γ_i± and measured matching fraction F_i± on the same population and calibrated analyzer, then true conditional fidelity is at least max(0,1−(1−F_i±)/γ_i±). A mean of those four lower endpoints above 3/4 suffices, provided the common one-photon input/output success branch is independently justified. In the equal-γ case the sufficient strict condition simplifies to γ>Σ(1−F_i±). For the paper's four reconstructed conditional central values H,V,A,D, that sum is 0.120. This substitution is only a sensitivity calculation. The released optical preparations are weak coherent pulses, the table entries are reconstructed fidelities, and the public summaries do not match all four true input photon-number sectors, true output acceptance fractions and calibrated analyzer outcomes to one common selective map. The source audit already verified the underlying Stokes summaries, not those missing joint premises. There is no empirical nonclassical channel certification from this calculation alone.

The familiar trace-preserving two-mutually-unbiased-basis benchmark is due to Namiki and Tokunaga in the cited work. The proof here isolates the normalization issue for this specific qubit, equal-per-preparation score and trace-decreasing branch. It supplies no general priority claim. The next physical test is an aligned four-preparation record with the one-photon input branch, output detector model, and matched binary outcomes independently established. Strongest mathematical falsifier: one shared measure-and-prepare branch on genuine unlabeled qubits, positive on every input, whose verified balanced score exceeds 3/4.

[Two-basis trace-preserving benchmark](https://arxiv.org/abs/1202.0346) · [Optical article and Extended Data Table 1](https://doi.org/10.1038/s41586-021-03290-z) · [Verified optical Stokes-data receipt](https://github.com/proteinfoldingengine/WetLabEngine/commit/77c05cb1d89d195db17554e8619980cfbf9a40d3).
