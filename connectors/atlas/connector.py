from typing import Any


class AtlasConnector:
    """Connector implementation for atlas."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "atlas", "payload": payload}
