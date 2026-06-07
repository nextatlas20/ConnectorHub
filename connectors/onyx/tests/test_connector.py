from connectors.onyx.connector import OnyxConnector


def test_fetch_returns_payload():
    assert OnyxConnector().fetch({"a": 1})["payload"] == {"a": 1}
