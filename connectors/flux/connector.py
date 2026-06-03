from typing import Any


class FluxConnector:
    """Connector implementation for flux."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "flux", "payload": payload}
