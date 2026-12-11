# A parent-bound receipt is produced, but the other retained views do not change

Prospective scope: `af020b6d128c489ef7b7e8a26a94932e62dafad1`. Authoritative original source: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`. This two-arm worked diagnostic was executed only after the scope was committed and read back. Its outcomes were already predicted by disclosed source inspection. It is not a new theorem, physical milestone, full-stack certificate, or positive complete native example.

## Positive retained

The unchanged v16.26 `atomic` function takes a typed accepted loss and the current retained-view state, obtains the actual parent's index from the input parent array, and produces a consistent before/after receipt with its local covering-number flag. The unchanged enclosing `factor` function calls `atomic`, receives its result, and adopts `receipt.after` as its current state. These are existing source operations and an actual adopted result; no new reader or dispatcher was installed.

The initial invocation is the accepted occurrence for this diagnostic. We do not demand a separate origin of that occurrence. The parent array remains explicit native relational input, and the final factorization endpoint remains supplied. The harness's two separate calls to `atomic` and `factor` are comparison calls, not a newly discovered atomic-to-factor dispatcher.

## Exact matched comparison

Parent array: `(-1,0,1,1)`. Thus vertex 1 has children 2 and 3. In both arms, the actual source event removes leaf 3 from indexed view 0. Receiving views 1 and 2 begin identically and are held fixed as the tested receiver restriction.

| Quantity | Active arm | Nontriggering diagnostic arm |
| --- | --- | --- |
| Initial source view 0 | `{0,1,2,3}` | `{0,1,3}` |
| Initial receiving view 1 | `{0,1,2}` | `{0,1,2}` |
| Initial receiving view 2 | `{0,1,3}` | `{0,1,3}` |
| Same source occurrence | View 0 loses 3 | View 0 loses 3 |
| Final source view 0 | `{0,1,2}` | `{0,1}` |
| Parent computed by original source | 1 | 1 |
| Local child-cover number | 1 -> 2 | 2 -> 2 |
| Receipt `trigger` | true | false |
| Receiving view 1 afterward | `{0,1,2}` | `{0,1,2}` |
| Receiving view 2 afterward | `{0,1,3}` | `{0,1,3}` |
| Original factor's internal atomic calls | 1 | 1 |

Every source loss is proper, legal and union-preserving. The original independent `verify_atomic` and `verify_factor` accepted both arms. Read-only profiling confirmed one internal original atomic call and actual adoption of the returned `after` state in each factorization. No native state field, callback, or stored phase was added.

The source's trigger is informative about this global child-cover change. It is not an invocation of a receiver operation. `factor` accesses the receipt field `after`; it does not use `parent` or `trigger` to select a later action. That source fact was determined from the unchanged function body as well as inspecting its adopted output.

## Short proof: all other retained views are invariant

For every legal input to original `atomic(p, Y, i, c)`, the source performs the following assignments:

    z = tuple(v for v in Y[i] if v != c)
    Z = list(Y)
    Z[i] = z
    Z = tuple(Z)

Consequently `Z[j] = Y[j]` for every `j != i`. Parent, covering-number, and trigger computations read these values but do not write another view. The returned receipt therefore preserves every designated off-source view for every admitted atomic input. This is a direct source invariant, not an inference from the two examples.

Original `verify_atomic` independently enforces the same property by rejecting any `j != i` whose before and after views differ. For the supplied one-loss factor endpoint in this diagnostic, the sole internal atomic step already reaches the endpoint; adopting its `after` leaves the same off-source views invariant. This does not claim that every multi-step factorization changes only one view: a different supplied endpoint can request losses in multiple views.

A receiver given the global receipt, rather than only the two declared retained views, could read the differing flag. Such access is a different interface. This diagnostic does not prove that all possible receivers are blind, or that nature lacks a mechanism delivering the receipt. It shows that this particular inherited occurrence-to-receipt producer does not itself perform the additional receiver write being sought.

## Deduplication and unchanged quiet contracts

The original strict unit test used a root with three children and a local change 2 -> 3; its zero test used two identical full views on a different parent array. The original complete bounded enumeration used combinations of distinct views. The nontriggering arm here contains two identical indexed views, so it lies outside that historical enumeration, although the original `atomic` and independent verifier admit it. Both exact receipts are retained for inspection.

The new contribution is this minimal matched worked control, together with a source-specific producer/consumer trace. The underlying off-source invariance and the absence of a response law are already visible in the original implementation and stated scope. The work does not claim a new general theorem.

The arm named `quiet` in the JSON is only this nontriggering diagnostic. It does not replace the fixed nine-dimensional coherent quiet family, or the structural six-state family containing both `(0,1)` and `(1,0)`. None of those earlier guarantees is changed. No 72-case relabeling campaign was run.

## Reproduction and boundaries

From this directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python primary_receipt.py --output-dir receipt_results
```

`receipt_results/PRIMARY.json` preserves the original atomic and factor receipts, original verifier return values, exact source hashes and supplied-input ledger. `FACTOR_TRACE.json` preserves the short adoption observations. Source bytes were checked unchanged afterward. An independently authored finite-set checker is a separate artifact; its verdict must not be inferred from this primary execution.

Disposition: CONDITIONAL_PRODUCER_ONLY; native binding NOT_DERIVED. The useful positive is a genuine parent-bound receipt and adopted state. The still unsupported edge is delivery or consumption of that relation by the relevant other receiver under the unchanged full contract.
