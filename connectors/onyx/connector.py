from typing import Any


class OnyxConnector:
    """Connector implementation for onyx."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "onyx", "payload": payload}
