from connectors.nimbus.connector import NimbusConnector


def test_fetch_returns_payload():
    assert NimbusConnector().fetch({"a": 1})["payload"] == {"a": 1}
