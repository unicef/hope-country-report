from unittest.mock import patch

from hope_country_report.apps.bitcaster.sdk import HCRBitcasterClient


def _client() -> HCRBitcasterClient:
    return object.__new__(HCRBitcasterClient)


def test_register_user_assigns_addresses_to_preferred_channel():
    captured = {}

    def fake_register(self, **kwargs):
        captured.update(kwargs)

    with patch("bitcaster_sdk.async_client.AsyncClient.register_user", fake_register):
        _client().register_user(
            project="hope",
            application="country-report",
            username="alice",
            email="alice@example.com",
            addresses=[{"value": "alice@example.com"}],
        )

    assert captured["addresses"] == [{"value": "alice@example.com", "assign_to_preferred_channel": True}]


def test_register_user_preserves_explicit_assignment_flag():
    captured = {}

    def fake_register(self, **kwargs):
        captured.update(kwargs)

    with patch("bitcaster_sdk.async_client.AsyncClient.register_user", fake_register):
        _client().register_user(
            project="hope",
            application="country-report",
            username="alice",
            addresses=[{"value": "alice@example.com", "assign_to_preferred_channel": False}],
        )

    assert captured["addresses"] == [{"value": "alice@example.com", "assign_to_preferred_channel": False}]


def test_register_user_without_addresses():
    captured = {}

    def fake_register(self, **kwargs):
        captured.update(kwargs)

    with patch("bitcaster_sdk.async_client.AsyncClient.register_user", fake_register):
        _client().register_user(project="hope", application="country-report", username="alice")

    assert captured["addresses"] == []
