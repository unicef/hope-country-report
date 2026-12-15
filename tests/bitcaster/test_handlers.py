import logging
from unittest.mock import patch

import pytest
from django.contrib.auth.models import Permission

from hope_country_report.apps.power_query.celery_tasks import notify_report
from hope_country_report.apps.power_query.models import ReportConfiguration
from hope_country_report.signals import report_completed, report_failed
from testutils.bitcaster import RecordingClient
from testutils.factories import (
    CountryOfficeFactory,
    GroupFactory,
    ReportConfigurationFactory,
    ReportDocumentFactory,
    UserFactory,
    UserRoleFactory,
)

pytestmark = pytest.mark.django_db


@pytest.fixture()
def report():
    return ReportConfigurationFactory.create()


@pytest.fixture()
def failed_report(report):
    report.error_message = "Query timed out"
    return report


def test_handle_report_completed_calls_trigger_event(report):
    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_completed.send(sender=ReportConfiguration, instance=report)

    mock_trigger.assert_called_once_with(
        "report_completed",
        {
            "pk": report.pk,
            "title": report.title,
            "country_office": report.country_office.slug,
            "notify_to": [],
        },
    )


def test_handle_report_failed_calls_trigger_event(failed_report):
    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_failed.send(sender=ReportConfiguration, instance=failed_report)

    mock_trigger.assert_called_once_with(
        "report_failed",
        {
            "pk": failed_report.pk,
            "title": failed_report.title,
            "country_office": failed_report.country_office.slug,
            "error_message": "Query timed out",
            "notify_to": [failed_report.owner.email],
        },
        options={"limit_to": [failed_report.owner.email]},
    )


def test_completed_event_targets_explicit_notify_to(report):
    user = UserFactory(email="notify@example.com")
    report.notify_to.set([user])

    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_completed.send(sender=ReportConfiguration, instance=report)

    mock_trigger.assert_called_once_with(
        "report_completed",
        {
            "pk": report.pk,
            "title": report.title,
            "country_office": report.country_office.slug,
            "notify_to": ["notify@example.com"],
        },
        options={"limit_to": ["notify@example.com"]},
    )


def test_completed_event_derives_recipients_from_office_role():
    office = CountryOfficeFactory(name="Ukraine")
    report = ReportConfigurationFactory(country_office=office)
    group = GroupFactory()
    group.permissions.set(
        Permission.objects.filter(content_type__app_label="power_query", codename="view_reportconfiguration")
    )
    user = UserFactory(email="ukraine@example.com")
    UserRoleFactory(user=user, country_office=office, group=group)

    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_completed.send(sender=ReportConfiguration, instance=report)

    payload = mock_trigger.call_args.args[1]
    assert payload["notify_to"] == ["ukraine@example.com"]
    assert mock_trigger.call_args.kwargs["options"] == {"limit_to": ["ukraine@example.com"]}


def test_completed_event_does_not_leak_across_offices():
    ukraine = CountryOfficeFactory(name="Ukraine")
    afghanistan = CountryOfficeFactory(name="Afghanistan")
    report = ReportConfigurationFactory(country_office=ukraine)
    group = GroupFactory()
    group.permissions.set(
        Permission.objects.filter(content_type__app_label="power_query", codename="view_reportconfiguration")
    )
    ukraine_user = UserFactory(email="ukraine@example.com")
    afghanistan_user = UserFactory(email="afghanistan@example.com")
    UserRoleFactory(user=ukraine_user, country_office=ukraine, group=group)
    UserRoleFactory(user=afghanistan_user, country_office=afghanistan, group=group)

    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_completed.send(sender=ReportConfiguration, instance=report)

    assert mock_trigger.call_args.args[1]["notify_to"] == ["ukraine@example.com"]


def test_completed_event_skips_inactive_explicit_recipients():
    report = ReportConfigurationFactory()
    inactive = UserFactory(email="inactive@example.com", is_active=False)
    report.notify_to.set([inactive])

    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_completed.send(sender=ReportConfiguration, instance=report)

    assert mock_trigger.call_args.args[1]["notify_to"] == []


def test_report_execution_without_notify_does_not_emit_event(hcr_bitcaster):
    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        ReportConfigurationFactory()

    mock_trigger.assert_not_called()


def test_report_execution_with_notify_emits_event(hcr_bitcaster):
    report = ReportConfigurationFactory()
    ReportDocumentFactory(report=report)
    RecordingClient.events.clear()

    report.execute(run_query=False, notify=True)

    assert RecordingClient.last_event()["event"] == "report_completed"


def test_runner_notify_report_task_emits_event(hcr_bitcaster):
    report = ReportConfigurationFactory()
    ReportDocumentFactory(report=report)
    RecordingClient.events.clear()

    with patch("hope_country_report.utils.mail.notify_report_completion"):
        notify_report.apply(args=[report.pk]).get()

    assert RecordingClient.last_event()["event"] == "report_completed"


def test_failed_event_without_owner_email(report):
    report.owner.email = ""
    report.owner.save()
    report.error_message = "boom"

    with patch("hope_country_report.apps.bitcaster.handlers.trigger_event") as mock_trigger:
        report_failed.send(sender=ReportConfiguration, instance=report)

    mock_trigger.assert_called_once_with(
        "report_failed",
        {
            "pk": report.pk,
            "title": report.title,
            "country_office": report.country_office.slug,
            "error_message": "boom",
            "notify_to": [],
        },
    )


def test_event_delivery_failure_is_logged_not_raised(hcr_bitcaster, caplog):
    report = ReportConfigurationFactory()
    report.notify_to.set([UserFactory(email="notify@example.com")])
    RecordingClient.event_error = RuntimeError("delivery failed")

    with caplog.at_level(logging.WARNING, logger="hope_country_report.apps.bitcaster.client"):
        report_completed.send(sender=ReportConfiguration, instance=report)

    assert "Bitcaster event failed" in caplog.text
    assert "report_completed" in caplog.text
    assert "delivery failed" in caplog.text
