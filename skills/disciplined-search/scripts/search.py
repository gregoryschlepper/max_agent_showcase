#!/usr/bin/env python3
"""Disciplined web search: max 3 results, short snippets, JSON output."""

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

MAX_RESULTS = 3
MAX_SNIPPET = 200
DDG_URL = "https://html.duckduckgo.com/html/"


def _resolve_href(href: str) -> str:
    if not href:
        return href
    if href.startswith("//"):
        href = "https:" + href
    elif href.startswith("/"):
        href = urllib.parse.urljoin("https://duckduckgo.com", href)
    parsed = urllib.parse.urlparse(href)
    uddg = urllib.parse.parse_qs(parsed.query).get("uddg")
    if uddg and uddg[0].strip():
        return urllib.parse.unquote(uddg[0])
    return href


def search(query: str) -> dict:
    params = urllib.parse.urlencode({"q": query}, quote_via=urllib.parse.quote)
    req = urllib.request.Request(
        DDG_URL,
        data=params.encode(),
        headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            html = resp.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as e:
        print(f"search: {e}", file=sys.stderr)
        return {"query": query, "results": []}

    results = []
    for m in re.finditer(
        r'<a rel="nofollow" class="result__a" href="([^"]+?)".*?>(.*?)</a>.*?'
        r'<a class="result__snippet".*?>(.*?)</a>',
        html,
        re.DOTALL,
    ):
        raw_href = m.group(1)
        url = _resolve_href(urllib.parse.unquote(raw_href))
        title = re.sub(r"<[^>]+>", "", m.group(2)).strip()
        snippet = re.sub(r"<[^>]+>", "", m.group(3)).strip()
        if len(snippet) > MAX_SNIPPET:
            snippet = snippet[: MAX_SNIPPET - 1] + "…"
        host = urllib.parse.urlparse(url).netloc or ""
        source = host.replace("www.", "")
        results.append(
            {"title": title, "source": source, "url": url, "snippet": snippet}
        )
        if len(results) >= MAX_RESULTS:
            break

    return {"query": query, "results": results}


def main():
    if len(sys.argv) < 2:
        print("Usage: search.py <query>", file=sys.stderr)
        sys.exit(1)
    query = " ".join(sys.argv[1:])
    output = search(query)
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
