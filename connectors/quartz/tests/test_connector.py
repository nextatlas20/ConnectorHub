from connectors.quartz.connector import QuartzConnector


def test_fetch_returns_payload():
    assert QuartzConnector().fetch({"a": 1})["payload"] == {"a": 1}
