"""
B2, part 1 — implement can_access_screening_report().

Read README.md's domain model first. A ScreeningReport belongs to a Tenant, a Tenant belongs to
a Property, and a Property belongs to a LandlordAccount. A PropertyManager is scoped to exactly
one LandlordAccount.

Work out from that hierarchy which boundary actually gates access to a ScreeningReport.
"""
from app.models import PropertyManager, ScreeningReport, Property, Tenant


def can_access_screening_report(
    actor: PropertyManager,
    report: ScreeningReport,
    *,
    properties: list[Property],
    tenants: list[Tenant],
) -> bool:
    """
    actor: the PropertyManager requesting access
    report: the ScreeningReport they're trying to view
    properties: all known Property records
    tenants: all known Tenant records

    Return True if actor may view report, False otherwise. Fail closed — if anything needed to
    make this determination is missing (tenant not found, property not found), return False.
    """
    if not isinstance(actor, PropertyManager) or not isinstance(report, ScreeningReport):
        return False
    account = actor.landlord_account_id
    if not isinstance(account, str) or not account.strip():
        return False

    tenant = _unique(tenants, report.tenant_id)
    if tenant is None:
        return False
    identified_property = _unique(properties, tenant.property_id)
    return identified_property is not None and identified_property.landlord_account_id == account


def _unique(records, identifier):
    if not isinstance(identifier, str) or not identifier.strip() or not records:
        return None
    matches = [record for record in records if record.id == identifier]
    return matches[0] if len(matches) == 1 else None
