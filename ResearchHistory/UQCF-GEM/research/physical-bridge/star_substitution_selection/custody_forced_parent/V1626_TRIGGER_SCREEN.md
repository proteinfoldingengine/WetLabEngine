# v16.26 trigger screen against the accepted grade-sign repair criterion

Date: 2026-12-03 (America/Phoenix).
Status: frozen source-backed analytical correction; independent review pending.
Scope: the exact archived v16.26 `atomic` receipt and the accepted positive-original-grade fixed-tree model. No native launch, receiver, probability law, or archive-wide impossibility claim.

## 1. New eligible question

The independently accepted first-cut theorem at
`d6b2f00fe583589bee3cdaaf3fdab7208eb3d989` proves that, under the fixed-tree transport premises, the sign of the current grade is exactly the never-cut flag and that a legal loss repairs incompatibility precisely when its address is the singleton shared sign mismatch.

The closest archived named trigger is:

- `ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py`
- blob `c10ac57f988a439144e21898bd2b33ece0838a9b` at `d6b2f00fe583589bee3cdaaf3fdab7208eb3d989`.

The question is whether the existing v16.26 trigger or any postprocessing of its complete receipt can serve as the missing grade-sensitive precommit input.

## 2. Exact source dependence

The stock entry point is
[
	exttt{atomic(raw,before,index,leaf)}.
]
It validates only:

- the parent array `raw`;
- the current ancestor-closed holding rows `before`;
- the addressed role `index`;
- the proposed held non-root leaf `leaf`;
- leaf legality and same-union preservation.

It then computes `after`, local (	au), global (h), their difference, and `trigger`. The trigger asks whether every minimum-size old cover of the affected parent's current children fails after the addressed loss.

No grade, original-owner token, ever-cut flag, history, lineage, source identity, common-source certificate, or gluing result is an argument or branch input. The proposed deletion address is supplied to `atomic`; the trigger does not produce it.

Therefore two histories with the same `raw`, `before`, `index`, and `leaf` have byte-identical complete v16.26 receipts even if their transported grades differ.

## 3. Frozen tree and receipt

Use the seven-site tree
[
R=0, A=1, B=2, u=3, v=4, c=5, d=6
]
with
[
	exttt{parents}=(-1,0,0,1,1,2,2).
]

Let the two receipt rows be roles (x,y):
[
H_x=(0,1,2,3,5,6),qquad H_y=(0,1,2,3,4,5,6).
]
Address the proposed loss (-y(u)), so `index=1`, `leaf=3`.

The union is the full tree before and after. At parent (A), before the loss (y) alone covers both children (u,v), so
[
	au_{m before}=1.
]
After the loss, (x) covers (u) and (y) covers (v), but neither role covers both, so
[
	au_{m after}=2.
]
All other internal sites still have cover rank one. Hence
[
h_{m before}=1,quad h_{m after}=2,quad Delta h=1,quad
	exttt{trigger=true}.
]

## 4. Matched positive-trigger separation

Every site initially holds both roles and has one positive original unit per role.

### Arm I: repair is needed

For (x), execute:
[
-x(u),quad +x(u),quad -x(v).
]
For (y), make no prior edit.

At the checkpoint, the current holdings are exactly (H_x,H_y) above. Since (x) cut and restored (u), (g_x(u)=0); since (y) never cut (u), (g_y(u)>0). The only shared grade-sign mismatch is
[
M={u}.
]
The proposed legal loss (-y(u)) removes the unique mismatch and restores common-source compatibility.

### Arm II: the pair is already compatible

For (x), execute only:
[
-x(v).
]
Again (y) makes no prior edit.

The current holdings, ranks, tree, addressed role and proposed leaf are identical to Arm I. But (x) never cut (u), so
[
g_x(u)>0,qquad g_y(u)>0,qquad M=arnothing.
]
The pair is already common-source compatible before the proposed loss.

Because both arms pass exactly the same four inputs to `atomic`, their entire v16.26 receipts are identical, including `trigger=true`. Thus a positive trigger does not certify that the addressed loss is a grade-sign repair.

## 5. Matched false-trigger repair

Start with both roles currently holding the full tree. For (x), execute
[
-x(u),quad +x(u),
]
and let (y) have no prior edit. Then
[
M={u},
]
so the proposed loss (-y(u)) repairs common-source compatibility.

However, before and after the proposed loss, (x) still covers both children (u,v) of (A). At least one old minimum cover therefore survives:
[
	au_{m before}=1,quad 	au_{m after}=1,quad
h_{m before}=1,quad h_{m after}=1,quad
	exttt{trigger=false}.
]
Thus the exact grade-sign law can select a repair while the stock cover trigger is false.

## 6. Consequence for postprocessing

The positive-trigger arms have identical complete receipt JSON, not merely the same trigger bit. No deterministic or stochastic postprocessing whose entire input is that receipt can distinguish whether the pair required grade-sign repair. The receipt is an incidence/rank-change record; it is not a grade-sensitive producer input.

This conclusion does not rule out:

- a different inherited producer that retains transported grade or provenance;
- a producer with justified joint access to both sign fields;
- a source-backed coupling that actuates on the sign mismatch;
- a different carrier or operation with an explicit native connection.

## 7. Controls and excluded evidence

The two fixtures are direct analytical evaluations of the pinned stock source. The earlier exploratory enumeration of 17,689 states and 63,840 losses is excluded from this frozen claim and is not relabelled as a prospective numerical campaign.

Load-bearing distinctions:

- replacing transported grade by current-support counting grade erases the custody contrast;
- providing grade, history, an ever-cut mask, or a gluing certificate as a new trigger input changes the interface;
- a supplied deletion address is not an address selected by the trigger;
- a software receipt is not a physical receiver record.

## 8. Program status

This is a consequential source correction, not native acquisition. It rules out the existing v16.26 receipt as the missing grade-sensitive precommit producer input.

The surviving obligation remains to derive an inherited producer that, for the same provenance-bound pair:

1. receives or already maintains the shared grade-sign mismatch;
2. changes its next operation because of that mismatch;
3. binds the action to the retained source identity; and
4. delivers an accessible retained consequence.

Immediate action, PN/Bl/Side, receiver availability, autonomous launch, event typing, event/state/record correspondence, probability, universal completion, and physical prediction remain `NOT_DERIVED`.
