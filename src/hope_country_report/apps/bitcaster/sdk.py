from typing import Any

from bitcaster_sdk.async_client import AsyncClient


class HCRBitcasterClient(AsyncClient):
    """SDK client that makes registered addresses deliverable.

    ``hope_bitcaster`` registers users with ``addresses=[{"value": email}]``
    but does not set ``assign_to_preferred_channel``.  Bitcaster only creates
    channel assignments for addresses that explicitly request it, and a user
    without an active assignment can never receive a notification.  Default
    the flag to ``True`` for every address while preserving explicit values.
    """

    def register_user(
        self,
        project: str,
        application: str,
        username: str,
        first_name: str = "",
        last_name: str = "",
        email: str = "",
        custom_fields: dict[str, Any] | None = None,
        active: bool = True,
        addresses: list[dict[str, Any]] | None = None,
        distribution_list: str | None = None,
    ) -> Any:
        normalised = [
            {**address, "assign_to_preferred_channel": address.get("assign_to_preferred_channel", True)}
            for address in addresses or []
        ]
        return super().register_user(
            project=project,
            application=application,
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            custom_fields=custom_fields,
            active=active,
            addresses=normalised,
            distribution_list=distribution_list,
        )
