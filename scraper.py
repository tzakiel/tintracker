"""Pipestud source — tobacco tins from pipestud.com (WooCommerce).

Runs weekly. Writes docs/products.json. Shared logic lives in scrape_core.py.

Reads WooCommerce's public Store API product feed (/wp-json/wc/store/v1/products,
no login needed) through cloudscraper. In Dec 2026 Pipestud's Cloudflare started
challenging the old Playwright browser scraper on every load, while cloudscraper
got straight through to both the feed and the shop pages from GitHub's runners.

Output matches what the old HTML scraper produced, so existing records keep
matching by name:
  - names have HTML entities decoded (&#8217; -> ’)
  - prices are formatted like the shop shows them ("$1,140.00")
  - every listed tin is kept, sold or not (the feed marks most consignment
    tins out of stock, but they're all valid listings)
"""
import html
import os
import time

import cloudscraper

import scrape_core

API_URL = "https://www.pipestud.com/wp-json/wc/store/v1/products"
CATEGORY = "tobacco-tins"
SOURCE = "pipestud.com"
DATA_FILE = os.path.join(os.path.dirname(__file__), "docs", "products.json")

PER_PAGE = 100     # Store API maximum
MAX_PAGES = 30     # hard ceiling — prevents an infinite walk if the site misbehaves
PAGE_DELAY = 2.0   # politeness between requests
RUN_ATTEMPTS = 6        # Cloudflare lets cloudscraper through only some of the time
RUN_RETRY_WAIT = 300     # 5 min between tries, ~25 min total


def _format_price(prices):
    """Store API prices are integers in minor units (cents): "114000" -> "$1,140.00"."""
    raw = (prices or {}).get("price")
    if raw in (None, ""):
        return ""
    try:
        minor = int((prices or {}).get("currency_minor_unit", 2))
        value = int(raw) / (10 ** minor)
    except (TypeError, ValueError):
        return ""
    prefix = (prices or {}).get("currency_prefix") or (prices or {}).get("currency_symbol") or "$"
    return f"{prefix}{value:,.{minor}f}"


def _log_failure(page, resp):
    snippet = " ".join(resp.text.split())[:300]
    print(f"[{SOURCE}] page {page}: unexpected response | status={resp.status_code} | "
          f"type={resp.headers.get('content-type')} | "
          f"cf-mitigated={resp.headers.get('cf-mitigated')}")
    print(f"[{SOURCE}]   body: {snippet!r}")


def fetch():
    """One full attempt. Returns a list of products (empty if blocked)."""
    session = cloudscraper.create_scraper()
    found = []
    seen = set()
    out_of_stock = 0
    total_pages = None

    for page in range(1, MAX_PAGES + 1):
        if page > 1:
            time.sleep(PAGE_DELAY)
        resp = session.get(API_URL, params={"category": CATEGORY, "per_page": PER_PAGE,
                                            "page": page}, timeout=30)
        if resp.status_code != 200 or "json" not in (resp.headers.get("content-type") or ""):
            _log_failure(page, resp)
            return []  # treat a partial walk as a failure; scrape_core retries

        if total_pages is None:
            try:
                total_pages = int(resp.headers.get("x-wp-totalpages") or 0) or None
            except ValueError:
                total_pages = None
            print(f"[{SOURCE}] feed reports {resp.headers.get('x-wp-total')} products "
                  f"in '{CATEGORY}' across {total_pages} page(s).")

        items = resp.json()
        if not items:
            break

        for p in items:
            name = html.unescape(p.get("name") or "").strip()
            if not name or name in seen:
                continue
            seen.add(name)
            if p.get("is_in_stock") is False:
                out_of_stock += 1
            found.append({
                "name": name,
                "price": _format_price(p.get("prices")),
                "url": p.get("permalink") or "",
                "source": SOURCE,
            })

        print(f"[{SOURCE}] page {page}: {len(items)} items (running total: {len(found)})")
        if len(items) < PER_PAGE or (total_pages and page >= total_pages):
            break

    print(f"[{SOURCE}] collected {len(found)} products "
          f"({out_of_stock} marked out of stock, kept anyway).")
    return found


if __name__ == "__main__":
    scrape_core.run(SOURCE, fetch, DATA_FILE,
                    max_attempts=RUN_ATTEMPTS, retry_wait=RUN_RETRY_WAIT)
