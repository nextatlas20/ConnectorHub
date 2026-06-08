from connectors.atlas.connector import AtlasConnector


def test_fetch_returns_payload():
    assert AtlasConnector().fetch({"a": 1})["payload"] == {"a": 1}
