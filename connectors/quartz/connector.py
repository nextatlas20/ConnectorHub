from typing import Any


class QuartzConnector:
    """Connector implementation for quartz."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "quartz", "payload": payload}
