import argparse
import asyncio
import sys

import httpx

from favrecon.fetcher import fetch_favicon, _fetch_default_favicon, _extract_favicon_from_html
from favrecon.hasher import calculate_hashes
from favrecon.fingerprints import load_fingerprints, identify_technology
from favrecon.search import generate_all_queries
from favrecon.grouper import group_by_hash
from favrecon.output import print_banner, output_json, output_console


async def process_url(url: str, client: httpx.AsyncClient, fingerprints: dict) -> dict | None:
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"

    favicon_bytes = await fetch_favicon(url, client)
    if not favicon_bytes:
        return None

    hashes = calculate_hashes(favicon_bytes)
    technologies = identify_technology(hashes["mmh3"], fingerprints)
    queries = generate_all_queries(hashes["mmh3"])

    return {
        "url": url,
        "mmh3": hashes["mmh3"],
        "md5": hashes["md5"],
        "technologies": technologies,
        "search_queries": queries,
    }


async def run(args):
    urls = []

    if args.url:
        urls.append(args.url)
    elif args.list:
        with open(args.list) as f:
            urls = [line.strip() for line in f if line.strip()]
    elif not sys.stdin.isatty():
        urls = [line.strip() for line in sys.stdin if line.strip()]

    if not urls:
        print("Error: No URLs provided. Use -u, -l, or pipe via stdin.", file=sys.stderr)
        sys.exit(1)

    fingerprints = load_fingerprints()
    results = []

    async with httpx.AsyncClient(
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) FavRecon/1.0.0"},
        verify=False,
    ) as client:
        sem = asyncio.Semaphore(args.threads)

        async def bounded_process(url):
            async with sem:
                return await process_url(url, client, fingerprints)

        tasks = [bounded_process(url) for url in urls]
        completed = await asyncio.gather(*tasks, return_exceptions=True)

        for result in completed:
            if isinstance(result, dict):
                results.append(result)

    if not results:
        print("No favicons found.", file=sys.stderr)
        return

    if args.json:
        output_json(results, args.output)
    elif args.group:
        groups = group_by_hash(results)
        output_json([{"hash": k, "urls": v} for k, v in groups.items()], args.output)
    else:
        output_console(results)

    print(f"\n[*] Processed {len(urls)} URLs, found {len(results)} favicons.", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description="FavRecon - Favicon Hash Reconnaissance Tool",
        epilog="Example: favrecon -u https://example.com",
    )
    parser.add_argument("-u", "--url", help="Single target URL")
    parser.add_argument("-l", "--list", help="File containing list of URLs")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument("-j", "--json", action="store_true", help="JSON output format")
    parser.add_argument("-g", "--group", action="store_true", help="Group domains by favicon hash")
    parser.add_argument("-t", "--threads", type=int, default=20, help="Concurrent requests (default: 20)")

    args = parser.parse_args()
    print_banner()
    asyncio.run(run(args))


if __name__ == "__main__":
    main()
