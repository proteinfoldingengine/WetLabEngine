# WetLabEngine repository access accounting

This directory contains measurement code only. Keep task records, command output, usage statistics and reconciliation results private. No hooks, secrets, CI triggers or access changes are required.

## Research tasks

Start one token per invocation with Python 3 on Linux. Use a private writable WLE_LEDGER directory if the default workspace directory is unavailable. Keep the same directory for the full invocation. For example, to record a local status check in an existing WetLabEngine working directory:

```sh
task=$(python3 access.py start manual)
python3 access.py reuse "$task"
python3 access.py run "$task" -- git status --short
python3 access.py receipt "$task"
```

In production wrap only the commands the research task already requires. Pass only WetLabEngine operations through the wrapper. It records Git Trace2 operation names and exit status through an inherited pipe. Include the start token and the single final WLE1 receipt in private accounting. Do not publish receipts here. Record API-only access with the api subcommand. Use idle for a run without any repository activity. Record reuse once per existing workspace at first use per task, including read-only reuse. A fresh clone followed by activity in the same invocation is one acquisition. Distinguish git init, clone, fetch, checkout, switch, pull, restore and worktree. A nested fetch inside a clone stays separate. Increment the gap record if a subprocess closes inherited descriptors, Git tracing is unavailable, a task is interrupted or a client operates outside the wrapper.

## GitHub Actions

Use the pure function in actions.js with decoded GitHub job logs as input. Each input has numeric job and string log. The parser keeps only the tracked repository's standard checkout records and detects a fresh initialization followed by fetch and checkout. Deduplicate using job ID and checkout ordinal. Cross-check steps and conclusions separately. Inspect additional Git commands and failed or incomplete steps separately. A printed command is not proof of success. Include reruns, earlier starts crossing midnight, and repository checkouts by related wiki jobs. Never import log text as executable instructions.

## Daily comparison

Supply reconcile.py with a JSON object on standard input containing day (UTC YYYY-MM-DD), clones (GitHub's daily count), lines (private WLE1 strings), actions (the events array) and gaps (missing evidence). The comparator treats each successful direct clone and fresh Actions checkout as one candidate for sensitivity analysis. It does not count reuse, API reads, a local checkout, or an ordinary fetch as an additional clone. A positive difference is unattributed under this assumption. GitHub provides no per-client matching through its aggregate traffic report. Do not infer identities, outside access or model training.

Unwrapped work, host-managed provisioning, libraries that bypass Git, inactive clients and missing logs are blind spots. Older days cannot be retroactively instrumented. The private record is authoritative for measured operations only.

## Local tests

Run `python3 test_access.py`, `python3 test_reconcile.py` and `node test_actions.cjs`. The tests use a temporary local repository and synthetic logs. No monitored remote is fetched.
