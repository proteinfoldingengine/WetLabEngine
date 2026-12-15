# Exact token retention prevents joint-only motion under intact-writer protection

Conditional theorem for the nine-slot model. Run OPENBLAS_NUM_THREADS=1 python token_lock.py and python fixedline.py in this folder. The former imports the corrected relational replay and hash-checked paired module. The latter uses SymPy. No independent review yet.

## A single input suffices

Let V be the intact weak isometry and B the embedding that attaches the selected token v_q. Extend both by identity on the earlier carrier C. The [archived writer](stock/paired.py) gives T=V†B=K_q/3 tensor I_C at strength 1/2. Its singular values are √2/3 and 1/(3√2), so T is invertible. After the selective operation the normalized input is Y=BσB†. No tomography of σ is assumed.

Consider a deterministic quantum channel E fixing **every density supported on range(V)**, including its correlations with C. This is the pointwise intact-writer condition obeyed by the archived exchange and the matching/differing controls. It is stronger than preserving the range or fixing a single state. Suppose the output for just this one resolved input keeps the token pure and unchanged. Positivity forces E(Y)=BτB†, since the probability on the orthogonal token complement is zero. Preserving both individual states in the previous question implies this token condition.

For any Kraus family each operator maps every vector in range(V) to a multiple of itself, since a sum of positive outputs is pure on every such ray. Linearity on superpositions makes the scalar constant on the subspace. Rotate Kraus indices to obtain A0 V=V and Aj V=0 for j>0. Trace preservation then implies V†A0=V†. Consequently

    V† E(Y) V = V† Y V + sum_{j>0} V† Aj Y Aj† V ≥ V† Y V.

Substitution gives T(τ−σ)T† ≥ 0. Invertibility implies τ≥σ. Equal trace forces equality. Thus **E(Y)=Y**, even for noisy operations. The proof also works with an injective rectangular overlap via a left inverse. It does not require a generator, unitarity, a time parameter, or preservation of both marginals for a whole family of resolved states.

On the corrected original focus the stock reflection, matching reflection and differing reflection each lose 10/99 token-test probability and move the joint state by trace distance 0.211688. Unread differing-sector pinching loses 5/99. These probabilities refer to projection onto the original token, not lost information. A nonunitary control returning an orthogonal ray to the intact range checks the positive additional term. The tests verify examples and inputs. The proof covers general channels.

This also explains the boundary of [the fitted projector example](jointflow.md). Any such nontrivial marginal-preserving transformation must violate pointwise protection somewhere on the intact writer code. The theorem permits consuming the token, protecting fewer intact states, conditioning on success, or gaining an additional correlated input outside this interface. It does not claim that those alternatives work automatically.

## Independent check on the real tangent

Following [the real-orbit dimension result](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7723556829), fixedline.py works in exactly that four-dimensional basis with Y scaled by 165. token_lock.py verifies the original matrix from source. Every real skew generator preserving both marginals to first order has form aK+bN, where K and N are printed in fixedline.txt, [N,Y]=0 and [K,Y]≠0. This follows from ranks five for the orbit map and four for the four local X,Z derivatives. At second order the later subsystem Z expectation has derivative 1155 a²/165 = 7a² for the original density, and 105 a²/165 for the altered density using its own printed basis. The mixed term vanishes. Thus no constant real skew generator on these supports follows the nonzero tangent while keeping both marginals fixed. This includes any constant Hamiltonian giving an initially real tangent here: its imaginary skew-Hermitian-generator component commutes with the initial density and contributes only imaginary entries at second order, invisible to real Z. This is a separate restricted result. It does not exclude time-varying real motion or general complex tangents without intact protection.

The next source test is whether the actual caller requires pointwise protection on all V inputs or only a smaller occupied subspace. A smaller protected subspace can destroy injectivity of the compressed overlap. That reopens the question but does not establish a native contact.
