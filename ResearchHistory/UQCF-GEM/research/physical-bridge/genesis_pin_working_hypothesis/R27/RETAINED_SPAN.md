# A nonzero connection can vanish on the entire encoded family

F16 · proposed Q01-R27-RETAINED-SPAN · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · author replay passed · independent scientific review pending

**No compulsory exterior consequence follows.** Even a contrast whose cross block has strictly positive norm can have exactly zero exterior action on every vector of the inherited code. Its full marginal still represents the contrast faithfully within that code. This separates an internal distinction, a connection in the ambient space and an actual transfer.

## Same coefficients, all records retained

Use [the original writer](NATIVE_LINK.md) W, the three sector isometries Jᵢ and the exterior projector Q = I − JJ†. For each old sector apply Jᵢ to the logical half of the archived Bell input. Reshape the resulting vector as Vᵢ with spectator and old token as rows and old pointer as columns. This is a tensor description, with no instruction to run the relay.

    Vᵢ† Vⱼ = δᵢⱼ I/3.                                           (1)

Indeed the token slots are disjoint between sectors, and within each sector the normalized slot matrices have sum of products equal to I. Equation (1) holds already before the old range test. It also holds if the [archived range split](RELAY_COMBINATIONS.md) is represented coherently with all flags retained. The three coefficient matrices P, S(I−P), (I−S)(I−P) have sum of squared products equal to I. Thus neither the test nor extra flags are required for the counterexample.

Write Fᵢ for the vector obtained by encoding the pointer of Vᵢ with W. F concatenates these orthonormal columns. Write Bᵢ for Fᵢ reshaped with only the fresh pointer as columns. The pointer channel of W is

    Φ(Y) = (7/8)Y + tr(Y)I/24,

by its scalar and eight traceless slots. Thus Bᵢ† Bⱼ = δᵢⱼ I/3 as well. The same result holds for the enlarged nine-column family indexed by old sector and fresh stack, by the same disjoint-slot calculation.

## The full marginal acts internally

For any coefficient matrix X let D(X) be the fresh-pointer trace of F X F† lifted with pointer identity. This is exactly the marginal diagnostic used [previously](OCCUPIED_LINK.md), with all old records included. In row form its action on column k is

    Σᵢⱼ Xᵢⱼ Bᵢ Bⱼ† Bₖ = Σᵢ Xᵢₖ Bᵢ / 3.

Consequently

    D(X) F = F X / 3,             (I_records ⊗ Q) D(X) F = 0.    (2)

This covers all matrix units, mixtures and contrasts without assuming that any new combination can be prepared. Even products of such lifted marginals stay inside the code by induction. On the enlarged family the four fresh range projectors and three fresh sector projectors also preserve the span, since they act on the fresh stack index. No physical application of these matrices is assumed.

## The ambient connection is genuinely nonzero

Let V concatenate the old input vectors, and Z be the [previous off-block map](OCCUPIED_LINK.md). For the original W the isometries √3 Vᵢ in row form have mutually orthogonal images by (1). In those record coordinates the old input vectors are coefficient labels tensored with a normalized Bell vector. Therefore Z(V X V†) is X tensored with the Bell core on these coordinates, extended by zero elsewhere. The core has blocks U(|j⟩⟨k|)/3. The sum of their squared Hilbert–Schmidt norms is (3·2 + 5·12/5)(49/1536)/9 from the traceless slice Gram matrix. Hence

    ‖Z(V X V†)‖²_HS = (49/768) ‖X‖²_HS,       Z(V X V†) V = 0.

For the original A minus B projector contrast the squared norm of X is 335/648. The ambient block has squared norm 16415/497664 while its restriction to the input family vanishes. The internal action in (2) has squared norm 335/5832. These are matrix norms, not probabilities. The earlier strict bound on every bare logical vector applies to logical matrices without a spectator. It does not extend to every vector in the joint record space.

## When is complete cancellation possible?

For the fixed W, take any orthonormal old input family with at least one vector of full pointer Schmidt rank. Then exterior cancellation in (2) for **all** X and all code columns is equivalent to (1). To see necessity choose that full-rank vector as the left index i in the matrix unit X = |i⟩⟨j|. Row multiplication Bᵢ Bⱼ† Bₖ acts on the fresh pointer of Fᵢ by M = (Bⱼ† Bₖ)ᵀ. Full old Schmidt rank implies

    Q (I_token ⊗ M) W = 0.

The exact 81 by 9 linear system in the replay has rank eight and kills the identity, forcing M scalar. Its trace fixes M = δⱼₖ I/3. Inverting Φ, which multiplies the traceless part by 7/8, gives (1). Sufficiency was proved above. Failure of (1) under the rank hypothesis yields some nonzero exterior matrix element. It does not make the corresponding input or action physically available. This criterion concerns all matrix units together, not an individual signal.

Equation (1) is a special case of the [Knill–Laflamme error correction condition](https://arxiv.org/abs/quant-ph/9604034) for a pointer with fixed maximally mixed marginal. The writer-specific calculation here identifies its relation to the exterior test.

## Interpretation and controls

Tracing away the old token and flags in the archived relay gives positive scores for both retained alternatives as previously calculated. With those records retained the joint score is zero. These are different marginal constructions on compatible information. Neither construction compels a discard, an interaction or a physical transition. A static realization preserves the entire distinction. This rules out necessity from these constraints alone. It does not rule out a different law or an already supplied interaction producing a consequence.

Run [retained_span.py](retained_span.py) with Python and SymPy, assertions enabled, alongside native_link.py and writer_strength.py. The [exact replay](RETAINED_SPAN_REPLAY.txt) checks frame overlaps for both record choices, the Bell core and the pointer kernel. The action identities follow algebraically from the overlaps. No independent scientific review or experimental verification is claimed.
