from src.processing.deduplicator import Deduplicator


def test_duplicate():

    d = Deduplicator()

    assert d.is_duplicate("hello") is False
    assert d.is_duplicate("hello") is True 