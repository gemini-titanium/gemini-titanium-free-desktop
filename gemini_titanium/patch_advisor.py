"""Patch synthesis verification checks before landing security fixes."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PatchCandidate:
    cwe_id: str
    files_touched: tuple[str, ...]
    tests_green: bool


def validate_patch_candidate(patch: PatchCandidate) -> bool:
    """Require valid CWE identifier, non-empty diff scope, and green regression suite."""
    return patch.cwe_id.upper().startswith("CWE-") and len(patch.files_touched) > 0 and patch.tests_green
