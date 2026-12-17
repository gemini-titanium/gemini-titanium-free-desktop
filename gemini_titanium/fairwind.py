"""Fairwind Beacon authorization scope checks for defensive security workflows."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BeaconProfile:
    tier: str
    tenant_org: str
    audit_log_enabled: bool = True


def check_scope_ready(profile: BeaconProfile) -> bool:
    """Confirm audit logging and organization scope are active."""
    return bool(profile.tenant_org.strip()) and profile.audit_log_enabled and profile.tier == "fairwind-beacon"
