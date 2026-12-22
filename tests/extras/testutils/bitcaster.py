from concurrent.futures import Future
from typing import Any

from django.contrib.auth.base_user import AbstractBaseUser


def _completed(result: Any) -> Future[Any]:
    future: Future[Any] = Future()
    future.set_result(result)
    return future


def _failed(error: Exception) -> Future[Any]:
    future: Future[Any] = Future()
    future.set_exception(error)
    return future


class RecordingClient:
    """In-memory stand-in for the Bitcaster SDK client.

    Both ``hope_bitcaster`` (user sync) and ``hope_country_report`` (report
    events) instantiate this class through ``BITCASTER_CLIENT_CLASS``.  Calls
    are recorded on the class so tests do not need to know which wrapper
    created which SDK instance.
    """

    instances: list["RecordingClient"] = []
    events: list[dict[str, Any]] = []
    registered: list[dict[str, Any]] = []
    unregistered: list[dict[str, Any]] = []
    event_error: Exception | None = None
    registration_error: Exception | None = None

    def __init__(
        self,
        bae: str | None = None,
        project: str | None = None,
        application: str | None = None,
        **kwargs: Any,
    ) -> None:
        self.bae = bae
        self.project = project
        self.application = application
        type(self).instances.append(self)

    @classmethod
    def reset(cls) -> None:
        cls.instances = []
        cls.events = []
        cls.registered = []
        cls.unregistered = []
        cls.event_error = None
        cls.registration_error = None

    @classmethod
    def last_event(cls) -> dict[str, Any]:
        return cls.events[-1]

    @classmethod
    def last_registration(cls) -> dict[str, Any]:
        return cls.registered[-1]

    def set_domain(self, project: str, application: str) -> None:
        self.project = project
        self.application = application

    def trigger_event(
        self,
        event: str,
        context: dict[str, Any] | None = None,
        options: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> Future[Any]:
        type(self).events.append(
            {
                "event": event,
                "context": context or {},
                "options": options or {},
                "project": self.project,
                "application": self.application,
            }
        )
        if type(self).event_error:
            return _failed(type(self).event_error)
        return _completed({"occurrence": len(type(self).events)})

    def register_user(self, **kwargs: Any) -> Future[Any]:
        type(self).registered.append(kwargs)
        if type(self).registration_error:
            return _failed(type(self).registration_error)
        return _completed({"created": True, "user": {"username": kwargs.get("username")}})

    def unregister_user(self, **kwargs: Any) -> Future[Any]:
        type(self).unregistered.append(kwargs)
        return _completed({"deleted": 1})


def failing_user_adapter(user: AbstractBaseUser) -> dict[str, Any]:
    raise RuntimeError("adapter exploded")
