# Replaying the 33 Revision 27 supplements

On 20 December 2026, all **34 programs** exited successfully with empty standard error. Their 17,862 bytes of standard output matched the archived logs byte for byte. The checks used CPython 3.12.16 and SymPy 1.14.0 with assertions enabled and a hash seed of zero.

Use the R27 directory from [the pinned revision](https://github.com/proteinfoldingengine/WetLabEngine/tree/b0834f533abee278daff12b4ddaff19816232660/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27). From the directory containing this file, run the following command with the path to that directory.

```sh
python -B verify.py /path/to/R27 --jobs 4
```

The [manifest](runs.csv) records each program and log by Git blob, with the byte count and SHA-256 of the matching output. The verifier checks the inputs first, stages only the pinned programs and launches each in a fresh process.

The qualitative joint census uses separate enumeration and operator programs. The mutual reference report uses `coherence_reference.py`. The replay establishes computational reproducibility within the supplied models. Independent review of the arguments is a separate check.


## Check the citations and original files

Run `python -B check_map.py ../..` here in a checkout with the adopted edition. The checker verifies its exact identity, the 189-entry register, the chain of 33 recorded source commits, the references and all 101 local report, program and log identities. It checks the recorded chain offline. The original commit objects were checked separately on GitHub.

The `programs` and `outputs` cells in [studies.csv](studies.csv) use whitespace to separate filenames. Row 26 contains two names in each field. [runs.csv](runs.csv) has one program per row.
