# Does resolution create a compulsory next interaction?

**Conditional no-go.** In the pinned nine-slot model the resolved record is incompatible with simultaneous certainty of intact emission. Yet the post-resolution state is a valid persistent quantum state. The two tested exchanges cannot restore any of the missing intact probability, even if contact is granted. The distinction is between incompatible tests of one state and inconsistent requirements on a history.

## Precise test

Use [the inherited weak writer](stock/paired.py) at strength 1/2. On token and pointer define P=VV† for intact emission and Q=B B†, B=|v_q> tensor I for the resolved ray-token subspace. Tensor both with the identity on any earlier carrier or reference. Q is a support test for retention of this token, not the weak outcome density. The stock identity B†V=K_q/3 with K_q=(I+|q><q|)/√2 gives

    spectrum(B† P B) = {2/9, 1/18, 1/18}.

Therefore retaining Q with certainty permits P probability at most 2/9, and conversely. For any joint state the sum of the two probabilities is at most 1+√2/3. To see this, write P+Q as [V B][V B]†. Its nonzero spectrum is that of the two-by-two block Gram matrix with identity diagonal and off-diagonal K_q/3. The normalized sum Vq+Bq attains both probabilities equally. Even the best balanced compromise must miss at least one test with probability at least (1−√2/3)/2 ≈ 26.43%. The bound is sharp for unrestricted states, not an operation proposed for the source.

## Sequential state is consistent

The intact output is VρV†. The supplied selective operation 3Q acting on that output gives, after normalization, B K_q ρ K_q B† / tr(K_q²ρ). The same statement holds with spectators. This is a positive normalized state in Q. The earlier P certainty is a fact about a different preparation stage. Imposing P certainty again on the later state adds a constraint absent from the source. Even if imposed, no process can achieve both certainties on the same output.

There is an explicit persistence counterexample. The [archived face helper](stock/atomic_actualization.py) at zero strength has branches I and 0. The resulting identity channel preserves the entire post-resolution state, including correlations, under arbitrarily many compositions. Even a nonidentity token-only unitary exp(−iφQ) leaves that state unchanged for every φ. This last algebraic control assumes q available and is unnecessary to the identity proof. No elapsed time, mandatory schedule or ongoing external drive is assumed. Allowing an identity continuation does not assert that a real physical system is isolated.

## Test the repair conjecture directly

Any unitary U preserving range(P) as a subspace in this finite model also preserves its orthogonal complement. Hence U†PU=P and every state keeps exactly the same P weight. This conclusion holds for any composition of such contacts, including the [two relational exchange sectors](necessity.md), which fix the writer pointwise. It does not extend to all dissipative channels or conditional postselection.

In the corrected raw focus, the conditional density is 55/56. Because K_q⁴=(5/2)K_q²−I, the P probability after resolution is (5/2−56/55)/9=163/990. Either single reflection leaves that value unchanged. Q probability drops from 1 to 89/99. Indeed each reflection generator G has weight 1/33 on the focus and Q compression on its populated exchange line has weight 1/6, so token leakage is 4(1−1/6)/33=10/99. Thus these contacts can route populations without reducing the writer-range discrepancy. If the only added aim were to maximize the sum of the two certainties within this class, the idle state already achieves the maximum for this initial state.

## Reproduction and scope

Run OPENBLAS_NUM_THREADS=1 python persistence.py in this directory. The replay imports the corrected relational module and its checked stock writer. It explicitly rebuilds axes(0,1,2) because the imported module's test loop reassigns A. It checks the focus and 32 complex rays, five phase choices, both archived face extremes, and the sharp spectral bound. Numerical results in persistence.txt. Independent review pending.

The [all-ray renewal result](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7721771902) presupposes further writer calls. The present test concerns whether another call is required at all. Neither an autonomous launch nor the absence of dynamics under additional physical postulates follows. A useful next discriminator is a source-imposed constraint on allowed continuations that the identity violates and one of the proposed contacts satisfies. Writer-range restoration fails the second test.
