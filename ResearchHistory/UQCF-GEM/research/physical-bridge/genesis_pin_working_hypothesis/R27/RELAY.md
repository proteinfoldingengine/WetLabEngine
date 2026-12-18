# Can a second interaction use the distinction?

17 December 2026 · Revision 27 research note · Author calculation pending independent review

**Yes for a fixed composition, with a restriction on who can read the result.** The second interaction runs on every trial. Its joint output with the original spectator distinguishes the alternatives statistically. The spectator need never participate in the relay. The resulting blank alone remains maximally mixed for this probe. This does not demonstrate an autonomously initiated encounter or a local record in that blank.

## Pre-existing operations and supplied wiring

Use the [four-arm writer](../R25/four_arm.py), [fixed dynamics](../R25/ADDENDUM.md) and [Revision 26 note 29 relay](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7662441765). The connectors between them are supplied here. Use V at strength 1/2, P = VV†, Q = I − P, scalar token S, T = I − S. On half of a maximally entangled qutrit pair apply the specified encoding. Implement the range test with the three amplitudes P, SQ, TQ. Sum all three outputs, tracing out the token and all flags. This is a specific instrument completion. A binary probability alone would not determine the residual state.

On the resulting pointer always run V again. In one diagnostic, test P on the fresh token and original spectator. In the archived relay, instead combine the fresh token with an independent I/3 blank, perform the same P,Q range test retaining both outcomes without their labels, then discard the token. Test the blank and original spectator jointly against the initial maximally entangled state. These are separate final diagnostics. The Born probabilities require repeated trials. The supplied ordering, routing, fresh systems and joint readouts are physical inputs.

## Exact comparison

Signed probability differences (+ minus −) for β = π/2, with first phase α increasing from zero under the fixed generator −A. A is the antisymmetric token projector. The preparation, old joint test and subsequent interactions are identical across signs except for the original phase distinction.

| Observable | α = 0 | α = π/2 | α = π/2 bypassing first range test |
|---|---:|---:|---:|
| First click | 0 | −85/3888 | omitted |
| Fresh token and spectator, range test | 0 | 385/248832 | 0 |
| Relay blank and spectator, Bell test | 0 | −35/559872 | 0 |
| Relay blank alone, any test | 0 | 0 | 0 |

The bypass retains a complete S,T split, the same preparation and the same onward operations. Before the range split the phases act only on the discarded token. The pointer and spectator therefore agree exactly in the bypass. As a separate local control, input |0⟩ instead of the Bell probe. Slot 1 of the fresh token alone then has gap 43/248832, also zero on bypass. This is a different preparation.

## Why it works

The first pointer remains I/3 on the Bell probe because each of the three sector families has a scalar sum of block products. Its correlations can change. Write m = 8/9 + exp(iα)/24 + 5 exp(iβ)/72. Only the scalar token blocks of P and SQ have nonzero Kraus traces. The pointer–spectator Bell probability is therefore (8/9)(|m|² + |1−m|²). Its signed difference is (5/243) sin(α) sin(β).

The script checks all nine matrix units of the existing relay. It acts as X ↦ κX + (1−κ)Tr(X)I/3 with κ = −7/2304. Consequently the final Bell gap is exactly −(35/559872) sin(α) sin(β). Both this gap and the original click gap are nonzero under the same condition. This is operational onset with no flag-dependent switch.

Critically, after old-token discard the SQ and TQ branches together give exactly the same pointer–spectator state as Q alone, since their token supports are orthogonal. The range split carries the effect. Reading the click bit is unnecessary. A causal claim that the click itself drives the next event would be unwarranted. A control replacing the pointer by I/3 while retaining the flags elsewhere leaves the spectator I/3, eliminating the joint gap without changing the first click statistics.

## Competing route

For the separate H = P + T example at 3π/4, the first signed gap is −128/243 and the final relay Bell gap is −49/34992. Bypassing the first range split still gives −7/3888. The fixed evolution already changes accessible correlations, so this example does not isolate mediation. At zero and 3π/2 the evaluated gaps vanish.

## Reproduction and boundary

Run `python -B R27/relay.py` from the hypothesis directory with SymPy 1.14 and assertions enabled. Columns are first click, fresh joint test, separate pure-input slot, and final relay Bell probability. Bypass lines omit the first click. The [script](relay.py) uses exact arithmetic. During development a mistaken zero-bypass prediction for P + T failed, and a spurious symbolic simplification was removed by expanding the Bell probability before simplification and adding explicit bounds and regression checks.

A future claim of autonomous use would require deriving why the second operation is present and accesses the required systems, or showing a pre-existing local consumer that needs no spectator on the same probe. All parameter values here are model predictions, without experimental validation.
