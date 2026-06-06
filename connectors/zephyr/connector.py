from typing import Any


class ZephyrConnector:
    """Connector implementation for zephyr."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "zephyr", "payload": payload}
