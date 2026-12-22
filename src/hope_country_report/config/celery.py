import os
from collections.abc import Mapping
from typing import Any

import sentry_sdk
from celery import Celery, signals
from celery.app import utils as celery_utils
from django.conf import settings

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hope_country_report.config.settings")


def _safe_filter_hidden_settings(conf: Mapping[str, Any]) -> dict[str, Any]:
    """Censor Celery settings without failing on non-Kombu streaming broker URLs.

    Celery's filter_hidden_settings tries to build a kombu.Connection for every
    ``broker_url`` key, including nested settings such as
    ``STREAMING["BROKER_URL"]``.  That setting uses ``console://`` when streaming
    is disabled and ``rabbit://`` for django-streaming's RabbitMQ backend; kombu
    supports neither and raises KeyError when the worker ``conf`` control command
    inspects settings.  Fall back to Celery's URL sanitizer so credentials are
    still masked without breaking the command.
    """

    def maybe_censor(key: Any, value: Any, mask: str = "*" * 8) -> Any:
        if isinstance(value, Mapping):
            return _safe_filter_hidden_settings(value)
        if isinstance(key, str):
            if celery_utils.HIDDEN_SETTINGS.search(key):
                return mask
            key_lower = key.lower()
            if key_lower in ("broker_url", "broker_read_url", "broker_write_url") or key_lower.endswith("_broker_url"):
                from kombu import Connection  # noqa: PLC0415

                try:
                    return Connection(value).as_uri(mask=mask)
                except Exception:  # noqa: BLE001
                    if isinstance(value, str):
                        return celery_utils.sanitize_url(value, mask=mask)
                    return mask
            if "backend" in key_lower:
                return celery_utils.sanitize_url(value, mask=mask)

        return value

    return {k: maybe_censor(k, v) for k, v in conf.items()}


# Settings.table() resolves filter_hidden_settings from celery.app.utils at call
# time, so replacing the module attribute applies to workers and Flower alike.
celery_utils.filter_hidden_settings = _safe_filter_hidden_settings

app = Celery("hcr")

app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks(lambda: settings.INSTALLED_APPS, related_name="celery_tasks")


@signals.celeryd_init.connect
def init_sentry(**_kwargs: Any) -> None:
    sentry_sdk.set_tag("celery", True)
