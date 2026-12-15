"""
Write tests here proving:
  1. A PropertyManager scoped to la-001 (pm-001) is DENIED access to la-002's tenant's
     screening report (rep-002).
  2. The same PropertyManager (pm-001) IS allowed access to their own account's screening
     report (rep-001).

Use the `property_managers`, `properties`, `tenants`, and `screening_reports` fixtures from
conftest.py — don't re-invent the seed data here.
"""
from app.access_control import can_access_screening_report


def test_account_boundary(property_managers, screening_reports, properties, tenants):
    for manager, allowed in zip(property_managers, [(True, False, True), (False, True, False)]):
        for report, expected in zip(screening_reports, allowed):
            assert can_access_screening_report(
                manager, report, properties=properties, tenants=tenants
            ) is expected


def test_fail_closed(property_managers, screening_reports, properties, tenants):
    for props, people in [([], tenants), (properties, []),
                          (properties * 2, tenants), (properties, tenants * 2)]:
        assert not can_access_screening_report(
            property_managers[0], screening_reports[0], properties=props, tenants=people
        )
    assert not can_access_screening_report(
        tenants[0], screening_reports[0], properties=properties, tenants=tenants
    )
