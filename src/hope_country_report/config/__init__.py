from enum import Enum

from smart_env import SmartEnv


def setting(anchor) -> str:
    return f"@see https://docs.djangoproject.com/en/5.0/ref/settings#{anchor}"


def doc_environ(anchor) -> str:
    return f"@see https://django-environ.readthedocs.io/en/latest/types.html#{anchor}"


def doc_celery(anchor) -> str:
    return f"@see https://docs.celeryq.dev/en/stable/userguide/configuration.html#{anchor}"


class Group(Enum):
    DJANGO = 1


NOT_SET = "<- not set ->"
EXPLICIT_SET = ["sqlite://", "https://example.com", NOT_SET]


CONFIG = {
    "ADMIN_EMAIL": (str, "", "Initial user created at first deploy"),
    "ADMIN_PASSWORD": (str, "", "Password for initial user created at first deploy"),
    "ALLOWED_HOSTS": (list, ["127.0.0.1", "localhost"], setting("allowed-hosts")),
    "AUTHENTICATION_BACKENDS": (list, [], setting("authentication-backends")),
    "AZURE_ACCOUNT_KEY": (str, ""),
    "AZURE_ACCOUNT_NAME": (str, ""),
    "AZURE_CLIENT_ID": (str, "", "Azure Client ID"),
    "AZURE_CLIENT_SECRET": (str, ""),
    "AZURE_CONTAINER": (str, ""),
    "AZURE_TENANT_ID": (str, ""),
    "AZURE_TENANT_KEY": (str, ""),
    "BITCASTER_APPLICATION_SLUG": (str, "country-report"),
    "BITCASTER_BAE": (str, ""),
    "BITCASTER_CLIENT_CLASS": (str, "hope_country_report.apps.bitcaster.sdk.HCRBitcasterClient"),
    "BITCASTER_ENABLED": (bool, False),
    "BITCASTER_ORGANIZATION_SLUG": (str, "unicef"),
    "BITCASTER_PROJECT_SLUG": (str, "hope"),
    "BITCASTER_USER_ADAPTER": (str, "hope_country_report.apps.bitcaster.adapters.user_adapter"),
    "CACHE_URL": (str, "redis://localhost:6379/1", "Cache URL"),
    "CATCH_ALL_EMAIL": (str, ""),
    "CELERY_BROKER_URL": (str, "redis://localhost:6379/0", "Broker URL for Celery."),
    "CELERY_BOOST_FLOWER": (str, "/flower", "/flower", False, "https://unicef.github.io/django-celery-boost/"),
    "CELERY_TASK_ALWAYS_EAGER": (bool, False, doc_celery("std-setting-task_always_eager")),
    "CELERY_TASK_EAGER_PROPAGATES": (bool, True, doc_celery("task-eager-propagates")),
    "CELERY_VISIBILITY_TIMEOUT": (int, 1800, doc_celery("broker-transport-options")),
    "CORS_ORIGIN_ALLOW_ALL": (bool, False),
    "CSRF_COOKIE_SECURE": (bool, True, setting("csrf-cookie-secure")),
    "DATABASE_HOPE_URL": (str, "", "", True, "HOPE database connection url (forced to be readonly)"),
    "DATABASE_URL": (str, "", "", True, doc_environ("environ-env-db-url")),
    "DEBUG": (bool, False, setting("debug")),
    "DEFAULT_FROM_EMAIL": (str, NOT_SET, "Default sender email address"),
    "EMAIL_BACKEND": (str, "anymail.backends.mailjet.EmailBackend", "Do not change in prod"),
    "EMAIL_HOST": (str, ""),
    "EMAIL_HOST_PASSWORD": (str, ""),
    "EMAIL_HOST_USER": (str, ""),
    "EMAIL_PORT": (str, ""),
    "EMAIL_USE_SSL": (str, ""),
    "EMAIL_USE_TLS": (str, ""),
    "FILE_STORAGE_DEFAULT": (str, "django.core.files.storage.FileSystemStorage", setting("storages")),
    "FILE_STORAGE_HOPE": (str, "storages.backends.azure_storage.AzureStorage", setting("storages")),
    "FILE_STORAGE_MEDIA": (str, "django.core.files.storage.FileSystemStorage", setting("storages")),
    "FILE_STORAGE_STATIC": (str, "django.contrib.staticfiles.storage.StaticFilesStorage", setting("storages")),
    "GDAL_LIBRARY_PATH": (str, None),
    "GEOS_LIBRARY_PATH": (str, None),
    "HOPE_AZURE_ACCOUNT_KEY": (str, ""),
    "HOPE_AZURE_ACCOUNT_NAME": (str, ""),
    "HOPE_AZURE_AZURE_CONTAINER": (str, ""),
    "HOPE_AZURE_SAS_TOKEN": (str, ""),
    "HOST": (str, "http://localhost:8000"),
    "LOGGING_LEVEL": (str, "CRITICAL"),
    "MAILJET_API_KEY": (str, NOT_SET),
    "MAILJET_SECRET_KEY": (str, NOT_SET),
    "MAILJET_TEMPLATE_REPORT_READY": (str, NOT_SET),
    "MAILJET_TEMPLATE_ZIP_PASSWORD": (str, NOT_SET),
    "MEDIA_AZURE_ACCOUNT_KEY": (str, ""),
    "MEDIA_AZURE_ACCOUNT_NAME": (str, ""),
    "MEDIA_AZURE_AZURE_CONTAINER": (str, ""),
    "MEDIA_AZURE_SAS_TOKEN": (str, ""),
    "MEDIA_ROOT": (str, "/tmp/media/", setting("media-root")),
    "MEDIA_URL": (str, "/media/", setting("media-url")),
    "POWER_QUERY_EXECUTION_MODE": (str, "inline", "Power Query execution mode: inline or runner"),
    "POWER_QUERY_RUNNER": (bool, False, "True only in the dedicated Power Query runner process"),
    "POWER_QUERY_RUNNER_QUEUE": (str, "queue_hcr_power_query", "Celery queue consumed by the Power Query runner"),
    "SECRET_KEY": (str, NOT_SET, setting("secret-key")),
    "SECURE_CONTENT_TYPE_NOSNIFF": (bool, True, setting("secure-content-type-nosniff")),
    "SECURE_HSTS_INCLUDE_SUBDOMAINS": (bool, True, setting("secure-hsts-include-subdomains")),
    "SECURE_HSTS_PRELOAD": (bool, True, setting("secure-hsts-preload")),
    "SECURE_HSTS_SECONDS": (int, 31536000, setting("secure-hsts-seconds")),
    "SECURE_PROXY_SSL_HEADER": (tuple, ("HTTP_X_FORWARDED_PROTO", "https"), setting("secure-proxy-ssl-header")),
    "SECURE_REFERRER_POLICY": (str, "strict-origin-when-cross-origin", setting("secure-referrer-policy")),
    "SECURE_SSL_REDIRECT": (bool, True, setting("secure-ssl-redirect")),
    "SENTRY_DSN": (str, "", "https://develop.sentry.dev/config/"),
    "SENTRY_ENVIRONMENT": (str, NOT_SET, "https://develop.sentry.dev/config/"),
    "SENTRY_URL": (str, "https://monitoring.hope.unicef.org/organizations/hope/issues/?project=2", "Sentry server url"),
    "SESSION_COOKIE_DOMAIN": (str, "unicef.org", setting("std-setting-SESSION_COOKIE_DOMAIN")),
    "SESSION_COOKIE_HTTPONLY": (bool, True, setting("session-cookie-httponly")),
    "SESSION_COOKIE_NAME": (str, "hcr_session", setting("session-cookie-name")),
    "SESSION_COOKIE_SAMESITE": (str, "Lax", setting("session-cookie-samesite")),
    "SESSION_COOKIE_PATH": (str, "/", setting("session-cookie-path")),
    "SESSION_COOKIE_SECURE": (bool, True, setting("session-cookie-secure")),
    "SESSION_COOKIE_AGE": (int, 86400, setting("std-setting-SESSION_COOKIE_AGE")),
    "SESSION_EXPIRE_AT_BROWSER_CLOSE": (
        bool,
        False,
        setting("std-setting-SESSION_EXPIRE_AT_BROWSER_CLOSE"),
    ),
    "SIGNING_BACKEND": (str, "django.core.signing.TimestampSigner", setting("signing-backend")),
    "SOCIAL_AUTH_REDIRECT_IS_HTTPS": (
        bool,
        True,
        "https://python-social-auth.readthedocs.io/en/latest/configuration/settings.html",
    ),
    "SOCIAL_AUTH_REQUIRE_POST": (
        bool,
        True,
        "https://python-social-auth.readthedocs.io/en/latest/configuration/settings.html",
    ),
    "STATIC_ROOT": (str, "/tmp/static/", setting("static-root")),
    "STATIC_URL": (str, "/static/", setting("static-url")),
    "STREAMING_BROKER_URL": (
        str,
        "console://",
        "amqp://guest:guest@localhost:5672//",
        False,
        "Broker URL for Streaming. Must be a RabbitMQ URL (amqp://) or console://.",
    ),
    "TIME_ZONE": (str, "UTC", setting("std-setting-TIME_ZONE")),
    "WP_APPLICATION_SERVER_KEY": (str, ""),
    "WP_CLAIMS": (str, '{"sub": "mailto: hope@unicef.org","aud": "https://android.googleapis.com"}'),
    "WP_PRIVATE_KEY": (str, ""),
}


env = SmartEnv(**CONFIG)  # type: ignore[no-untyped-call]
