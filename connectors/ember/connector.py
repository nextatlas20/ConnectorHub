from typing import Any


class EmberConnector:
    """Connector implementation for ember."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "ember", "payload": payload}
