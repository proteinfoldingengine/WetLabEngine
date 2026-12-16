"""Replay four saved outputs with no network or nonstandard packages."""
import difflib
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
for name in ("exchange", "common_result", "crosscheck", "delay"):
    run = subprocess.run([sys.executable, "-B", str(root / (name + ".py"))],
                         cwd=root, stdout=subprocess.PIPE, text=True, check=True)
    expected = (root / (name + ".txt")).read_text(encoding="utf-8")
    if expected != run.stdout:
        print("".join(difflib.unified_diff(expected.splitlines(True),
                                            run.stdout.splitlines(True))))
        raise SystemExit("Output mismatch in " + name)
    print(name, "PASS")
