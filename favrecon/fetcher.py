import re
from urllib.parse import urljoin

import httpx


async def fetch_favicon(url: str, client: httpx.AsyncClient) -> bytes | None:
    favicon_url = _extract_favicon_from_html(url, client)
    if favicon_url:
        return favicon_url

    return await _fetch_default_favicon(url, client)


async def _extract_favicon_from_html(url: str, client: httpx.AsyncClient) -> bytes | None:
    try:
        resp = await client.get(url, follow_redirects=True, timeout=10)
        if resp.status_code != 200:
            return None

        html = resp.text
        patterns = [
            r'<link[^>]*rel=["\'](?:shortcut )?icon["\'][^>]*href=["\']([^"\']+)["\']',
            r'<link[^>]*href=["\']([^"\']+)["\'][^>]*rel=["\'](?:shortcut )?icon["\']',
        ]

        for pattern in patterns:
            match = re.search(pattern, html, re.IGNORECASE)
            if match:
                favicon_href = match.group(1)
                favicon_url = urljoin(url, favicon_href)
                return await _download_favicon(favicon_url, client)
    except (httpx.RequestError, httpx.TimeoutException):
        pass
    return None


async def _fetch_default_favicon(url: str, client: httpx.AsyncClient) -> bytes | None:
    default_paths = ["/favicon.ico", "/favicon.png"]
    for path in default_paths:
        favicon_url = urljoin(url, path)
        result = await _download_favicon(favicon_url, client)
        if result:
            return result
    return None


async def _download_favicon(favicon_url: str, client: httpx.AsyncClient) -> bytes | None:
    try:
        resp = await client.get(favicon_url, follow_redirects=True, timeout=10)
        if resp.status_code == 200 and len(resp.content) > 0:
            content_type = resp.headers.get("content-type", "")
            if "text/html" not in content_type:
                return resp.content
    except (httpx.RequestError, httpx.TimeoutException):
        pass
    return None
