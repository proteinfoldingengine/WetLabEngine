# A one-label surplus identifies a unique repair in the nine-site model

The same call to the unchanged v16.52 normalizer can return without an edit or execute exactly one removal when a single source holding changes. That contrast depends on the supplied priority. A separate calculation over all allowed presentations identifies the same unique nearest repair without selecting a priority. The experiment concerns the occurrence question in [revision 2 of the working hypothesis](https://github.com/proteinfoldingengine/WetLabEngine/pull/232). The October investigation continues to take occurrence as an input.

## Preparations and registered test

The [test registered before execution](https://github.com/proteinfoldingengine/WetLabEngine/pull/212#issuecomment-7498447613) uses the [reviewed nine-site construction](https://github.com/proteinfoldingengine/WetLabEngine/pull/212). Both pairs use its tree, six labels and target ranks (3, 2, 2). Within each pair only one membership differs, at the binary parent, site 2. In particular, the complete initial holding at receiver site 4 agrees. The test compares software activity during a supplied normalization call. It introduces no sampling law.

| Preparation | Edits without surplus, default priority | Edits with surplus, default priority | Priorities giving zero versus positive edits |
| --- | ---: | ---: | ---: |
| Stock canonical state, extra label 5 | 0 | 1 | 1 of 720 |
| Prepared #212 witness with its first cut already applied, extra label 2 restores the original prepared witness | 42 | 43 | 0 of 720 |

Under the default priority the extra arm of each pair starts by removing the surplus. Its remaining trace is identical to the base arm's entire trace, including the initial base state. In the canonical pair, site 4 undergoes no change. In the #212 pair, removing the surplus only changes which primitive comes first and leaves the whole suffix intact. This pair alone cannot establish that the receiver stores the occurrence of the first edit.

Under all 720 priorities, the surplus arms act. The canonical base also acts under 719 priorities. In each pair, exactly 120 priorities make the literal surplus removal first and reproduce the entire base trace afterward. All four preparations pass the historical path verifier for every priority with the corresponding canonical endpoint. Consistently renaming both physical labels and priority reproduces the renamed complete default trace in all 720 cases per preparation. Varying priority with the holdings fixed is a different intervention. Counts over presentations have no interpretation as physical probabilities here.

## Additional test after the priority result

We then allowed all 72 sibling orders as well as all 720 label priorities and compared physical holdings after undoing each presentation change. These 51,840 presentations specify 2,160 distinct canonical endpoint tables. This enumeration compares endpoints. The complete-path priority experiment above holds sibling order fixed.

For each pair, the base is one of those endpoints. From the surplus preparation, the base is the **unique** endpoint at one membership edit. There is a local reason for uniqueness. Every canonical endpoint gives the binary parent exactly two labels, one required by each of its differently labeled children. From the surplus table, a single edit that reaches any endpoint must remove a label at that parent. Removing either child's label would break the required containment. Removing the third label returns the base. The construction can therefore specify the shortest correction across this entire endpoint family even when the software takes a longer route.

The tree, target profile and canonical endpoint family are inputs. Minimizing the number of edits is an analyst's criterion. The stock program takes a supplied call and priority and does not implement that minimization. These results identify what would have to change if alignment with the target family were required. The further physical premise to test is whether any inherited rule makes such a discrepancy consequential to another part of the system, or permits it to persist with a specified probability. Neither preparation supplies evidence for a spontaneous first event or an interaction rate.

## Reproduction

Run `python -B replay.py` in this directory and compare stdout with `results.json`. The script checks the SHA-256 digests of the original producer, verifier and coverage helper, invokes the original normalizer and checks every path against the verifier. The endpoint calculation scores single physical site-label edits and restores site names before deduplicating. The new calculation awaits independent review.
