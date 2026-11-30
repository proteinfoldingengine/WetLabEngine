"""Publication-audit wrapper for the natural P1 vacancy-gate review."""
from pathlib import Path
import sys
import uqcf_natural_p1_vacancy_gate_review as review

sys.modules["uqcf_natural_p1_consumer_review"] = review
import uqcf_natural_p1_consumer_publication as base

base.TARGET = Path("natural_p1_vacancy_gate_publication")


if __name__ == "__main__":
    base.main()
