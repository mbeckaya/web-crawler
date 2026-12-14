import pytest

from crawler.app.parser.robots_parser import RobotsParser


TEST_CONTENT = """
User-agent: *
Disallow: /admin/
Disallow: /login/
Disallow: /private/
Disallow: /checkout/
Disallow: /cart/

Allow: /
Allow: /products/
Allow: /blog/

Crawl-delay: 5
"""

@pytest.fixture
def robots_parser() -> RobotsParser:
    return RobotsParser()

def test_parse_with_content_returns_parsed_data(robots_parser):
    result = robots_parser.parse(TEST_CONTENT)

    assert "/" in result["allow"]
    assert "/products/" in result["allow"]
    assert "/blog/" in result["allow"]
    assert result["delay"] == 5

def test_parse_with_empty_content_returns_none(robots_parser):
    result = robots_parser.parse(" ")

    assert result is None

def test_parse_with_content_returns_disallow_rule(robots_parser):
    result = robots_parser.parse(TEST_CONTENT)

    assert "/admin/" in result["disallow"]

def test_is_allowed_rejects_disallowed_path(robots_parser):
    rules = robots_parser.parse(TEST_CONTENT)

    assert robots_parser.is_allowed("https://example.com/admin/", rules) is False
    assert robots_parser.is_allowed("https://example.com/products/", rules) is True