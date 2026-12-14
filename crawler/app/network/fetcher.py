import asyncio
from playwright.async_api import async_playwright


class Fetcher:
    @staticmethod
    async def fetch_url(
        browser, url: str, 
        wait_until: str = "domcontentloaded",
    ):
        page = await browser.new_page()

        await page.goto(url, wait_until=wait_until)

        html = await page.content()

        await page.close()

        return html

    @staticmethod
    async def fetch_urls(urls: list[str]) -> list[str]:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)

            tasks = []

            for url in urls:
                task = Fetcher.fetch_url(browser, url)
                tasks.append(task)

            results = await asyncio.gather(*tasks)

            await browser.close()

            return results