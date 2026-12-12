"""Pipestud source — scrapes tobacco tins from pipestud.com (WooCommerce).

Runs weekly. Writes docs/products.json. Shared logic lives in scrape_core.py.
Uses Playwright (real Chromium browser) to bypass Cloudflare protection.

Pipestud paginates 12 tins per page. We walk pages sequentially and stop when
a page is empty after retries OR returns only already-seen products (WooCommerce
wraps out-of-bounds page numbers to the last real page).

Cloudflare handling:
  - Full Chromium in new headless mode (channel="chromium"), not the stripped
    headless shell, and the browser's own user agent (no hard-coded string that
    disagrees with the version hints the browser sends).
  - One browser context is reused across pages so a passed challenge's
    cf_clearance cookie carries over. A fresh context is only made after a
    failed load.
  - If a challenge page shows up, we wait for it to clear instead of bailing.
  - Every failed load logs status, title, URL and an HTML snippet so the
    Actions log shows what the site actually returned.
"""
import os
import time

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

import scrape_core

BASE_URL = "https://www.pipestud.com/products/tobacco-tins/"
SOURCE = "pipestud.com"
DATA_FILE = os.path.join(os.path.dirname(__file__), "docs", "products.json")

PAGE_DELAY = 2.0          # politeness between pages — avoids Cloudflare rate-limiting
PAGE_RETRIES = 3          # reloads for a page that comes back empty
RETRY_BASE_WAIT = 10      # seconds; grows per retry (10, 20)
CHALLENGE_WAIT_MS = 45000 # how long to let a Cloudflare challenge clear itself
RUN_ATTEMPTS = 3          # whole-scrape attempts (scrape_core default is 6)
RUN_RETRY_WAIT = 90       # seconds between whole-scrape attempts

PRODUCT_SEL = "li.product"
# Old and new Cloudflare challenge / block markers.
CHALLENGE_SEL = ("#challenge-form, #challenge-running, #cf-challenge-running, "
                 ".cf-turnstile, iframe[src*='challenges.cloudflare.com'], "
                 ".cf-error-overview, #cf-error-details")
CHALLENGE_TITLES = ("just a moment", "attention required", "access denied",
                    "please wait", "checking your browser")


def _page_url(n):
    return BASE_URL if n == 1 else f"{BASE_URL}page/{n}/"


def _parse_products(soup):
    out = []
    for item in soup.select("li.product"):
        name_el = item.select_one(".woocommerce-loop-product__title")
        price_el = item.select_one(".price")
        link_el = item.select_one("a.woocommerce-LoopProduct-link")

        name = name_el.get_text(strip=True) if name_el else ""
        if price_el:
            for sr in list(price_el.select(".screen-reader-text")):
                sr.decompose()
            sale_el = price_el.select_one("ins .woocommerce-Price-amount")
            regular_el = price_el.select_one(".woocommerce-Price-amount")
            target = sale_el or regular_el
            price = target.get_text(strip=True) if target else price_el.get_text(strip=True)
        else:
            price = ""
        url_p = link_el["href"] if link_el else ""

        if name:
            out.append({"name": name, "price": price, "url": url_p, "source": SOURCE})
    return out


def _new_context(browser):
    return browser.new_context(
        locale="en-US",
        viewport={"width": 1366, "height": 768},
    )


def _is_challenge(page_obj):
    try:
        title = (page_obj.title() or "").lower()
    except Exception:
        title = ""
    if any(t in title for t in CHALLENGE_TITLES):
        return True
    try:
        return page_obj.locator(CHALLENGE_SEL).count() > 0
    except Exception:
        return False


def _log_failure(n, attempt, status, page_obj):
    """Print what the site actually returned, so a failure is diagnosable."""
    try:
        title = page_obj.title()
    except Exception:
        title = "?"
    try:
        url = page_obj.url
    except Exception:
        url = "?"
    try:
        html = page_obj.content()
    except Exception:
        html = ""
    try:
        body = page_obj.inner_text("body", timeout=2000)
    except Exception:
        body = ""
    snippet = " ".join(body.split())[:300]
    kind = "challenge/block page" if _is_challenge(page_obj) else "no products, no challenge markers"
    print(f"[pipestud.com] page {n} attempt {attempt}: {kind} | "
          f"status={status} | title={title!r} | url={url} | html_len={len(html)}")
    print(f"[pipestud.com]   body text: {snippet!r}")


def _load_page(browser, state, n):
    """Load page n, waiting out a Cloudflare challenge if one appears.

    `state["context"]` is reused across pages so a cf_clearance cookie carries
    over. After a failed load the context is replaced with a fresh one.
    Returns the parsed BeautifulSoup, or None if it never loaded products."""
    for attempt in range(1, PAGE_RETRIES + 1):
        if state.get("context") is None:
            state["context"] = _new_context(browser)
        page_obj = state["context"].new_page()
        status = None
        soup = None
        try:
            try:
                resp = page_obj.goto(_page_url(n), wait_until="domcontentloaded", timeout=60000)
                status = resp.status if resp else None
            except Exception as e:
                print(f"[pipestud.com] page {n} attempt {attempt}: navigation error: {e}")

            try:
                page_obj.wait_for_selector(f"{PRODUCT_SEL}, {CHALLENGE_SEL}", timeout=20000)
            except Exception:
                pass

            # Challenge showing? Give it time to solve itself and redirect.
            if page_obj.locator(PRODUCT_SEL).count() == 0 and _is_challenge(page_obj):
                print(f"[pipestud.com] page {n}: challenge detected (status={status}); "
                      f"waiting up to {CHALLENGE_WAIT_MS // 1000}s for it to clear…")
                try:
                    page_obj.wait_for_selector(PRODUCT_SEL, timeout=CHALLENGE_WAIT_MS)
                except Exception:
                    pass

            if page_obj.locator(PRODUCT_SEL).count() > 0:
                soup = BeautifulSoup(page_obj.content(), "lxml")
            else:
                _log_failure(n, attempt, status, page_obj)
        finally:
            page_obj.close()

        if soup is not None:
            return soup

        # Failed: drop this context (its cookies may be flagged) and back off.
        try:
            state["context"].close()
        except Exception:
            pass
        state["context"] = None
        if attempt < PAGE_RETRIES:
            wait = RETRY_BASE_WAIT * attempt
            print(f"[pipestud.com] page {n} empty (attempt {attempt}/{PAGE_RETRIES}); "
                  f"retrying in {wait}s with a fresh context…")
            time.sleep(wait)
    return None


MAX_PAGES = 50  # hard ceiling — prevents an infinite walk if the site misbehaves


def fetch():
    """One full attempt: walk every page once. Returns a list (empty if blocked).

    Rather than detecting max_page from page-1's pagination links (unreliable
    when Cloudflare delays JS rendering), we walk sequentially and stop when:
      - a page comes back empty after retries (past the last page), OR
      - a page returns only products already seen this run (WooCommerce
        wraps out-of-bounds page numbers back to the last real page).
    One context is shared across pages (see _load_page).
    """
    found = []
    seen_names = set()

    with sync_playwright() as p:
        # channel="chromium" = full Chromium in new headless mode, which is much
        # harder for Cloudflare to fingerprint than the default headless shell.
        browser = p.chromium.launch(
            channel="chromium",
            headless=True,
            args=["--disable-blink-features=AutomationControlled"],
        )
        state = {"context": None}

        for n in range(1, MAX_PAGES + 1):
            if n > 1:
                time.sleep(PAGE_DELAY)
            soup = _load_page(browser, state, n)
            if soup is None:
                if n == 1:
                    print("[pipestud.com] blocked: could not load page 1 (see the page 1 log lines above for what came back).")
                    browser.close()
                    return []
                # Empty after retries past page 1 = past the last page.
                print(f"[pipestud.com] page {n} empty after retries — stopping at {n - 1} pages.")
                break
            batch = _parse_products(soup)
            new_on_page = [item for item in batch if item["name"] not in seen_names]
            if not new_on_page:
                # All products already seen — WooCommerce wrapped around.
                print(f"[pipestud.com] page {n} all duplicates — stopping at {n - 1} pages.")
                break
            found.extend(new_on_page)
            seen_names.update(item["name"] for item in new_on_page)
            print(f"[pipestud.com] page {n}: {len(new_on_page)} new (running total: {len(found)})")

        print(f"[pipestud.com] collected {len(found)} products.")
        browser.close()

    return found


if __name__ == "__main__":
    scrape_core.run(SOURCE, fetch, DATA_FILE,
                    max_attempts=RUN_ATTEMPTS, retry_wait=RUN_RETRY_WAIT)
