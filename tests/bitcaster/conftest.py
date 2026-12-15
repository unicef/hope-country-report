import pytest
from hope_bitcaster.client import HopeBitcasterClient

from hope_country_report.apps.bitcaster.client import _state
from testutils.bitcaster import RecordingClient


@pytest.fixture(autouse=True)
def reset_bitcaster_clients():
    HopeBitcasterClient.reset()
    _state["client"] = None
    RecordingClient.reset()
    yield
    HopeBitcasterClient.reset()
    _state["client"] = None
    RecordingClient.reset()


@pytest.fixture
def hcr_bitcaster(settings):
    settings.BITCASTER_ENABLED = True
    settings.BITCASTER_BAE = "https://testkey@bitcaster.test/api/o/test/"
    settings.BITCASTER_ORGANIZATION_SLUG = "test"
    settings.BITCASTER_PROJECT_SLUG = "hope"
    settings.BITCASTER_APPLICATION_SLUG = "country-report"
    settings.BITCASTER_CLIENT_CLASS = "testutils.bitcaster.RecordingClient"
    settings.BITCASTER_USER_ADAPTER = "hope_country_report.apps.bitcaster.adapters.user_adapter"
    return RecordingClient
