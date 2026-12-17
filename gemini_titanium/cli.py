"""Command-line diagnostics for Gemini Titanium Fairwind Beacon evaluations."""

import argparse
import json
from .fairwind import BeaconProfile, check_scope_ready
from .patch_advisor import PatchCandidate, validate_patch_candidate
from .sec_bench import TITANIUM_SCORES


def build_summary(org: str = "secops-lab") -> dict:
    profile = BeaconProfile(tier="fairwind-beacon", tenant_org=org, audit_log_enabled=True)
    sample_patch = PatchCandidate("CWE-787", ("src/parser.c", "tests/test_parser.c"), tests_green=True)
    return {
        "model": "gemini-titanium",
        "tier": profile.tier,
        "scope_ready": check_scope_ready(profile),
        "sample_patch_approved": validate_patch_candidate(sample_patch),
        "benchmarks": [
            {"suite": s.suite, "score_pct": s.score_pct, "domain": s.domain}
            for s in TITANIUM_SCORES
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="gemini-titanium", description="Gemini Titanium CLI")
    parser.add_argument("action", nargs="?", default="summary", choices=["summary"])
    parser.add_argument("--org", default="secops-lab")
    args = parser.parse_args(argv)
    print(json.dumps(build_summary(org=args.org), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
