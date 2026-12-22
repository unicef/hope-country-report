import threading
from typing import TYPE_CHECKING, Any

from django.db.models.signals import post_delete, post_save, pre_delete
from django.dispatch import receiver
from hope_bitcaster import sync_user

from hope_country_report.apps.bitcaster.client import trigger_event
from hope_country_report.apps.bitcaster.recipients import recipient_emails
from hope_country_report.apps.core.models import User, UserRole
from hope_country_report.signals import report_completed, report_failed

if TYPE_CHECKING:  # pragma: no cover
    from hope_country_report.apps.power_query.models import ReportConfiguration

# Users currently being deleted in this thread.  The collector sends
# ``post_delete`` for related roles before it deletes (and signals) the user,
# so a naive ``sync_user`` on role deletion would re-register a user that is
# about to disappear.
_deleting = threading.local()


def _deleting_user_ids() -> set[int]:
    if not hasattr(_deleting, "ids"):
        _deleting.ids = set()
    return _deleting.ids


def _trigger(event_name: str, payload: dict[str, Any], emails: list[str]) -> None:
    """Trigger an event targeting only the resolved recipients.

    ``limit_to`` is an intersection filter in Bitcaster, so it never widens the
    audience configured on the notification.  It is omitted when no recipient
    was resolved, leaving the notification's own audience untouched.
    """
    if emails:
        trigger_event(event_name, payload, options={"limit_to": emails})
    else:
        trigger_event(event_name, payload)


@receiver(pre_delete, sender=User)
def mark_user_deleting(sender: type, instance: User, **kwargs: Any) -> None:
    _deleting_user_ids().add(instance.pk)


@receiver(post_delete, sender=User)
def unmark_user_deleting(sender: type, instance: User, **kwargs: Any) -> None:
    _deleting_user_ids().discard(instance.pk)


@receiver(post_save, sender=UserRole)
def handle_user_role_saved(sender: type, instance: UserRole, **kwargs: Any) -> None:
    """Refresh the Bitcaster membership when a role or office changes."""
    # A role save proves the user still exists: drop any stale deletion marker
    # left behind by an aborted deletion.
    _deleting_user_ids().discard(instance.user_id)
    sync_user(instance.user_id)


@receiver(post_delete, sender=UserRole)
def handle_user_role_deleted(sender: type, instance: UserRole, **kwargs: Any) -> None:
    if instance.user_id in _deleting_user_ids():
        return
    sync_user(instance.user_id)


@receiver(report_completed)
def handle_report_completed(sender: type, instance: "ReportConfiguration", **kwargs: Any) -> None:
    emails = recipient_emails(instance)
    _trigger(
        "report_completed",
        {
            "pk": instance.pk,
            "title": instance.title,
            "country_office": instance.country_office.slug if instance.country_office else None,
            "notify_to": emails,
        },
        emails,
    )


@receiver(report_failed)
def handle_report_failed(sender: type, instance: "ReportConfiguration", **kwargs: Any) -> None:
    owner_email = instance.owner.email if instance.owner_id and instance.owner.email else None
    emails = [owner_email] if owner_email else []
    _trigger(
        "report_failed",
        {
            "pk": instance.pk,
            "title": instance.title,
            "country_office": instance.country_office.slug if instance.country_office else None,
            "error_message": instance.error_message,
            "notify_to": emails,
        },
        emails,
    )
