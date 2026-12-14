import json
import httpx
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse

from crawler.app.frontier.url_frontier import UrlFrontier
from crawler.app.parser.robots_parser import RobotsParser
from crawler.app.parser.html_parser import HtmlParser


DEFAULT_WEBSITES = {
    "http://127.0.0.1:5000": [
        "/",
        "/about",
        "/contact",
    ],
}


def normalize_domain(domain: str) -> str | None:
    domain = domain.strip().rstrip("/")
    if not domain:
        return None

    if "://" in domain and not domain.startswith(("http://", "https://")):
        return None

    if not domain.startswith(("http://", "https://")):
        domain = f"http://{domain}"

    parsed = urlparse(domain)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return None

    return domain


def parse_paths(raw_paths: str) -> list[str]:
    paths = []
    for raw_path in raw_paths.replace(",", " ").split():
        path = raw_path.strip()
        if not path:
            continue
        if not path.startswith("/"):
            path = f"/{path}"
        if path not in paths:
            paths.append(path)
    return paths


def select_websites() -> dict[str, list[str]]:
    print("=" * 60)
    print("Web Crawler".center(60))
    print("Select a website configuration".center(60))
    print("=" * 60)
    print("[INFO] 1. Use default")
    print("[INFO] 2. Enter a custom domain and paths")

    choice = input("[INFO] Your choice [1]: ").strip()
    if choice in ("", "1"):
        print("[SUCCESS] Using default configuration.")
        return {origin: list(paths) for origin, paths in DEFAULT_WEBSITES.items()}

    if choice != "2":
        print("[WARNING] Invalid choice. Using default configuration.")
        return {origin: list(paths) for origin, paths in DEFAULT_WEBSITES.items()}

    while True:
        domain = normalize_domain(
            input("[INFO] Domain (for example, https://example.com): ")
        )
        if domain:
            break
        print("[ERROR] Invalid domain. Please enter a valid HTTP or HTTPS domain.")

    while True:
        raw_paths = input(
            "[INFO] Paths, separated by commas or spaces "
            "(for example, / /about /contact): "
        )
        paths = parse_paths(raw_paths)
        if paths:
            break
        print("[ERROR] Please enter at least one path.")

    print(f"[SUCCESS] Using custom configuration: {domain} {paths}")
    return {domain: paths}


def save_domain_results(
    origin: str,
    pages: dict[str, dict],
    output_dir: Path,
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    output_path = output_dir / f"crawl_results_{timestamp}.json"

    with output_path.open("w", encoding="utf-8") as output_file:
        json.dump(
            {"domain": origin, "pages": pages},
            output_file,
            ensure_ascii=False,
            indent=2,
        )
        output_file.write("\n")

    return output_path


def main() -> None:
    websites = select_websites()
    output_dir = Path(__file__).resolve().parent.parent / "output"

    for origin, paths in websites.items():
        print("-" * 60)
        print(f"[INFO] Crawling domain: {origin}")
        url_frontier = UrlFrontier()
        results: dict[str, dict] = {}
        url_to_path = {urljoin(origin, path): path for path in paths}
        robots_url = urljoin(origin, "/robots.txt")
        robots_rules = None
        crawl_delay = 0

        try:
            with httpx.Client(timeout=10.0) as client:
                robots_response = client.get(robots_url)
        except httpx.HTTPError as error:
            print(f"[ERROR] Website {origin} is not reachable: {error}")
            results = {
                path: {"error": f"Could not fetch robots.txt: {error}"}
                for path in paths
            }
            output_path = save_domain_results(origin, results, output_dir)
            print(f"[SUCCESS] Results saved to {output_path}")
            continue

        if robots_response.status_code == 200:
            robots_rules = RobotsParser.parse(robots_response.text)
            crawl_delay = robots_rules["delay"] if robots_rules else 0
            print(f"[SUCCESS] robots.txt loaded: {robots_rules}")
            print(f"[INFO] Crawl-delay for {origin}: {crawl_delay} seconds")
        else:
            print(
                "[WARNING] robots.txt not found "
                f"({robots_response.status_code})"
            )

        for path in paths:
            url = urljoin(origin, path)
            if RobotsParser.is_allowed(url, robots_rules):
                url_frontier.add(url)
            else:
                print(f"[WARNING] Page blocked by robots.txt: {url}")
                results[path] = {"status": "blocked_by_robots"}

        last_request_time = None

        while (url := url_frontier.get()) is not None:
            if crawl_delay > 0 and last_request_time is not None:
                elapsed = time.monotonic() - last_request_time
                remaining = crawl_delay - elapsed
                if remaining > 0:
                    print(
                        f"[INFO] Waiting {remaining:.1f} seconds "
                        "for crawl-delay"
                    )
                    time.sleep(remaining)

            try:
                last_request_time = time.monotonic()
                with httpx.Client(timeout=10.0) as client:
                    response = client.get(url)
            except httpx.HTTPError as error:
                print(f"[ERROR] Page not reachable: {url} ({error})")
                results[url_to_path[url]] = {"error": str(error)}
                continue

            if response.status_code != 200:
                print(f"[WARNING] Page {url}: HTTP {response.status_code}")
                results[url_to_path[url]] = {"status_code": response.status_code}
                continue

            page = HtmlParser.parse(url, response.text)
            if page is False:
                print(f"[WARNING] Page {url}: could not be processed")
                results[url_to_path[url]] = {"error": "Could not be processed"}
                continue

            results[url_to_path[url]] = {
                "title": page.title,
                "description": page.description,
                "headline": page.headline,
                "language": page.language,
                "links": page.links,
                "images": page.images,
            }
            print(f"[SUCCESS] Page crawled: {url}")

        output_path = save_domain_results(origin, results, output_dir)
        print(f"[SUCCESS] Crawl completed: {len(results)} page(s)")
        print(f"[SUCCESS] Results saved to {output_path}")

if __name__ == "__main__":
    main()