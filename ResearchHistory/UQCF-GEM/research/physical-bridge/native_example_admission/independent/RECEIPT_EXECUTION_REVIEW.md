# Independent review of the scoped two-arm receipt execution

The scope was published at `af020b6d128c489ef7b7e8a26a94932e62dafad1` before the new execution. The primary output inspected here has SHA-256 `ee3067cfbd6a1f241fbd879c1f1122c84a67ded72b5ac6ab1fb19e9a6e7058a1`.

## Verdict

**PASS for the declared adverse diagnostic; CONDITIONAL_PRODUCER_ONLY; native binding NOT_DERIVED.** This is independent same-model checking, not external Gemini acceptance. It confirms prior static source deductions rather than announcing a new law.

The independently authored `check_receipts.py` uses only the standard library and never imports the original engine, its verifier, or the primary harness. It starts from the fixed parent array, the two fixed before-families, and the fixed actual loss. Exhaustive subset masks of the three views reconstruct the covering minima, surviving old minimum covers, global cover values, complete atomic receipts, and complete single-step factor receipts. The declared two-arm universe is checked exactly, with strict value types and complete nested field membership.

Both full atomic receipts and both full factor receipts agree with this independent reconstruction. The receiving views are initially matched and remain unchanged in both arms. In the active arm the parent cover rises from one to two and its old unique minimum cover is destroyed; trigger is true. In the quiet diagnostic the old cover formed by receiving views one and two survives; cover remains two and trigger is false. The supplied parent relation gives parent one in both.

The checker rejects eight deliberate substitutions: wrong parent, wrong trigger, altered receiving view, missing arm, substituted arm, extra arm, missing factor record, and substituted factor record. These are checker-integrity controls, not additional native event cases or a permutation campaign.

## Original runtime and observer boundary

I read `primary_receipt.py` and the full `FACTOR_TRACE.json`. The harness verifies the original engine and verifier blob hashes before import and verifies those identities again afterward. Its profile function only observes the original factor's internal atomic call and return-time current state; it does not modify locals, replace scientific functions, or add a receiver consumer. The original factor's single atomic call and adopted after-state are visible in both traces.

The primary harness separately calls original atomic and factor with a supplied endpoint. That is an observation/replay arrangement, not an inherited atomic-to-factor dispatcher. The factor's internal call and state adoption are genuine, but its parent/trigger fields are not used to activate another receiver operation.

The quiet diagnostic contains duplicate indexed views. Those duplicates are admitted by original atomic and its independent receipt verifier, although the original campaign enumerator selects distinct view combinations. This distinguishes a legal new adverse fixture from a claim that it was already present in the old enumeration. It does not replace either earlier positive example's quiet family.

## Reproduction

The checker accepts explicit paths, so it is portable inside the frozen packet:

```bash
python independent/check_receipts.py \
  --primary structural/receipt_results/PRIMARY.json \
  --output independent/INDEPENDENT.json
```

Its output is deterministic. The corresponding stdout is:

```text
PASS: 2 complete atomic and 2 complete factor receipts; 8 rejecting controls; no native promotion.
```

The exact source invariant and worked derivation are retained in `RECEIPT_STATIC_WITNESS.md`. The independent output is `INDEPENDENT.json`.
