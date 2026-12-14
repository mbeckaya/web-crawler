# Web Crawler

A Python-based web crawler project that combines a command-line crawler with a small Flask demo website.

The crawler reads an interactive website configuration, respects `robots.txt` rules, extracts structured page data with BeautifulSoup, applies configured crawl delays, and saves the results as timestamped JSON files. The Flask application provides a local website that can be used to demonstrate and test the crawler.

## Features

- **Interactive CLI:** Use a default local configuration or enter a custom domain and a list of paths.
- **Domain Validation:** Normalizes hostnames and accepts HTTP and HTTPS URLs.
- **robots.txt Support:** Fetches and parses `Allow`, `Disallow`, and `Crawl-delay` rules.
- **Crawl Delay:** Waits between requests when a crawl delay is configured.
- **URL Frontiers:** Queues URLs and prevents duplicate URLs within a crawl.
- **HTML Parsing:** Extracts title, meta description, first H1, language, links, and images.
- **JSON Export:** Writes one timestamped result file per scanned domain.
- **Demo Website:** Includes a local Flask website with Home, About, and `robots.txt` pages.
- **Automated Tests:** Covers URL frontier behavior, robots parsing, HTML parsing, CLI configuration, and JSON output.

## Example Output

The crawler prints its progress and saves a result file under `crawler/output/`:

```text
============================================================
                        Web Crawler
                Select a website configuration
============================================================
[INFO] 1. Use default
[INFO] 2. Enter a custom domain and paths
[INFO] Your choice [1]: 1
[SUCCESS] Using default configuration.
------------------------------------------------------------
[INFO] Crawling domain: http://127.0.0.1:5000
[SUCCESS] robots.txt loaded: {'allow': ['/'], 'disallow': ['/admin'], 'delay': 5}
[INFO] Crawl-delay for http://127.0.0.1:5000: 5 seconds
[INFO] Waiting 5.0 seconds for crawl-delay
[SUCCESS] Page crawled: http://127.0.0.1:5000/
[SUCCESS] Page crawled: http://127.0.0.1:5000/about
[WARNING] Page http://127.0.0.1:5000/contact: HTTP 404
[SUCCESS] Crawl completed: 3 page(s)
[SUCCESS] Results saved to crawler/output/crawl_results_<timestamp>.json
```

Each JSON file contains the normalized origin and the results for each configured path:

```json
{
  "domain": "http://127.0.0.1:5000",
  "pages": {
    "/": {
      "title": "Northstar Digital | Home",
      "description": "Northstar Digital helps thoughtful teams build clear, useful digital experiences.",
      "headline": "Digital work with a clear direction",
      "language": "en",
      "links": [
        "http://127.0.0.1:5000/",
        "http://127.0.0.1:5000/about"
      ],
      "images": []
    }
  }
}
```

If a page is blocked or a response is not successful, the result can contain `status`, `status_code`, or `error` information instead.

## Installation

**Requirements:** Python 3.10 or higher.

Clone the repository:

```bash
git clone <repository-url>
cd web-crawler
```

Create and activate a virtual environment:

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the crawler dependencies:

```bash
python -m pip install -r crawler/requirements.txt
```

Install the demo website dependencies only when running the Flask application:

```bash
python -m pip install -r target/requirements.txt
```

## Usage

### Start the Demo Website

From the project root, run:

```powershell
python target/app/main.py
```

The demo site is available at `http://127.0.0.1:5000`.

It provides:

| Route | Description |
|---|---|
| `/` | Home page |
| `/about` | About page |
| `/robots.txt` | Crawling rules |

### Run the Crawler

Start the crawler from the project root:

```powershell
python -m crawler.app.main
```

The application then asks you to choose:

1. **Default Configuration:** Uses `http://127.0.0.1:5000` with `/`, `/about`, and `/contact`.
2. **Custom Configuration:** Uses a validated HTTP/HTTPS domain and one or more paths.

For the default local example, start the Flask demo first. The default `/contact` path is not implemented by the demo website, so a successful run will record it with HTTP status `404`.

For a custom crawl, paths can be separated by commas or whitespace:

```text
Paths, separated by commas or spaces (for example, / /about /contact): / /docs /pricing
```

Custom domain input may use either a hostname or a complete URL:

```text
localhost:5000
https://example.com
```

The crawler saves all results to `crawler/output/crawl_results_<YYYYMMDD>_<HHMMSS>_<microseconds>.json`.

## How It Works

The crawler separates responsibilities into dedicated modules:

- **CLI and Orchestration:** `crawler/app/main.py` validates configuration, requests `robots.txt`, queues paths, makes HTTP requests, and saves JSON results.
- **URL Frontier:** `crawler/app/frontier/url_frontier.py` uses a FIFO queue and tracks seen URLs to avoid duplicates.
- **robots.txt Parser:** `crawler/app/parser/robots_parser.py` extracts allow/disallow rules and crawl delay.
- **HTML Parser:** `crawler/app/parser/html_parser.py` uses BeautifulSoup to extract page metadata and resolve relative links and image sources.
- **Page Model:** `crawler/app/parser/models/page_data.py` provides the `PageData` data model.
- **Browser Fetcher:** `crawler/app/network/fetcher.py` contains Playwright-based asynchronous browser helpers, although the current CLI uses `httpx` directly.

The current CLI processes only the paths supplied in the configuration. It does not recursively follow every link found in a page.

### robots.txt Behavior

The parser evaluates URL paths against the longest matching allow and disallow rule:

- A longer allow rule wins over a shorter disallow rule.
- A longer disallow rule wins over a shorter allow rule.
- A crawl delay is printed and applied as a wait between page requests.
- If `robots.txt` cannot be reached, the crawler saves errors for the configured paths.
- If `robots.txt` is missing or returns another status, crawling continues.

Robots parsing is intentionally lightweight and does not implement every directive or user-agent group defined in the standard.

### Export Format

Each JSON document includes:

| Field | Description |
|---|---|
| `domain` | Normalized crawl origin |
| `pages` | Results keyed by the configured path |
| `title` | Page title |
| `description` | Meta description |
| `headline` | Text of the first H1 element |
| `language` | HTML `lang` attribute, or `en` as fallback |
| `links` | Absolute URLs found in `<a href="...">` elements |
| `images` | Absolute URLs found in `<img src="...">` elements |

## Project Structure

```text
web-crawler/
├── .gitignore
├── LICENSE
├── README.md
├── crawler/
│   ├── main.py
│   ├── requirements.txt
│   ├── app/
│   │   ├── frontier/
│   │   │   └── url_frontier.py
│   │   ├── network/
│   │   │   └── fetcher.py
│   │   └── parser/
│   │       ├── html_parser.py
│   │       ├── robots_parser.py
│   │       └── models/
│   │           └── page_data.py
│   ├── output/
│   └── tests/
│       ├── test_cli_config.py
│       ├── test_html_parser.py
│       ├── test_robots_parser.py
│       └── test_url_frontier.py
└── target/
    ├── requirements.txt
    └── src/
        ├── app.py
        ├── static/
        │   └── robots.txt
        └── templates/
            ├── base.html
            ├── index.html
            └── about.html
```

`crawler/output/` is generated at runtime and excluded from version control.

## Running Tests

Run the complete crawler test suite from the project root:

```powershell
python -m pytest crawler/tests
```

The tests cover:

- Valid, invalid, duplicate, and empty URL frontier entries
- Robots `Allow`, `Disallow`, and `Crawl-delay` parsing
- HTML title, description, headline, language, links, and images
- Domain normalization and path normalization
- Timestamped JSON result creation

## Technologies

- **Python 3.10+**
- **httpx** – HTTP requests for the CLI crawler
- **BeautifulSoup 4** – HTML parsing
- **Flask** – Local demo website
- **Playwright** – Optional browser-based fetching support
- **pytest** – Automated testing
