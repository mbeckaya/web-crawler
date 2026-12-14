import pytest

from crawler.app.parser.html_parser import HtmlParser

TEST_URL = "https://example.com"

TEST_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Dummy Page Title</title>
  <meta name="description" content="This is a dummy meta description.">

</head>
<body>
  <h1>Dummy Main Heading</h1>

  <p>This is dummy paragraph text number one.</p>
  <p>This is dummy paragraph text number two.</p>

  <nav>
    <ul>
      <li><a href="dummy-page.html">Dummy Relative Link</a></li>
      <li><a href="https://example.com/dummy-1">Dummy External Link 1</a></li>
      <li><a href="https://example.com/dummy-2">Dummy External Link 2</a></li>
    </ul>
  </nav>

  <h2 id="dummy-section">Dummy Section Heading</h2>
  <h3>Dummy Subsection Heading</h3>
  <h4>Dummy Smaller Heading</h4>

  <img src="dummy-image-1.jpg" alt="Dummy Image 1">
  <img src="dummy-image-2.png" alt="Dummy Image 2">
  <img src="dummy-image-3.webp" alt="Dummy Image 3">

</body>
</html>
"""

@pytest.fixture
def html_parser() -> HtmlParser:
  return HtmlParser()

def test_parse_with_content_returns_parsed_html(html_parser):
	result = html_parser.parse(TEST_URL, TEST_HTML)

	assert result.title == "Dummy Page Title"
	assert result.description == "This is a dummy meta description."
	assert result.headline == "Dummy Main Heading"
	assert result.language == "en"
	assert result.links == [
		f"{TEST_URL}/dummy-page.html",
		f"{TEST_URL}/dummy-1",
		f"{TEST_URL}/dummy-2",
	]
	assert result.images == [
		f"{TEST_URL}/dummy-image-1.jpg",
		f"{TEST_URL}/dummy-image-2.png",
		f"{TEST_URL}/dummy-image-3.webp",    
	]

def test_parse_with_content_returns_false(html_parser):
	result = html_parser.parse("", TEST_HTML)

	assert result is False