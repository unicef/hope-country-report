import datetime as dt

import pytest
from django.utils import timezone

from hope_country_report.apps.bitcaster.adapters import user_adapter
from testutils.factories import CountryOfficeFactory, GroupFactory, UserFactory, UserRoleFactory

pytestmark = pytest.mark.django_db


def test_adapter_without_roles():
    user = UserFactory()

    assert user_adapter(user) == {
        "custom_fields": {"country_office": None, "country_offices": [], "groups": []},
        "distribution_list": None,
    }


def test_adapter_returns_active_office_and_group():
    office = CountryOfficeFactory(name="Ukraine")
    group = GroupFactory(name="HCR Reporters")
    user = UserFactory()
    UserRoleFactory(user=user, country_office=office, group=group)

    assert user_adapter(user) == {
        "custom_fields": {
            "country_office": "ukraine",
            "country_offices": ["ukraine"],
            "groups": ["HCR Reporters"],
        },
        "distribution_list": None,
    }


def test_adapter_combines_multiple_offices_and_groups():
    ukraine = CountryOfficeFactory(name="Ukraine")
    afghanistan = CountryOfficeFactory(name="Afghanistan")
    reporters = GroupFactory(name="Reporters")
    managers = GroupFactory(name="Managers")
    user = UserFactory()
    UserRoleFactory(user=user, country_office=ukraine, group=reporters)
    UserRoleFactory(user=user, country_office=afghanistan, group=managers)

    data = user_adapter(user)

    assert data["custom_fields"]["country_office"] is None
    assert data["custom_fields"]["country_offices"] == ["afghanistan", "ukraine"]
    assert data["custom_fields"]["groups"] == ["Managers", "Reporters"]
    assert data["distribution_list"] is None


def test_adapter_ignores_expired_roles():
    office = CountryOfficeFactory(name="Ukraine")
    user = UserFactory()
    UserRoleFactory(
        user=user,
        country_office=office,
        expires=timezone.localdate() - dt.timedelta(days=1),
    )

    assert user_adapter(user)["custom_fields"]["country_offices"] == []


def test_adapter_keeps_role_expiring_in_the_future():
    office = CountryOfficeFactory(name="Ukraine")
    user = UserFactory()
    UserRoleFactory(user=user, country_office=office, expires=timezone.localdate() + dt.timedelta(days=1))

    assert user_adapter(user)["custom_fields"]["country_offices"] == ["ukraine"]
