import datetime as dt

import pytest
from django.contrib.auth.models import Permission, Group
from django.utils import timezone

from hope_country_report.apps.bitcaster.recipients import (
    recipient_emails,
    report_recipients,
    users_with_report_access,
)
from testutils.factories import (
    CountryOfficeFactory,
    GroupFactory,
    ReportConfigurationFactory,
    UserFactory,
    UserRoleFactory,
)

pytestmark = pytest.mark.django_db


def _group_with(*codenames: str) -> Group:
    group = GroupFactory()
    group.permissions.set(Permission.objects.filter(content_type__app_label="power_query", codename__in=codenames))
    return group


def test_users_with_report_access_requires_role_and_permission():
    ukraine = CountryOfficeFactory(name="Ukraine")
    afghanistan = CountryOfficeFactory(name="Afghanistan")
    report = ReportConfigurationFactory(country_office=ukraine)

    config_group = _group_with("view_reportconfiguration")
    document_group = _group_with("view_reportdocument")
    no_permissions = GroupFactory()

    can_view_config = UserFactory()
    UserRoleFactory(user=can_view_config, country_office=ukraine, group=config_group)
    can_view_documents = UserFactory()
    UserRoleFactory(user=can_view_documents, country_office=ukraine, group=document_group)

    role_without_permission = UserFactory()
    UserRoleFactory(user=role_without_permission, country_office=ukraine, group=no_permissions)
    other_office = UserFactory()
    UserRoleFactory(user=other_office, country_office=afghanistan, group=config_group)
    expired = UserFactory()
    UserRoleFactory(
        user=expired,
        country_office=ukraine,
        group=config_group,
        expires=timezone.localdate() - dt.timedelta(days=1),
    )
    inactive = UserFactory(is_active=False)
    UserRoleFactory(user=inactive, country_office=ukraine, group=config_group)

    assert set(users_with_report_access(report)) == {can_view_config, can_view_documents}


def test_report_without_country_office_has_no_derived_recipients():
    report = ReportConfigurationFactory()
    report.country_office = None
    report.save(update_fields=["country_office"])

    assert not users_with_report_access(report).exists()
    assert not report_recipients(report).exists()


def test_notify_to_takes_precedence_over_derived_recipients():
    office = CountryOfficeFactory(name="Ukraine")
    report = ReportConfigurationFactory(country_office=office)
    role_user = UserFactory()
    UserRoleFactory(user=role_user, country_office=office, group=_group_with("view_reportconfiguration"))
    explicit = UserFactory()

    report.notify_to.set([explicit])

    assert set(report_recipients(report)) == {explicit}


def test_notify_to_ignores_inactive_users():
    report = ReportConfigurationFactory()
    inactive = UserFactory(is_active=False)
    report.notify_to.set([inactive])

    assert not report_recipients(report).exists()


def test_limit_access_to_filters_derived_recipients():
    office = CountryOfficeFactory(name="Ukraine")
    report = ReportConfigurationFactory(country_office=office)
    group = _group_with("view_reportconfiguration")
    allowed = UserFactory()
    UserRoleFactory(user=allowed, country_office=office, group=group)
    denied = UserFactory()
    UserRoleFactory(user=denied, country_office=office, group=group)

    report.limit_access_to.set([allowed])

    assert set(report_recipients(report)) == {allowed}


def test_limit_access_to_filters_explicit_recipients():
    report = ReportConfigurationFactory()
    allowed = UserFactory()
    denied = UserFactory()
    report.notify_to.set([allowed, denied])
    report.limit_access_to.set([allowed])

    assert set(report_recipients(report)) == {allowed}


def test_recipient_emails_deduplicates_and_sorts():
    office = CountryOfficeFactory(name="Ukraine")
    report = ReportConfigurationFactory(country_office=office)
    group = _group_with("view_reportconfiguration")
    first = UserFactory(email="zoe@example.com")
    second = UserFactory(email="amy@example.com")
    duplicate = UserFactory(email="amy@example.com")
    for user in (first, second, duplicate):
        UserRoleFactory(user=user, country_office=office, group=group)

    assert recipient_emails(report) == ["amy@example.com", "zoe@example.com"]
