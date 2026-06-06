from connectors.zephyr.connector import ZephyrConnector


def test_fetch_returns_payload():
    assert ZephyrConnector().fetch({"a": 1})["payload"] == {"a": 1}
