from bs4 import BeautifulSoup
from urllib.parse import urljoin

from crawler.app.parser.models.page_data import PageData


class HtmlParser:
    @staticmethod
    def parse(base_url: str, html: str) -> PageData | bool:
        if not base_url or not html:
            return False

        page_data = PageData()

        soup = BeautifulSoup(html, "html.parser")

        title = soup.find("title")
        page_data.title = title.text.strip() if title else ""

        description = soup.find("meta", attrs={"name": "description"})
        page_data.description = description.get("content", "").strip() if description else ""

        headline = soup.find("h1")
        page_data.headline = headline.text.strip() if headline else ""

        links = [
            urljoin(base_url, a.get("href").strip())
            for a in soup.find_all("a", href=True)
            if a.get("href").strip()
        ]

        page_data.links = links

        images = [
            urljoin(base_url, img.get("src").strip())
            for img in soup.find_all("img", src=True)
            if img.get("src").strip()
        ]

        page_data.images = images

        html_tag = soup.find("html")
        lang = html_tag.get("lang") if html_tag else None
        page_data.language = lang.strip() if lang else "en"

        return page_data