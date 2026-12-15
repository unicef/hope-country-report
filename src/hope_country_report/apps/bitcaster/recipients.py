from typing import TYPE_CHECKING

from django.contrib.auth import get_user_model
from django.db.models import Q, QuerySet

from hope_country_report.apps.tenant.utils import active_role_q

if TYPE_CHECKING:
    from hope_country_report.apps.core.models import User
    from hope_country_report.apps.power_query.models import ReportConfiguration

# Permissions that let a user see a report or its generated documents in the
# office web UI.  Object-level permissions are resolved per country office by
# ``PowerQueryBackend``.
REPORT_ACCESS_PERMISSIONS = (
    ("power_query", "view_reportconfiguration"),
    ("power_query", "view_reportdocument"),
)


def users_with_report_access(report: "ReportConfiguration") -> "QuerySet[User]":
    """Active users allowed to see ``report`` through a tenant role.

    A user qualifies when they have a non-expired ``UserRole`` in the report's
    country office and the role's group grants one of the report view
    permissions.  Superusers are not included implicitly: notifications must
    be addressed to people who opted into an office role.
    """
    if report.country_office_id is None:
        return get_user_model().objects.none()

    permissions = Q()
    for app_label, codename in REPORT_ACCESS_PERMISSIONS:
        permissions |= Q(
            roles__group__permissions__content_type__app_label=app_label,
            roles__group__permissions__codename=codename,
        )

    return (
        get_user_model()
        .objects.filter(is_active=True)
        .filter(permissions)
        .filter(roles__country_office_id=report.country_office_id)
        .filter(active_role_q("roles__"))
        .distinct()
    )


def report_recipients(report: "ReportConfiguration") -> "QuerySet[User]":
    """Resolve the users that should be notified about ``report``.

    ``ReportConfiguration.notify_to`` is the explicit recipient list and, when
    populated, takes precedence.  Reports without an explicit list fall back to
    every active user who can access the report through their office role.

    ``limit_access_to`` is always honoured: users outside that list cannot open
    the generated documents, so notifying them would only send a dead link.
    """
    limit_ids = list(report.limit_access_to.values_list("pk", flat=True))
    if report.notify_to.exists():
        users = report.notify_to.filter(is_active=True)
    else:
        users = users_with_report_access(report)
    if limit_ids:
        users = users.filter(pk__in=limit_ids)
    return users.distinct()


def recipient_emails(report: "ReportConfiguration") -> list[str]:
    """Return the deduplicated, sorted e-mail addresses of the recipients."""
    emails = report_recipients(report).values_list("email", flat=True)
    return sorted({email for email in emails if email})
