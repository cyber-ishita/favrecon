import json
import sys


def print_banner():
    banner = """
  ___            ____
 / __| __ ___ __| __ ) ___  ___ ___  _ __
| (__ / _` \\ V /|  _ \\/ _ \\/ __/ _ \\| '_ \\
 \\___| (_| |\\_/ | |_) |  __/ (_| (_) | | | |
      \\__,_|    |____/ \\___|\\___\\___/|_| |_|

    FavRecon v1.0.0 - Favicon Hash Reconnaissance
    """
    print(banner, file=sys.stderr)


def output_json(results: list[dict], file=None):
    output = json.dumps(results, indent=2)
    if file:
        with open(file, "w") as f:
            f.write(output)
    else:
        print(output)


def output_console(results: list[dict]):
    for result in results:
        url = result.get("url", "N/A")
        mmh3_hash = result.get("mmh3", "N/A")
        md5_hash = result.get("md5", "N/A")
        technologies = result.get("technologies", [])
        queries = result.get("search_queries", {})

        print(f"\n{'=' * 60}")
        print(f"  URL: {url}")
        print(f"  MMH3 Hash: {mmh3_hash}")
        print(f"  MD5 Hash:  {md5_hash}")

        if technologies:
            print(f"  Technology: {', '.join(technologies)}")

        if queries:
            print(f"\n  Search Queries:")
            for engine, query in queries.items():
                if not engine.endswith("_url"):
                    print(f"    {engine}: {query}")

            shodan_url = queries.get("shodan_url")
            if shodan_url:
                print(f"\n  Shodan URL: {shodan_url}")

        print(f"{'=' * 60}")
