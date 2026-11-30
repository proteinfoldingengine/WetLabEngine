"""Publication-audit wrapper for the P1 unique-overlap review."""
from pathlib import Path
import sys
import uqcf_p1_unique_overlap_review as review

sys.modules["uqcf_natural_p1_consumer_review"] = review
import uqcf_natural_p1_consumer_publication as base

base.TARGET = Path("p1_unique_overlap_publication")


if __name__ == "__main__":
    base.main()
