def generate_shodan_query(mmh3_hash: int) -> str:
    return f"http.favicon.hash:{mmh3_hash}"


def generate_zoomeye_query(mmh3_hash: int) -> str:
    return f"iconhash:\"{mmh3_hash}\""


def generate_fofa_query(mmh3_hash: int) -> str:
    return f"icon_hash=\"{mmh3_hash}\""


def generate_censys_query(mmh3_hash: int) -> str:
    return f"services.http.response.favicons.hashes: {mmh3_hash}"


def generate_all_queries(mmh3_hash: int) -> dict:
    return {
        "shodan": generate_shodan_query(mmh3_hash),
        "zoomeye": generate_zoomeye_query(mmh3_hash),
        "fofa": generate_fofa_query(mmh3_hash),
        "censys": generate_censys_query(mmh3_hash),
        "shodan_url": f"https://www.shodan.io/search?query=http.favicon.hash%3A{mmh3_hash}",
        "zoomeye_url": f"https://www.zoomeye.org/searchResult?q=iconhash%3A%22{mmh3_hash}%22",
        "fofa_url": f"https://fofa.info/result?qbase64=",
    }
