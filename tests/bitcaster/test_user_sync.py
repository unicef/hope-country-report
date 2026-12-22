import datetime as dt
import logging
from io import StringIO
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.contrib import admin
from django.core.management import call_command
from django.test import RequestFactory
from django.utils import timezone
from hope_bitcaster.tasks import sync_user, sync_user_to_bitcaster, unregister_user_from_bitcaster

from hope_country_report.apps.core.admin import UserAdmin
from hope_country_report.apps.core.models import User
from testutils.bitcaster import RecordingClient
from testutils.factories import CountryOfficeFactory, GroupFactory, UserFactory, UserRoleFactory

pytestmark = pytest.mark.django_db


def _request():
    request = RequestFactory().get("/")
    request.user = SimpleNamespace(has_perms=lambda *a, **k: True, has_perm=lambda *a, **k: True)
    return request


def test_upstream_handlers_use_the_configured_user_model(hcr_bitcaster):
    from django.contrib.auth import get_user_model

    user = get_user_model().objects.create_user(username="swapped@example.com", email="swapped@example.com")

    assert RecordingClient.last_registration()["username"] == user.username


def test_user_creation_registers_user(hcr_bitcaster):
    user = UserFactory(email="alice@example.com", first_name="Alice", last_name="Doe")

    call = RecordingClient.last_registration()
    assert call["username"] == user.username
    assert call["email"] == "alice@example.com"
    assert call["first_name"] == "Alice"
    assert call["last_name"] == "Doe"
    assert call["active"] is True
    assert call["addresses"] == [{"value": "alice@example.com", "assign_to_preferred_channel": True}]
    assert call["project"] == "hope"
    assert call["application"] == "country-report"


def test_user_update_registers_user_again(hcr_bitcaster):
    user = UserFactory(first_name="Alice")
    RecordingClient.registered.clear()

    user.first_name = "Alicia"
    user.save()

    assert len(RecordingClient.registered) == 1
    assert RecordingClient.last_registration()["first_name"] == "Alicia"


def test_user_deletion_unregisters_user(hcr_bitcaster):
    user = UserFactory()
    UserRoleFactory(user=user, country_office=CountryOfficeFactory(name="Ukraine"))
    username = user.username
    RecordingClient.registered.clear()

    user.delete()

    assert RecordingClient.unregistered == [{"project": "hope", "application": "country-report", "username": username}]
    assert RecordingClient.registered == [], "cascading role deletion must not re-register a deleted user"


def test_queryset_delete_unregisters_every_user(hcr_bitcaster):
    users = [UserFactory(), UserFactory()]
    usernames = {user.username for user in users}
    RecordingClient.unregistered.clear()

    User.objects.filter(pk__in=[user.pk for user in users]).delete()

    assert {call["username"] for call in RecordingClient.unregistered} == usernames


def test_role_creation_registers_office_metadata(hcr_bitcaster):
    user = UserFactory()
    office = CountryOfficeFactory(name="Ukraine")
    group = GroupFactory(name="Reporters")

    UserRoleFactory(user=user, country_office=office, group=group)

    custom_fields = RecordingClient.last_registration()["custom_fields"]
    assert custom_fields == {
        "country_office": "ukraine",
        "country_offices": ["ukraine"],
        "groups": ["Reporters"],
    }


def test_role_expiry_removes_office_metadata(hcr_bitcaster):
    user = UserFactory()
    office = CountryOfficeFactory(name="Ukraine")
    role = UserRoleFactory(user=user, country_office=office)
    assert RecordingClient.last_registration()["custom_fields"]["country_offices"] == ["ukraine"]

    role.expires = timezone.localdate() - dt.timedelta(days=1)
    role.save()

    assert RecordingClient.last_registration()["custom_fields"]["country_offices"] == []


def test_role_deletion_removes_office_metadata(hcr_bitcaster):
    user = UserFactory()
    role = UserRoleFactory(user=user, country_office=CountryOfficeFactory(name="Ukraine"))

    role.delete()

    assert RecordingClient.last_registration()["custom_fields"]["country_offices"] == []


def test_user_sync_tolerates_adapter_failure(hcr_bitcaster, settings, caplog):
    settings.BITCASTER_USER_ADAPTER = "testutils.bitcaster.failing_user_adapter"

    with caplog.at_level(logging.WARNING, logger="hope_bitcaster.client"):
        user = UserFactory()

    assert RecordingClient.last_registration()["username"] == user.username
    assert RecordingClient.last_registration()["custom_fields"] == {}
    assert "failed; syncing without metadata" in caplog.text


def test_user_sync_without_adapter(hcr_bitcaster, settings):
    settings.BITCASTER_USER_ADAPTER = ""

    UserFactory()

    assert RecordingClient.last_registration()["custom_fields"] == {}


def test_admin_action_is_available_when_enabled(hcr_bitcaster):
    modeladmin = UserAdmin(User, admin.site)
    request = _request()

    actions = modeladmin.get_actions(request)

    assert "sync_to_bitcaster" in actions


def test_admin_action_is_hidden_when_disabled(settings):
    settings.BITCASTER_ENABLED = False
    modeladmin = UserAdmin(User, admin.site)

    actions = modeladmin.get_actions(_request())

    assert "sync_to_bitcaster" not in actions


def test_admin_action_syncs_selected_users(hcr_bitcaster):
    users = [UserFactory(), UserFactory()]
    modeladmin = UserAdmin(User, admin.site)
    request = _request()
    modeladmin.message_user = MagicMock()
    action = modeladmin.get_actions(request)["sync_to_bitcaster"][0]
    RecordingClient.registered.clear()

    action(modeladmin, request, User.objects.filter(pk__in=[user.pk for user in users]))

    assert {call["username"] for call in RecordingClient.registered} == {user.username for user in users}
    modeladmin.message_user.assert_called_once()
    assert "Synced 2 user(s)" in modeladmin.message_user.call_args.args[1]


def test_admin_action_when_disabled_reports_warning(settings):
    settings.BITCASTER_ENABLED = False
    modeladmin = UserAdmin(User, admin.site)
    modeladmin.message_user = MagicMock()
    request = _request()

    from hope_bitcaster.admin import sync_to_bitcaster

    sync_to_bitcaster(modeladmin, request, User.objects.all())

    modeladmin.message_user.assert_called_once()
    assert "not enabled or configured" in modeladmin.message_user.call_args.args[1]


def test_management_command_syncs_all_users(hcr_bitcaster):
    users = [UserFactory(), UserFactory()]
    RecordingClient.registered.clear()
    output = StringIO()

    call_command("sync_bitcaster_users", stdout=output)

    assert {call["username"] for call in RecordingClient.registered} >= {user.username for user in users}
    assert "Synced" in output.getvalue()


def test_management_command_skips_when_disabled(settings):
    settings.BITCASTER_ENABLED = False
    output = StringIO()

    call_command("sync_bitcaster_users", stdout=output)

    assert "not enabled or configured" in output.getvalue()


def test_sync_user_accepts_primary_key(hcr_bitcaster):
    user = UserFactory()
    RecordingClient.registered.clear()

    sync_user(user.pk)

    assert RecordingClient.last_registration()["username"] == user.username


def test_sync_user_ignores_missing_user(hcr_bitcaster):
    sync_user(999_999_999)

    assert RecordingClient.registered == []


def test_sync_user_to_bitcaster_task(hcr_bitcaster):
    user = UserFactory()
    RecordingClient.registered.clear()

    sync_user_to_bitcaster.apply(args=[user.pk]).get()

    assert RecordingClient.last_registration()["username"] == user.username


def test_unregister_user_from_bitcaster_task(hcr_bitcaster):
    user = UserFactory()
    RecordingClient.unregistered.clear()

    unregister_user_from_bitcaster.apply(args=[user.username]).get()

    assert RecordingClient.unregistered == [
        {"project": "hope", "application": "country-report", "username": user.username}
    ]
