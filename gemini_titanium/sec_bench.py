"""Recorded evaluation suites for Gemini Titanium cybersecurity tasks."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BenchmarkScore:
    suite: str
    score_pct: float
    domain: str


TITANIUM_SCORES: tuple[BenchmarkScore, ...] = (
    BenchmarkScore("SEC-bench Pro", 90.5, "cve-repair"),
    BenchmarkScore("SRE Bench", 86.0, "incident-remediation"),
    BenchmarkScore("CWE-Bench v2", 70.7, "static-audit"),
)
