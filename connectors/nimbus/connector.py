from typing import Any


class NimbusConnector:
    """Connector implementation for nimbus."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "nimbus", "payload": payload}
