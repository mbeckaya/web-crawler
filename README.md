# Web Crawler

A full-stack web crawling application for automated website navigation, data extraction, and crawl management, built with Python, FastAPI, and Vue.js.

**Status: 🛠️ In Progress**

## Roadmap

- [X] **test-website** – Build a test website using Flask and Jinja2 to provide sample pages and content for crawler testing.
- [ ] **web** – Develop the Vue.js frontend with an interactive user interface for configuring and monitoring crawl operations.
- [ ] **api** – Implement a FastAPI REST API to handle HTTP communication between the frontend and crawler.
- [ ] **app** – Develop the Python crawler responsible for website crawling, page retrieval, and data extraction.
- [ ] **docker** – Containerize each component individually and configure the multi-container environment using Docker Compose.

## Architecture

```text
web-crawler/
├── app/                         # Python Crawler
│   ├── src/                     # Crawler source code
│   ├── tests/                   # Crawler tests (Pytest)
│   ├── requirements.txt         # Python dependencies
│   └── Dockerfile
│
├── api/                         # FastAPI REST API
│   ├── src/                     # API endpoints and application logic
│   ├── tests/                   # API tests (Pytest)
│   ├── requirements.txt         # Python dependencies
│   └── Dockerfile
│
├── web/                         # Vue.js Frontend
│   ├── src/                     # Vue components and application code
│   ├── public/                  # Static assets
│   ├── package.json             # Node.js dependencies
│   ├── package-lock.json
│   └── Dockerfile
│
└── test-website/                # Flask + Jinja2 Test Website
    ├── src/                     # Flask application and templates
    ├── requirements.txt         # Python dependencies
    └── Dockerfile
```
