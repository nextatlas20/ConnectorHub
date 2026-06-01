from connectors.csv_bridge.connector import CsvBridgeConnector


def test_fetch_returns_payload():
    assert CsvBridgeConnector().fetch({"a": 1})["payload"] == {"a": 1}
