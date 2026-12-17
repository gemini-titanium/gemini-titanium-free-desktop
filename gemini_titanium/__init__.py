"""Gemini Titanium desktop audit and patch-synthesis helper package."""

__version__ = "1.0.0"

from .fairwind import BeaconProfile, check_scope_ready
from .sec_bench import BenchmarkScore, TITANIUM_SCORES
from .patch_advisor import PatchCandidate, validate_patch_candidate

__all__ = [
    "__version__",
    "BeaconProfile",
    "check_scope_ready",
    "BenchmarkScore",
    "TITANIUM_SCORES",
    "PatchCandidate",
    "validate_patch_candidate",
]
