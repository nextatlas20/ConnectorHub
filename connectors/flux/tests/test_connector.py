from connectors.flux.connector import FluxConnector


def test_fetch_returns_payload():
    assert FluxConnector().fetch({"a": 1})["payload"] == {"a": 1}
