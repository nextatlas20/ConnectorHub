from typing import Any


class CsvBridgeConnector:
    """Connector implementation for csv-bridge."""

    def fetch(self, payload: dict) -> dict:
        return {"connector": "csv-bridge", "payload": payload}
