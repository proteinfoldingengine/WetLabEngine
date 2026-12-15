# Revision 24 evidence and reproduction guide

This packet accompanies Aaron Spradlin’s Genesis Pin working hypothesis. The manuscript assigns note numbers 1–90 to specific sources. Notes 91–92 identify this packet and its indexes.

## Choose a check

* [Exact controls](check.py) use only Python 3.10 or later. Run `python check.py` and compare [the recorded output](check.txt). This enumerates all three-bit permutations, tests the four-bit control, expands the two-level amplitude at unit couplings and verifies the conditional extrema of the stated decoder formulas. It assumes the indicated block and slot coefficients.
* [Eight source replays](replay.py) use the 24 objects in [inputs.json](inputs.json). The manifest gives a full commit URL and Git blob hash for each input. It collects compatible dependencies under separate paths, including the stock writer. Review the referenced Python files before execution. The runner reads objects from a local clone, verifies every blob and runs the scripts in a temporary directory. It makes no network request. Fetch the listed research commits first if the clone lacks an object. A checkout of the manuscript branch alone may lack their histories.
* [Filter output](filter.txt) records the two-face and alternative-filter comparisons in note 70. [Replay summary](replay.txt) compares the other seven runs with their archived text files and the filter with this recorded output. A byte difference can reflect library formatting. Inspect the observed output and residuals before interpreting a mismatch.

The recorded environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 with OPENBLAS_NUM_THREADS=1. Use a separate Python environment with these packages. From this directory run the following commands.

```sh
python check.py
python replay.py /path/to/WetLabEngine
```

## Audit boundary

[Source register](sources.csv) maps the first 90 notes to 231 source entries, including repeated citations. The 217 distinct URLs include supporting scripts, stored output and review evidence. GitHub files were retrieved at the cited commits. Directory entries identify the README blob. Pull requests, comments and workflow jobs were located by ID. A successful retrieval does not verify a proof, every fragment anchor or the future availability of a link. External background references are outside the Git object check. Only the eight named replays and exact controls were run for this edition. No independent review of Revision 24 is implied.

[Discovery index](discovery.csv) inventories 155 distinct pull requests and 427 entries from [Part 2](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) through [comment 7736666340](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7736666340). It combines the GitHub searches UQCF-GEM and "Genesis Pin" in WetLabEngine with selected historical pull requests. Topics are keyword hints. A context row can contain a file cited separately by commit. Inclusion does not establish scientific support. This is a dated search inventory, not an exhaustive scan of all branches or historical discussion. The main manuscript identifies which results enter the argument.

## Future revisions

Attach a direct source to every new quantitative claim. Give the inputs and assumptions, state the mathematical step, link a pinned implementation and measured or computed output when present, identify a control that could defeat the interpretation and record the review scope. Mark missing checks explicitly. Preserve historic note numbers and distinguish comments from immutable file evidence. Keep changes to the law separate from changes in what an existing channel can observe.
