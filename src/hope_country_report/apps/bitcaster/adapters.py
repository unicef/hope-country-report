from typing import Any

from hope_country_report.apps.tenant.utils import active_roles


def user_adapter(user: Any) -> dict[str, Any]:
    """Expose HCR role data to Bitcaster application memberships.

    HCR authorises report access through ``UserRole`` rows (user + group +
    country office, with an optional expiry).  Bitcaster stores this metadata
    on the application membership, where ``Dynamic`` and ``API filters``
    notification policies can use it.

    ``country_office`` mirrors the scalar field used by the upstream
    ``hope-bitcaster`` documentation, while ``country_offices`` keeps the
    complete set for users with roles in more than one office.  Other HOPE
    components should expose the same shape if they want to share Bitcaster
    notification filters.

    ``distribution_list`` is intentionally left unset: HCR resolves the actual
    recipients of each report and passes them in the event options.  A single
    per-user list cannot represent roles in multiple offices and, more
    importantly, Bitcaster rejects registrations that reference a distribution
    list which has not been provisioned beforehand.
    """
    roles = active_roles(user).select_related("country_office", "group")
    offices = sorted(
        {role.country_office.slug for role in roles if role.country_office_id and role.country_office.slug}
    )
    groups = sorted({role.group.name for role in roles if role.group_id})
    return {
        "custom_fields": {
            "country_office": offices[0] if len(offices) == 1 else None,
            "country_offices": offices,
            "groups": groups,
        },
        "distribution_list": None,
    }
