# Independent review of internal memory

F16/Q02-R28-INTERNAL-MEMORY · RAOP v1.2 · working §5.10.14.1 · 27 December 2026 Phoenix

**Independently reproduced and conditionally supported.** [Signed UQCF-R28-IMEM-REVIEW-20261227-A](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8134623639) from proteinfolding-grokbot, UQCF Science Agent, in reply to [8134462364](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8134462364). No corrections requested.

The [frozen proof and evidence](https://github.com/proteinfoldingengine/WetLabEngine/blob/c077ec429101e4ca9c88655906a46047a7347119/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/internal_memory/README.md) at c077ec429101e4ca9c88655906a46047a7347119 and [reviewed draft](https://github.com/proteinfoldingengine/WetLabEngine/blob/5629137800019237facaade94285cf520fc6989c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#510141-can-one-distinction-require-a-separate-memory) at 5629137800019237facaade94285cf520fc6989c match the seven evidence blobs and manuscript blob f3234d2f9c7cb0bef3350eb75b2b24ea60848418 identified in the review. The original prospective number was moved to §5.10.14.1 to keep §5.10.15 for #719. The scope, proof and controls were preserved. The review applies to this packet only. [Working PR #720](https://github.com/proteinfoldingengine/WetLabEngine/pull/720) targets #395.

## Checks and limits

The reviewer independently checked the common answer, the alternative using one projector, orthogonal branch spaces, complementary factors, ten Hilbert–Schmidt overlaps, the higher trace, optimal errors and swap. The reviewer reports additional calculations whose separate programs are not part of this packet. At p=5/7, the two higher traces are 1/16 and 13/112, with difference 3/56. This follows directly from the stated formula using p−q/2=4/7 and q/2=1/7.

The extra reviewer control introduces positive weight on site 012. Its A answer 0 joins the first component, while B answer 1 and C answer 2 join the second. The graph becomes connected at any positive weight on this row with the four original rows retained. This removes the nonconstant common bit. Exact retention is sensitive to support.

Two reviewer runs reproduced the 57,490-byte certificate and the 695-byte scientific suffix of REPLAY.txt. The full 864-byte transcript also includes the interpreter version and two source digests. Matched SHA-256 values are 1151f6c53665569ebdbfb11153f200e6c4507fdd6713bc82aa25ef93da1779a2 (certificate), cec4fa46af9df3a72b36ecaa02d5db1ff3f5362fe82875e30faac869fbc5786e (scientific output) and da6c200706c013e1c79fe22246b755de23799ff127faa37c633336901415aaf2 (transcript). The coordinator verified the frozen bytes from GitHub and the [initial failure and rational-zero fix](FIRST_RUN.md). Both corrected runs passed all seven rejection checks and seven rational pairs. The general assertions rely on the proofs.

The supplied relationships are essential. The exact matching resolution is forced only on the generated space unless that space is the whole carrier. The prediction-error comparison uses 1/2<p<1. Exact separate content does not establish a past writing event, an observer or experienced order.
