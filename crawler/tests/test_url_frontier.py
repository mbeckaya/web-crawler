import pytest

from crawler.app.frontier.url_frontier import UrlFrontier


TEST_URL = "http://127.0.0.1:5000"

@pytest.fixture
def url_frontier() -> UrlFrontier:
    return UrlFrontier()

def test_add_valid_url_returns_true(url_frontier):
    assert url_frontier.add(TEST_URL) is True
    assert TEST_URL == url_frontier.get()

def test_add_duplicate_url_returns_false(url_frontier):
    assert url_frontier.add(TEST_URL) is True
    assert url_frontier.add(TEST_URL) is False

    assert TEST_URL == url_frontier.get()
    assert None == url_frontier.get()

def test_add_invalid_url_returns_false(url_frontier):
    assert url_frontier.add("empty") is False


